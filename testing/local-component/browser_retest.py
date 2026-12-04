"""Offline DOM checks using HTML rendered by real PHP with a local dummy DB adapter.
No live browser navigation, no DB persistence, no external requests.
"""
import csv, os, shutil, subprocess, tempfile, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]
OUT=Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True,exist_ok=True)
E=OUT/'evidence'; E.mkdir(exist_ok=True)
rows=[]
with tempfile.TemporaryDirectory() as tmp:
    env={**os.environ,'QA_CAPTURE':str(Path(tmp)/'trace.jsonl')}
    app=ROOT/'cleaning'; adapter=Path(__file__).with_name('db-double.php')
    def render(path, logged=False):
        code='$_SERVER["REQUEST_METHOD"]="GET"; $_SERVER["REQUEST_URI"]="/cleaning/".$argv[1]; require $argv[2]; '
        if logged: code+='session_start(); $_SESSION=["id_user"=>1,"username"=>"qa_staff","role"=>"staff","login_time"=>time()]; '
        code+='require $argv[3];'
        r=subprocess.run(['php','-n','-d',f'session.save_path={tmp}','-d','display_errors=stderr','-r',code,path,str(adapter),str(app/path)],capture_output=True,text=True,env=env,timeout=10)
        if r.returncode: raise RuntimeError(r.stderr)
        return r.stdout
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=shutil.which('chromium'),headless=True,args=['--no-sandbox']); ctx=browser.new_context(viewport={'width':1280,'height':800}); ctx.route('**/*',lambda r:r.abort()); page=ctx.new_page()
        def record(id,expected,actual,ok):
            evidence=f'evidence/{id}.png'; page.screenshot(path=str(OUT/evidence),full_page=True); rows.append([id,expected,str(actual),'PASS' if ok else 'FAIL',evidence]); print(id,rows[-1][3],actual,flush=True)
        page.set_content(render('auth/login.php'),wait_until='load'); record('TC-001','Login tampil (HTML offline)',page.title(),'Login' in page.title() and page.locator('#username').is_visible())
        f=page.locator('form'); actual=f.evaluate("e=>({method:e.method,action:e.getAttribute('action'),user:!!e.querySelector('#username'),password:!!e.querySelector('#password'),submit:!!e.querySelector('[name=login]')})");record('TC-002','POST ke halaman sendiri; field dan submit tersedia',actual,actual['method']=='post' and actual['action'] is None and all(actual[k] for k in ('user','password','submit')))
        for id,u,p in [('TC-003','',''),('TC-004','','dummy'),('TC-005','dummy','')]:
            page.locator('#username').fill(u); page.locator('#password').fill(p); actual=f.evaluate('e=>e.checkValidity()'); record(id,'Form tidak valid',actual,not actual)
        for id,path,selector in [('TC-014','pages/permintaan.php','form[action$="permintaan_action.php"]'),('TC-021','pages/transaksi_keluar.php','#formKeluar')]:
            page.set_content(render(path,True),wait_until='load'); form=page.locator(selector).first; actual=form.evaluate("e=>({item:!!e.querySelector('[name=id_barang]'),qty:!!e.querySelector('[name=qty]'),date:!!e.querySelector('[name=tanggal]'),submit:!!e.querySelector('[type=submit]')})");record(id,'Form memiliki barang, jumlah, tanggal dan submit',actual,all(actual.values()))
            for label,field,values,expected in [('qty','qty',['','0','-1','1','2'],[False,False,False,True,True]),('date','tanggal',['','2026-12-04'],[False,True])]:
                elm=form.locator(f'[name={field}]'); actual=[]
                for value in values: elm.fill(value); actual.append(elm.evaluate('e=>e.checkValidity()'))
                record(id+'-'+label,str(expected),actual,actual==expected)
        browser.close()
with (OUT/'browser-results.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['ID','Expected','Actual','Status','Evidence']);w.writerows(rows)
print('TOTAL',len(rows),'PASS',sum(r[3]=='PASS' for r in rows),'FAIL',sum(r[3]=='FAIL' for r in rows))
raise SystemExit(any(r[3]=='FAIL' for r in rows))
