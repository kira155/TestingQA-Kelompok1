"""Executes a supported subset of original keyword-steps.csv, per step.
Real PHP-rendered DOM with isolated fixture; no live hosting/DB. Unsupported cases stay NOT RUN.
"""
import argparse,csv,json,os,re,shutil,subprocess,tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]
p=argparse.ArgumentParser();p.add_argument('--out',required=True);p.add_argument('--engine',choices=['chromium','firefox','webkit'],default='chromium');a=p.parse_args()
OUT=Path(a.out).resolve();OUT.mkdir(parents=True,exist_ok=True);(OUT/'evidence').mkdir(exist_ok=True)
def read(n):
    with (ROOT/'test-cases'/n).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
cases=read('keyword-test-cases.csv');steps=read('keyword-steps.csv'); logs=[];summary=[]
# Explicit adapter coverage. Expected values are fixed to the original KDT fixture.
validity={
 'TC-015':[('qty',['','0','-1','10'],[False,False,False,True])],
 'TC-016':[('id_barang',['','1'],[False,True])],
 'TC-017':[('tanggal',['','2026-11-23'],[False,True])],
 'TC-018':[('keterangan',['','catatan kebutuhan operasional'],[True,True])],
 'TC-022':[('qty',['','0','-1','1','2'],[False,False,False,True,True])],
 'TC-023':[('id_barang',['','1'],[False,True])],
 'TC-024':[('tanggal',['','2026-11-23'],[False,True])],
 'TC-025':[('notes',['','Pemakaian barang untuk cleaning lobby'],[True,True])],
 'TC-030':[('qty',['3'],[True]),('qty',['3','2'],[False,True])],
}
selected={f'TC-{i:03}' for i in [1,2,3,4,5,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30]}
with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    tmp=Path(tmp); adapter=tmp/'db.php'; source=(ROOT/'testing/local-component/db-double.php').read_text();old="[['id_barang'=>1,'nama_barang'=>'QA Test Item','satuan'=>'pcs','stok_sekarang'=>10]]";new="[['id_barang'=>1,'nama_barang'=>'Baygon / HIT','satuan'=>'pcs','stok_sekarang'=>35],['id_barang'=>2,'nama_barang'=>'Chinoff 50 EC','satuan'=>'pcs','stok_sekarang'=>2]]";assert old in source;adapter.write_text(source.replace(old,new.replace("'satuan'=>'pcs'","'satuan'=>'pcs','harga_barang'=>1000,'kategori'=>'chemical'")).replace("str_contains($s,'SELECT id_barang, nama_barang, satuan, stok_sekarang')","(str_contains($s,'SELECT id_barang, nama_barang, satuan, stok_sekarang') || str_contains($s,'SELECT id_barang, nama_barang, satuan, harga_barang, stok_sekarang, kategori'))"));env={**os.environ,'QA_CAPTURE':str(tmp/'trace.jsonl')}
    def render(path):
        code='$_SERVER["REQUEST_METHOD"]="GET"; $_SERVER["PHP_SELF"]="/cleaning/".$argv[1]; $_SERVER["REQUEST_URI"]="/cleaning/".$argv[1]; require $argv[2]; if(str_starts_with($argv[1],"pages/")){session_start(); $_SESSION=["id_user"=>1,"username"=>"qa_staff","role"=>"staff","login_time"=>time()];} require $argv[3];'
        r=subprocess.run(['php','-n','-d',f'session.save_path={tmp}','-d','display_errors=stderr','-r',code,path,str(adapter),str(ROOT/'cleaning'/path)],env=env,capture_output=True,text=True,timeout=15);assert r.returncode==0,r.stderr;return r.stdout
    opts={'headless':True};
    if a.engine=='chromium':
        if shutil.which('chromium'): opts['executable_path']=shutil.which('chromium')
        opts['args']=['--no-sandbox']
    b=getattr(pw,a.engine).launch(**opts);ctx=b.new_context(viewport={'width':1280,'height':800});ctx.route('**/*',lambda r:r.abort());ctx.set_default_timeout(3500)
    for case in cases:
        id=case['ID']; current=[x for x in steps if x['ID']==id]
        if id not in selected:
            summary.append([id,'NOT RUN',0,len(current),'','Adapter belum tersedia; gunakan bukti terkait atau manual'])
            logs.extend([id,x['Urutan'],x['Keyword'],x['Parameter'],'NOT RUN','Tidak didukung',''] for x in current);continue
        page=ctx.new_page(); status='PASS';completed=0;checks=[];vi=0;evidence='';num=int(id[3:]);path='auth/login.php' if num<=5 else 'pages/permintaan.php' if num<=18 else 'pages/transaksi_keluar.php'
        def load():page.set_content(render(path),wait_until='load')
        def field(n):return page.locator(f'form [name="{n}"]').first
        def setfield(n,v):
            el=field(n)
            if el.evaluate('e=>e.tagName')=='SELECT':el.select_option(v)
            else:el.fill(v)
        def verify(n,values,expected):
            actual=[]
            for v in values:setfield(n,v);actual.append(field(n).evaluate('e=>e.checkValidity()'))
            assert actual==expected,(actual,expected);checks.append(actual);return str(actual)
        def inspect_form():
            f=page.locator('form[action$="permintaan_action.php"]' if num<=18 else '#formKeluar').first
            info=f.evaluate("e=>({item:!!e.querySelector('select[name=id_barang][required]'),qty:!!e.querySelector('[name=qty][required][min=\"1\"]'),date:!!e.querySelector('[name=tanggal][required]'),notes:!!e.querySelector('textarea:not([required])'),submit:!!e.querySelector('[type=submit]')})")
            assert all(info.values()),info;checks.append(info);return str(info)
        try:load()
        except Exception as exc:status='BLOCKED';logs.extend([id,x['Urutan'],x['Keyword'],x['Parameter'],'BLOCKED',str(exc),''] for x in current);summary.append([id,status,0,len(current),'',str(exc)]);page.close();continue
        for x in current:
            k=x['Keyword'];par=x['Parameter'];actual='';ev=''
            if status!='PASS':logs.append([id,x['Urutan'],k,par,'BLOCKED','Prasyarat langkah gagal','']);continue
            try:
                if k=='BukaHalaman':actual=page.title();assert 'Login' in actual
                elif k=='IsiField':
                    n,v=par.split('; ',1);setfield(n,'' if v=='KOSONG' else 'dummy');actual=n+' diisi (dummy)'
                elif k=='PeriksaElemen':
                    if num==1: assert page.locator('h1').first.is_visible() and field('username').is_visible() and field('password').is_visible() and field('login').is_visible();actual='Judul dan form terlihat';checks.append(actual)
                    elif num==2:
                        f=page.locator('form');info=f.evaluate("e=>({method:e.method,action:e.getAttribute('action'),user:!!e.querySelector('#username'),password:!!e.querySelector('#password'),submit:!!e.querySelector('[name=login]')})");assert f.count()==1 and info['method']=='post' and info['action'] is None and all(info[n] for n in ['user','password','submit']);actual=str(info);checks.append(info)
                    elif num==21:actual=inspect_form()
                    else:
                        val=field('qty').get_attribute('max');expected=None if ('awal' in par or 'kosong' in par) else '2' if 'max 2' in par else '35';assert val==expected,(val,expected);actual=f'max={val}';checks.append(actual)
                elif k=='PeriksaValiditas':
                    if num<=5:
                        valid=page.locator('form').evaluate('e=>e.checkValidity()');assert not valid;actual=f'form valid={valid}';checks.append(actual)
                    else:n,vals,expected=validity[id][vi];vi+=1;actual=verify(n,vals,expected)
                elif k=='PilihOpsi':
                    v='1' if 'Baygon' in par else '2' if 'Chinoff' in par else '';setfield('id_barang',v);assert field('id_barang').input_value()==v;actual='selected='+v
                elif k=='CekTampilan':
                    actual=inspect_form();assert page.locator('.page-title').first.is_visible();
                    if num==20:assert page.locator('nav').count()>0 and page.locator('table').count()>0
                elif k=='CekBatasStok':
                    v,limit=('1',35) if num==27 else ('2',2);setfield('id_barang',v);assert field('qty').get_attribute('max')==str(limit);actual=verify('qty',[str(limit-1),str(limit),str(limit+1)],[True,True,False])
                elif k=='PeriksaHasil':assert checks;actual='Assertion sebelumnya lulus: '+str(checks)
                elif k=='SimpanBukti':
                    ev=f'evidence/{id}.png';page.locator('input[name=csrf_token]').evaluate_all('(els)=>els.forEach(e=>e.value="REDACTED")');page.screenshot(path=str(OUT/ev),full_page=True,timeout=8000);evidence=ev;actual='Screenshot tersimpan'
                else:raise RuntimeError('Keyword tidak didukung: '+k)
                completed+=1;logs.append([id,x['Urutan'],k,par,'PASS',actual,ev])
            except Exception as exc:
                status='FAIL';logs.append([id,x['Urutan'],k,par,'FAIL',str(exc),'']);print(id,k,str(exc),flush=True)
        summary.append([id,status,completed,len(current),evidence,'Offline PHP DOM fixture; '+a.engine]);page.close()
    # DOM XSS regression, separate from KDT cases: user-defined unit must remain text.
    page=ctx.new_page();page.set_content(render('pages/transaksi_keluar.php'),wait_until='load'); marker='<b id="qa-unit-marker">QA</b>';page.locator('#selectBarang option[value="1"]').evaluate('(e,v)=>e.dataset.satuan=v',marker);page.locator('#selectBarang').select_option('1');ok=page.locator('#qa-unit-marker').count()==0 and marker in page.locator('#stokTersedia').inner_text();page.screenshot(path=str(OUT/'evidence/SEC-DOM-01.png'),full_page=True,timeout=8000);b.close()
with (OUT/'steps.csv').open('w',encoding='utf-8',newline='') as f:w=csv.writer(f);w.writerow(['ID','Urutan','Keyword','Parameter','Status','Actual','Evidence']);w.writerows(logs)
with (OUT/'cases.csv').open('w',encoding='utf-8',newline='') as f:w=csv.writer(f);w.writerow(['ID','Status','StepsPassed','StepsTotal','Evidence','Scope']);w.writerows(summary)
counts={s:sum(x[1]==s for x in summary) for s in ['PASS','FAIL','BLOCKED','NOT RUN']}; result={'engine':a.engine,'cases':counts,'steps_pass':sum(x[4]=='PASS' for x in logs),'steps_total':len(logs),'security_dom':'PASS' if ok else 'FAIL'};(OUT/'summary.json').write_text(json.dumps(result,indent=2)+'\n');print(result);raise SystemExit(bool(counts['FAIL'] or counts['BLOCKED'] or not ok))
