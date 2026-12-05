"""Menjalankan urutan asli pada CSV KDT. Semua perubahan terbatas pada DB dummy lokal."""
import argparse
import csv
from datetime import datetime
import importlib.metadata
import json
import os
from pathlib import Path
import secrets
from zoneinfo import ZoneInfo

from playwright.sync_api import sync_playwright
from browser_cases import Case,expect
from environment import ROOT, assets, open_db, restrict_route, seed, servers
from scenarios import regression, findings, e2e, filters

def read_csv(file):
    with (ROOT/'test-cases'/file).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))

def save_csv(path, rows, fields):
    with path.open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.DictWriter(f,fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

def execute(args):
    out=args.out.resolve()
    out.mkdir(exist_ok=True,parents=True)
    files=assets(args.cache)
    cases=read_csv('keyword-test-cases.csv')
    script=read_csv('keyword-steps.csv')
    password=secrets.token_urlsafe(20)
    with open_db() as db, servers() as bases, sync_playwright() as pw:
        opts={'headless':True}
        if args.engine=='chromium' and os.getenv('QA_CHROMIUM'):
            opts['executable_path']=os.environ['QA_CHROMIUM']
        browser=getattr(pw,args.engine).launch(**opts)
        seed(db,password)
        def context(state=None):
            ctx=browser.new_context(viewport={'width':1280,'height':850},storage_state=state,locale='id-ID')
            ctx.route('**/*',lambda route:restrict_route(route,files))
            ctx.set_default_timeout(5500)
            return ctx
        states={}
        for role in ['staff','admin']:
            ctx=context()
            Case(ctx.new_page(),bases[0],db,password).login('qa_'+role)
            states[role]=ctx.storage_state()
            ctx.close()
        def group(batch,folder):
            folder.mkdir(exist_ok=True)
            (folder/'bukti').mkdir(exist_ok=True)
            cs,ss=[],[]
            for case in batch:
                ident=case['ID']
                prefix,number=ident.split('-')
                n=int(number)
                role='staff'
                if (prefix=='TC' and n<=7 or prefix=='REG' and n in (1,2,5,6,7,8,9) or
                    prefix=='FU' and n in (1,2,3,8) or ident=='E2E-004'):
                    role=None
                if ident in ('FU-005','FU-006','FU-007','FU-009','E2E-003'): role='admin'
                ctx=context(states.get(role))
                page=ctx.new_page()
                c=Case(page,bases[0],db,password)
                steps=[s for s in script if s['ID']==ident]
                status='PASS'
                note=''
                observations=[]
                evidence=''
                def repeat():
                    return [x['Status'] for x in group([z for z in cases if z['ID'].startswith('TC-')],folder/'ulang-tc')]
                gen=None
                try:
                    if prefix=='TC':
                        c.setup_tc(n)
                    else:
                        if prefix=='REG': gen=regression(n,c,repeat)
                        elif prefix=='FU': gen=findings(n,c,bases)
                        elif prefix=='E2E':gen=e2e(n,c,folder)
                        elif prefix=='ST': gen=filters(n,c)
                        else:raise ValueError(prefix)
                except Exception as exc: status,note='BLOCKED',str(exc).split('Call log:')[0][:500]
                for s in steps:
                    k=s['Keyword']
                    result='BLOCKED'
                    desc='Prasyarat belum terpenuhi'
                    file=''
                    if status=='PASS':
                        try:
                            if k=='PeriksaHasil':
                                if gen is not None:
                                    try: extra=next(gen)
                                    except StopIteration: pass
                                    else: raise ValueError('Langkah tambahan tanpa pemetaan: '+str(extra))
                                if not observations: raise ValueError('Belum ada observasi')
                                desc=observations[-1]
                            elif k=='SimpanBukti':
                                evidence=f'bukti/{ident}.json'
                                (folder/evidence).write_text(json.dumps(observations,ensure_ascii=False,indent=2)+'\n')
                                if args.images and folder==out and ident not in ('REG-006','REG-008','REG-010','FU-001','FU-004'):
                                    if page.url!='about:blank':
                                        image_path=folder/'bukti'/f'{ident}.png'
                                        try:
                                            page.screenshot(path=image_path,animations='disabled',timeout=10000)
                                        except Exception:
                                            page.wait_for_load_state('load')
                                            page.screenshot(path=image_path,timeout=10000)
                                desc='Bukti observasi disimpan'
                                file=evidence
                            else:
                                if prefix=='TC':desc=c.tc_step(n,k,s['Parameter'])
                                else:
                                    keyword,desc=next(gen)
                                    expect(keyword,k)
                                desc=str(desc)
                                observations.append(desc)
                            result='PASS'
                        except Exception as exc:
                            result=status='FAIL'
                            note=desc=str(exc).split('Call log:')[0].strip()[:550] or type(exc).__name__
                            evidence=f'bukti/{ident}-gagal.json'
                            (folder/evidence).write_text(json.dumps({'langkah':s['Urutan'],'aktual':desc,'sebelumnya':observations},ensure_ascii=False,indent=2)+'\n')
                            file=evidence
                    if status=='BLOCKED' and note: desc=note
                    ss.append({**s,'Status':result,'Aktual':desc,'Bukti':file})
                ctx.close()
                cs.append({'ID':ident,'Skenario':case['Skenario'],'Status':status,
                           'LangkahLulus':sum(s['Status']=='PASS' for s in ss if s['ID']==ident),
                           'JumlahLangkah':len(steps),'Aktual':note or (observations[-1] if observations else ''),
                           'Bukti':evidence})
                if status!='PASS': print(args.engine,ident,status,note,flush=True)
            save_csv(folder/'kasus.csv',cs,list(cs[0]))
            save_csv(folder/'langkah.csv',ss,list(ss[0]))
            return cs
        result=group(cases,out)
        meta={'tanggal':datetime.now(ZoneInfo('Asia/Jakarta')).isoformat(timespec='seconds'),
              'engine':args.engine,'versi_browser':browser.version,'playwright':importlib.metadata.version('playwright'),
              'php':os.popen('php -r "echo PHP_VERSION;"').read(),
              'mariadb':Case(None,None,db,None).scalar('SELECT VERSION()'),
              'kasus':{s:sum(x['Status']==s for x in result) for s in ('PASS','FAIL','BLOCKED')},
              'langkah_lulus':sum(x['LangkahLulus'] for x in result),'langkah_total':len(script)}
        browser.close()
        (out/'hasil.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
        print(meta,flush=True)
        return int(meta['kasus']['PASS']!=len(cases))
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--cache',type=Path,required=True)
    parser.add_argument('--engine',choices=('chromium','firefox','webkit'),default='chromium')
    parser.add_argument('--images',action='store_true')
    raise SystemExit(execute(parser.parse_args()))
