"""HTTP contract & defensive checks, localhost fixture only. No external traffic."""
import csv, json, os, re, socket, subprocess, tempfile, time, sys
from pathlib import Path
import requests
ROOT=Path(__file__).resolve().parents[2]; OUT=Path(sys.argv[1]); OUT.mkdir(parents=True,exist_ok=True)
rows=[]
with tempfile.TemporaryDirectory() as tmp:
    trace=Path(tmp)/'trace.jsonl'
    with socket.socket() as sock: sock.bind(('127.0.0.1',0)); port=sock.getsockname()[1]
    base=f'http://127.0.0.1:{port}/cleaning/'
    def session():
        s=requests.Session(); s.trust_env=False; return s
    def call(s,path,data=None,files=None):
        return s.request('GET' if data is None else 'POST',base+path,data=data,files=files,allow_redirects=False,timeout=10)
    def check(id,expected,actual,ok):
        rows.append([id,expected,str(actual),'PASS' if ok else 'FAIL']); print(*rows[-1],sep=' | ',flush=True)
    def tok(s,path): return re.search(r'name="csrf_token" value="([a-f0-9]+)"',call(s,path).text)[1]
    def login(s,user):
        return call(s,'auth/login.php',{'username':user,'password':'FixtureOnly123!'})
    with (OUT/'server.log').open('w') as log:
        p=subprocess.Popen(['php','-n','-d','extension=fileinfo','-d',f'session.save_path={tmp}','-d','display_errors=0','-d',f'auto_prepend_file={ROOT}/testing/local-component/db-double.php','-S',f'127.0.0.1:{port}','-t',str(ROOT)],env={**os.environ,'QA_CAPTURE':str(trace)},stdout=log,stderr=log)
        try:
            for _ in range(60):
                try:
                    with socket.create_connection(('127.0.0.1',port),timeout=.2): break
                except OSError: time.sleep(.1)
            s=session(); a=session(); guest=session()
            r=login(s,'qa_staff'); check('API-01','302 dashboard',r.status_code,r.status_code==302 and r.headers.get('Location')=='/cleaning/pages/dashboard.php')
            r=login(a,'qa_admin'); check('API-02','Admin login 302',r.status_code,r.status_code==302)
            for i,path in enumerate(['pages/dashboard.php','pages/export_laporan.php','pages/laporan_bulanan.php?export=excel','actions/permintaan_action.php','actions/transaksi_action.php'],3):
                r=call(guest,path); check(f'API-{i:02}','Guest redirected to login',[r.status_code,r.headers.get('Location')],r.status_code==302 and r.headers.get('Location')=='/cleaning/auth/login.php')
            for i,path in enumerate(['pages/users.php','actions/user_action.php','actions/barang_action.php','actions/admin_action.php'],1):
                r=call(s,path); check(f'SEC-{i:02}','Staff denied 403',r.status_code,r.status_code==403)
            for i,path in enumerate(['actions/permintaan_action.php','actions/transaksi_action.php'],8):
                r=call(s,path); check(f'API-{i:02}','GET mutation 405',r.status_code,r.status_code==405)
            for i,path in enumerate(['actions/permintaan_action.php','actions/transaksi_action.php','actions/barang_action.php','actions/user_action.php','actions/admin_action.php'],5):
                r=call(a,path,{'action':'unknown','csrf_token':'incorrect'});check(f'SEC-{i:02}','Wrong CSRF 403',r.status_code,r.status_code==403)
            # Bound parameters: check trace, not a claim about real SQL engine.
            g=session(); marker="qa_fixture' OR 'a'='a"; r=call(g,'auth/login.php',{'username':marker,'password':'wrong'})
            queries=[json.loads(x) for x in trace.read_text().splitlines()]; bound=any('WHERE username = ?' in q[1] and q[2]==[marker] for q in queries)
            check('SEC-10','No login; marker passed as one bound value',[r.status_code,bound],r.status_code==200 and 'Username tidak ditemukan!' in r.text and bound)
            marker='<b id="qa-marker">QA</b>';r=call(s,'pages/stok.php?nama='+requests.utils.quote(marker));check('SEC-11','Escaped reflected text, no raw marker',[r.status_code,'&lt;b' in r.text],r.status_code==200 and marker not in r.text and '&lt;b' in r.text)
            for i,data in enumerate([{'username[]':'qa_staff','password':'dummy'},{'username':'qa_staff','password[]':'dummy'}],12):
                r=call(session(),'auth/login.php',data);check(f'SEC-{i}','Malformed login rejected without 500',r.status_code,r.status_code in (200,400) and not r.headers.get('Location'))
            g=session(); t=tok(g,'auth/register.php');r=call(g,'auth/register.php',{'username[]':'dummy','password':'dummy123','confirm_password':'dummy123','csrf_token':t});check('SEC-14','Malformed registration rejected without 500',r.status_code,r.status_code in (200,400) and 'Registrasi berhasil!' not in r.text)
            t=tok(a,'pages/permintaan.php');
            for i,name in enumerate(['fixture.txt','fixture.png'],15):
                r=call(a,'actions/barang_action.php',{'action':'tambah_barang','nama_barang':'QA fixture','kategori':'chemical','satuan':'pcs','stok_awal':'0','harga_barang':'1','csrf_token':t},files={'gambar':(name,b'plain text, not an image','text/plain')});
                sid=a.cookies.get('PHPSESSID'); saved=(Path(tmp)/('sess_'+sid)).read_text(); check(f'SEC-{i}','Non-image rejected before INSERT',[r.status_code,'danger' in saved],r.status_code==302 and 'danger' in saved and ('Format gambar tidak didukung' in saved or 'Isi file tidak sesuai' in saved))
            old=s.cookies.get('PHPSESSID');call(s,'auth/logout.php');g=session();g.cookies.set('PHPSESSID',old);r=call(g,'pages/dashboard.php');check('SEC-17','Old session rejected after logout',r.status_code,r.status_code==302 and r.headers.get('Location')=='/cleaning/auth/login.php')
        finally: p.terminate();p.wait(timeout=5)
with (OUT/'results.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f);w.writerow(['ID','Expected','Actual','Status']);w.writerows(rows)
print('TOTAL',len(rows),'PASS',sum(x[-1]=='PASS' for x in rows),'FAIL',sum(x[-1]=='FAIL' for x in rows));sys.exit(any(x[-1]!='PASS' for x in rows))
