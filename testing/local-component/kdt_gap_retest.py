"""Targeted KDT browser component tests. Real PHP HTML/JS, isolated fixture, offline assets; not manual/hosting evidence."""
import csv, os, shutil, subprocess, tempfile, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]
OUT=Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True,exist_ok=True)
E=OUT/'evidence'; E.mkdir(exist_ok=True)
rows=[]
with tempfile.TemporaryDirectory() as tmp:
    env={**os.environ,'QA_CAPTURE':str(Path(tmp)/'trace.jsonl')}
    app=ROOT/'cleaning'; adapter=Path(tmp)/'db-double.php'
    source=Path(__file__).with_name('db-double.php').read_text()
    old="[['id_barang'=>1,'nama_barang'=>'QA Test Item','satuan'=>'pcs','stok_sekarang'=>10]]"
    new="[['id_barang'=>1,'nama_barang'=>'Baygon / HIT','satuan'=>'pcs','stok_sekarang'=>35],['id_barang'=>2,'nama_barang'=>'Chinoff 50 EC','satuan'=>'pcs','stok_sekarang'=>2]]"
    assert old in source
    adapter.write_text(source.replace(old,new))
    def render(path, logged=True):
        code='$_SERVER["REQUEST_METHOD"]="GET"; $_SERVER["PHP_SELF"]="/cleaning/".$argv[1]; $_SERVER["REQUEST_URI"]="/cleaning/".$argv[1]; require $argv[2]; '
        if logged: code+='session_start(); $_SESSION=["id_user"=>1,"username"=>"qa_staff","role"=>"staff","login_time"=>time()]; '
        code+='require $argv[3];'
        r=subprocess.run(['php','-n','-d',f'session.save_path={tmp}','-d','display_errors=stderr','-r',code,path,str(adapter),str(app/path)],capture_output=True,text=True,env=env,timeout=10)
        if r.returncode: raise RuntimeError(r.stderr)
        return r.stdout
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=shutil.which('chromium') or None,headless=True,args=['--no-sandbox']); ctx=browser.new_context(viewport={'width':1280,'height':800}); ctx.route('**/*',lambda r:r.abort()); page=ctx.new_page()
        def record(id,expected,actual,ok,scope):
            name=f'evidence/{id}.png'; page.screenshot(path=str(OUT/name),full_page=True); rows.append([id,expected,str(actual),'PASS' if ok else 'FAIL',name,scope]); print(id,rows[-1][3],actual,flush=True)
        def load(path,logged=True):
            global page
            page.close(); page=ctx.new_page(); page.set_content(render(path,logged),wait_until='load')
        load('pages/dashboard.php')
        a={x:page.get_by_text(x,exact=True).first.is_visible() for x in ['Ringkasan Sistem','Total Barang','10 Transaksi Terakhir','Stok Barang']}; a['table']=page.locator('table').count()>0
        record('TC-008','Ringkasan, menu, dan tabel transaksi tersedia',a,all(a.values()),'DOM fixture; dashboard tanpa data stok kritis')
        links=[('permintaan.php','Permintaan Barang'),('transaksi_masuk.php','Barang Masuk'),('transaksi_keluar.php','Barang Keluar')]
        observed=[]
        for file,label in links:
            load('pages/dashboard.php'); href=page.locator(f'nav a[href="/cleaning/pages/{file}"]').get_attribute('href'); load(f'pages/{file}'); title=page.locator('.page-title').first.inner_text(); observed.append([href,title])
        record('TC-013','Href menu dan judul halaman sesuai',observed,observed==[[f'/cleaning/pages/{f}',l] for f,l in links],'Href dan render target; bukan navigasi HTTP live')
        for id,path,selector in [('TC-018','pages/permintaan.php','textarea[name=keterangan]'),('TC-025','pages/transaksi_keluar.php','textarea[name=notes]')]:
            load(path); elem=page.locator(selector).first; actual=[]
            for v in ['', 'Catatan kebutuhan operasional']: elem.fill(v); actual.append(elem.evaluate('e=>e.checkValidity()'))
            record(id,'Catatan kosong dan terisi valid',actual,actual==[True,True],'Validitas browser, tanpa submit')
        load('pages/transaksi_keluar.php'); sel=page.locator('#selectBarang'); qty=page.locator('#qtyKeluar'); actual=[]
        for v in ['1','2','']: sel.select_option(v); actual.append(qty.get_attribute('max'))
        record('TC-029','max berubah 35, 2, lalu kosong',actual,actual==['35','2',None],'Stok fixture sesuai data historis')
        sel.select_option('1'); qty.fill('3'); a=[qty.evaluate('e=>e.checkValidity()')]; sel.select_option('2'); a.append(qty.evaluate('e=>e.checkValidity()')); qty.fill('2'); a.append(qty.evaluate('e=>e.checkValidity()'))
        record('TC-030','Valid, tidak valid, valid setelah perubahan barang',a,a==[True,False,True],'JS asli; stok fixture 35 dan 2')
        load('pages/dashboard.php'); a=[]
        for width in [375,768]:
            page.set_viewport_size({'width':width,'height':800}); a.append(page.locator('.app-footer').evaluate('e=>({width:innerWidth,left:e.getBoundingClientRect().left,right:e.getBoundingClientRect().right,overflow:e.scrollWidth>e.clientWidth})'))
        record('REG-003','Footer tidak melebihi lebar viewport',a,all(x['left']>=-1 and x['right']<=x['width']+1 and not x['overflow'] for x in a),'Geometri CSS offline; aset CDN tidak dimuat, keterbacaan visual belum dinilai manusia')
        load('auth/login.php',False); a=[]
        for width in [1840,375]:
            page.set_viewport_size({'width':width,'height':800}); a.append(page.locator('h1').first.evaluate('e=>({width:innerWidth,text:e.innerText,left:e.getBoundingClientRect().left,right:e.getBoundingClientRect().right,overflow:e.scrollWidth>e.clientWidth})'))
        record('FU-008','Judul tidak overflow dan berada di viewport',a,all(x['text'].strip() and x['left']>=-1 and x['right']<=x['width']+1 and not x['overflow'] for x in a),'Geometri offline; tidak menilai tumpang tindih visual secara menyeluruh')
        browser.close()
with (OUT/'results.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['ID','Expected','Actual','Status','Evidence','Scope']);w.writerows(rows)
print('TOTAL',len(rows),'PASS',sum(r[3]=='PASS' for r in rows),'FAIL',sum(r[3]=='FAIL' for r in rows))
raise SystemExit(any(r[3]=='FAIL' for r in rows))
