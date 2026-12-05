"""Additional layout/navigation keyword execution on PHP-rendered offline DOM.
Navigation is verified against actual href and rendered target, not live browser networking.
"""
import argparse,csv,datetime,json,os,shutil,subprocess,tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]
p=argparse.ArgumentParser();p.add_argument('--out',required=True);p.add_argument('--engine',choices=['chromium','firefox','webkit'],default='chromium');a=p.parse_args();OUT=Path(a.out).resolve();OUT.mkdir(parents=True,exist_ok=True);(OUT/'evidence').mkdir(exist_ok=True)
with (ROOT/'test-cases/keyword-steps.csv').open(encoding='utf-8-sig') as f:steps=list(csv.DictReader(f))
selected=['TC-008','TC-013','TC-019','REG-001','REG-002','REG-003','REG-004','FU-008'];logs=[];summary=[]
paths={'Dashboard':'pages/dashboard.php','Stok Barang':'pages/stok.php','Permintaan Barang':'pages/permintaan.php','Barang Masuk':'pages/transaksi_masuk.php','Barang Keluar':'pages/transaksi_keluar.php','Login':'auth/login.php'}
with tempfile.TemporaryDirectory() as tmp,sync_playwright() as pw:
    opts={'headless':True}
    if a.engine=='chromium':
        if shutil.which('chromium'):opts['executable_path']=shutil.which('chromium')
        opts['args']=['--no-sandbox']
    b=getattr(pw,a.engine).launch(**opts)
    for id in selected:
        ctx=b.new_context(viewport={'width':1280,'height':800});ctx.route('**/*',lambda r:r.abort());ctx.set_default_timeout(3500);page=ctx.new_page();current=[x for x in steps if x['ID']==id];status='PASS';passed=0;checks=[];evidence='';last=''
        def load(label):
            global last
            path=paths[label];code='$_SERVER["REQUEST_METHOD"]="GET";$_SERVER["PHP_SELF"]="/cleaning/".$argv[1];$_SERVER["REQUEST_URI"]=$_SERVER["PHP_SELF"];require $argv[2];if(str_starts_with($argv[1],"pages/")){session_start();$_SESSION=["id_user"=>1,"username"=>"qa_staff","role"=>"staff","login_time"=>time()];}require $argv[3];'
            r=subprocess.run(['php','-n','-d',f'session.save_path={tmp}','-d','display_errors=stderr','-r',code,path,str(ROOT/'testing/local-component/db-double.php'),str(ROOT/'cleaning'/path)],env={**os.environ,'QA_CAPTURE':str(Path(tmp)/'trace.jsonl')},capture_output=True,text=True,timeout=15);assert r.returncode==0,r.stderr;page.set_content(r.stdout,wait_until='load');last=label;assert label in page.title(),page.title();return page.title()
        def geometry(sel):
            e=page.locator(sel).first;assert e.is_visible();d=e.evaluate('e=>({left:e.getBoundingClientRect().left,right:e.getBoundingClientRect().right,width:innerWidth,overflow:e.scrollWidth>e.clientWidth,text:e.innerText})');assert d['left']>=-1 and d['right']<=d['width']+1 and not d['overflow'] and d['text'].strip(),d;return str(d)
        try:load('Login' if id in ['REG-002','FU-008'] else 'Barang Masuk' if id=='TC-019' else 'Dashboard')
        except Exception as e:status='BLOCKED';print(id,e)
        for x in current:
            k=x['Keyword'];par=x['Parameter'];actual='';ev=''
            if status!='PASS':logs.append([id,x['Urutan'],k,par,'BLOCKED','Prasyarat gagal','']);continue
            try:
                if k=='MasukAkun':
                    # Session fixture is not a credential login; mark partial rather than full PASS.
                    actual='Sesi fixture Staff disiapkan; login aktual tidak dieksekusi pada suite DOM'
                elif k=='BukaHalaman':
                    if id=='TC-013':
                        href=page.locator(f'nav a[href="/cleaning/{paths[par]}"]').get_attribute('href');assert href=='/cleaning/'+paths[par]
                    actual=load(par)
                elif k=='PeriksaHalaman':label=par.split(';')[0];assert last==label and label in page.title();actual=page.title()+'; target PHP '+paths[label]
                elif k=='CekTampilan':
                    if id=='REG-001':load(par.split(';')[0]);t=page.locator('footer.app-footer').inner_text();assert 'Cleaning Stock Management' in t and 'Kelompok' not in t;actual=t
                    elif id=='REG-002':t=page.locator('footer.footer-link').inner_text();year=str(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).year);assert year in t and 'Cleaning Stock Management' in t and 'Created by Kelompok 1' not in t;actual=t
                    else:
                        assert last=='Barang Masuk' and page.locator('nav').count()>0 and page.locator('.table-responsive-mobile table').count()==2,(last,page.locator('nav').count(),page.locator('table').count());h=[s.strip() for s in page.locator('th').all_text_contents()];assert all(v in h for v in ['Tanggal','Barang','Diminta','Masuk','Sisa','Status','Qty','Total']),h;actual=str(h)
                elif k=='PeriksaElemen':
                    if id=='TC-008':body=page.locator('body').inner_text();assert all(t in body for t in ['Ringkasan Sistem','Total Barang','10 Transaksi Terakhir','Stok Barang']) and page.locator('nav').count()>0 and page.locator('table').count()>0;actual='Menu, ringkasan, tabel tersedia'
                    elif id=='REG-004':actual=page.locator('#sidebarToggle').get_attribute('aria-expanded');assert actual==par.split('; ')[1],actual
                    else:actual=geometry('.app-footer' if id=='REG-003' else 'h1')
                elif k=='UbahViewport':page.set_viewport_size({'width':1840 if 'desktop' in par else int(par),'height':800});actual=str(page.viewport_size)
                elif k=='KlikTombol':
                    if par=='Menu mobile':page.locator('#sidebarToggle').click();actual=page.locator('#sidebarToggle').get_attribute('aria-expanded')
                    else:page.locator('body').evaluate("e=>e.dispatchEvent(new MouseEvent('click',{bubbles:true}))");actual='Outside click event'
                elif k=='TekanTombol':page.keyboard.press(par);actual=par
                elif k=='PeriksaHasil':assert checks;actual='Assertion sebelumnya lulus; hanya DOM fixture'
                elif k=='SimpanBukti':ev=f'evidence/{id}.png';page.locator('input[name=csrf_token]').evaluate_all('(els)=>els.forEach(e=>e.value="REDACTED")');page.screenshot(path=str(OUT/ev),full_page=True,timeout=8000);evidence=ev;actual='Screenshot'
                else:raise RuntimeError(k)
                checks.append(actual);s='PARTIAL' if k=='MasukAkun' or (id=='TC-013' and k=='PeriksaHalaman') or (id in ['REG-003','FU-008'] and k=='PeriksaElemen') else 'PASS';passed+=int(s=='PASS');logs.append([id,x['Urutan'],k,par,s,actual,ev])
            except Exception as e:status='FAIL';logs.append([id,x['Urutan'],k,par,'FAIL',str(e),'']);print(id,k,str(e),flush=True)
        if status=='PASS' and passed<len(current):status='PARTIAL'
        summary.append([id,status,passed,len(current),evidence,'Offline PHP DOM; navigation/visual/manual limitations noted']);print(id,status,passed,len(current),flush=True);ctx.close()
    b.close()
for name,header,data in [('cases.csv',['ID','Status','StepsPassed','StepsTotal','Evidence','Scope'],summary),('steps.csv',['ID','Urutan','Keyword','Parameter','Status','Actual','Evidence'],logs)]:
    with (OUT/name).open('w',newline='',encoding='utf-8') as f:w=csv.writer(f);w.writerow(header);w.writerows(data)
r={'engine':a.engine,'cases':{s:sum(x[1]==s for x in summary) for s in ['PASS','PARTIAL','FAIL','BLOCKED']},'steps_pass':sum(x[4]=='PASS' for x in logs),'steps_total':len(logs)};(OUT/'summary.json').write_text(json.dumps(r,indent=2)+'\n');print(r);raise SystemExit(bool(r['cases']['FAIL'] or r['cases']['BLOCKED']))
