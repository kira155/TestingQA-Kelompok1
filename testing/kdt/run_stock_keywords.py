"""CSV-driven stock KDT using real PHP and isolated SQLite fixtures.
Browser intercepts local form/link events, then executes PHP query and renders response. No hosting traffic. Not manual UAT.
"""
import argparse,csv,json,shutil,sys
from pathlib import Path
from urllib.parse import urlsplit,parse_qsl
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'cleaning/tests'))
import test_stock_filter as stock
p=argparse.ArgumentParser();p.add_argument('--out',required=True);p.add_argument('--engine',choices=['chromium','firefox','webkit'],default='chromium');a=p.parse_args()
OUT=Path(a.out).resolve();OUT.mkdir(parents=True,exist_ok=True);(OUT/'evidence').mkdir(exist_ok=True)
with (ROOT/'test-cases/keyword-steps.csv').open(encoding='utf-8-sig') as f:steps=list(csv.DictReader(f))
selected=['TC-009','TC-010','TC-011','TC-012','ST-001','ST-002','ST-003'];logs=[];summary=[];base='http://qa-stock.invalid/cleaning/pages/stok.php'
with sync_playwright() as pw:
    opts={'headless':True}
    if a.engine=='chromium':
        if shutil.which('chromium'):opts['executable_path']=shutil.which('chromium')
        opts['args']=['--no-sandbox']
    b=getattr(pw,a.engine).launch(**opts)
    for id in selected:
        ctx=b.new_context(viewport={'width':1280,'height':800});ctx.set_default_timeout(3500);page=ctx.new_page();current=[x for x in steps if x['ID']==id];status='PASS';passed=0;checks=[];evcase='';baseline=None
        ctx.route('**/*',lambda r:r.abort())
        def load(params=None):
            result=stock.render(params or {});assert result.returncode==0,result.stderr
            page.set_content(result.stdout,wait_until='load')
            page.evaluate("""()=>{window.qaNav=null;document.getElementById('filterForm').submit=function(){window.qaNav=Object.fromEntries(new FormData(this));};document.addEventListener('submit',e=>{e.preventDefault();window.qaNav=Object.fromEntries(new FormData(e.target));});document.addEventListener('click',e=>{let a=e.target.closest('a');if(a && (a.closest('#filterForm')||a.closest('.status-filter-pills'))){e.preventDefault();window.qaNav=a.getAttribute('href');}});} """)
        def rows():
            return {x[1]:x for x in page.locator('.stock-table-view tbody tr').evaluate_all("rs=>rs.map(r=>[...r.querySelectorAll('td')].map(c=>c.innerText.trim().replace(/\\s+/g,' ')))") if len(x)==9}
        label={'ST-001':'menipis','ST-002':'cukup','ST-003':'habis'}.get(id)
        try:load()
        except Exception as e:status='BLOCKED';print(id,e)
        for x in current:
            k=x['Keyword'];par=x['Parameter'];ev='';actual=''
            if status!='PASS':logs.append([id,x['Urutan'],k,par,'BLOCKED','Prasyarat gagal','']);continue
            try:
                if k=='BukaHalaman':load();assert page.title()=='Stok Barang';actual=page.title()
                elif k=='CekTampilan':assert page.title()=='Stok Barang' and page.locator('table').count()>0 and set(rows())==stock.ALL;actual=str(sorted(rows()))
                elif k=='PilihOpsi':v={'Chemical':'chemical','Peralatan':'peralatan','Semua Kategori':''}[par.split('; ')[1]];page.locator('#kategoriSelect').select_option(v);actual=v
                elif k=='IsiField':v=par.split('; ')[1];page.locator('#searchInput').fill(v);actual=v
                elif k=='KlikTombol':
                    sel='#filterForm button[type=submit]' if par=='Filter' else '#filterForm a' if par=='Reset' else '.status-pill-'+label
                    page.locator(sel).click();nav=page.evaluate('window.qaNav');assert nav is not None;params=nav if isinstance(nav,dict) else dict(parse_qsl(urlsplit(nav).query));load(params);actual=str(params)
                elif k=='PeriksaElemen':assert page.locator('#searchInput').input_value()=='' and page.locator('#kategoriSelect').input_value()=='';actual='filter kosong'
                elif k=='PeriksaData':
                    rr=rows();names=set(rr)
                    if id=='TC-010':expected=stock.CHEM if 'Chemical saja' in par else stock.EQUIP if 'Peralatan saja' in par else stock.ALL;assert names==expected,(names,expected)
                    elif id=='TC-011':expected={'Sabun Tangan','Sabun Lantai'} if 'sesuai' in par else set();assert names==expected and (bool(names) or 'Tidak ada barang ditemukan.' in page.locator('body').inner_text())
                    elif id=='TC-012':assert names==stock.ALL
                    elif 'sebelum filter' in par:baseline=int(page.locator('.status-pill-'+label+' .badge').inner_text());assert baseline>0
                    else:
                        expected=stock.LOW if label=='menipis' else stock.EMPTY if label=='habis' else {'Sapu'};assert names==expected and len(rr)==baseline,(names,baseline);assert all((1<=int(v[6])<=4 if label=='menipis' else int(v[6])==0 if label=='habis' else int(v[6])>4) and v[8].lower().startswith(label) for v in rr.values())
                    actual=str({'rows':sorted(names),'baseline':baseline})
                elif k=='PeriksaHasil':assert checks;actual='Assertion sebelumnya lulus pada fixture 6 barang; jumlah historis produksi tidak diklaim'
                elif k=='SimpanBukti':ev=f'evidence/{id}.png';page.screenshot(path=str(OUT/ev),full_page=True,timeout=8000);evcase=ev;actual='Screenshot'
                else:raise RuntimeError('Unsupported '+k)
                checks.append(actual);passed+=1;logs.append([id,x['Urutan'],k,par,'PASS',actual,ev])
            except Exception as e:status='FAIL';logs.append([id,x['Urutan'],k,par,'FAIL',str(e),'']);print(id,k,e,flush=True)
        summary.append([id,status,passed,len(current),evcase,'Browser PHP+SQLite fixture; 6 barang; bukan hosting']);print(id,status,passed,len(current),flush=True);ctx.close()
    b.close()
for name,header,data in [('cases.csv',['ID','Status','StepsPassed','StepsTotal','Evidence','Scope'],summary),('steps.csv',['ID','Urutan','Keyword','Parameter','Status','Actual','Evidence'],logs)]:
    with (OUT/name).open('w',newline='',encoding='utf-8') as f:w=csv.writer(f);w.writerow(header);w.writerows(data)
res={'engine':a.engine,'cases':{s:sum(x[1]==s for x in summary) for s in ['PASS','FAIL','BLOCKED']},'steps_pass':sum(x[4]=='PASS' for x in logs),'steps_total':len(logs)};(OUT/'summary.json').write_text(json.dumps(res,indent=2)+'\n');print(res);raise SystemExit(bool(res['cases']['FAIL'] or res['cases']['BLOCKED']))
