"""HTTP localhost with dummy user adapter. Not real DB authentication."""
import os, tempfile, time, socket, subprocess, requests, re, csv, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; OUT=Path(sys.argv[1]); OUT.mkdir(parents=True,exist_ok=True); rows=[]
with tempfile.TemporaryDirectory() as tmp:
    with socket.socket() as sock: sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
    base=f'http://127.0.0.1:{port}/cleaning/'
    with (OUT/'http-php.log').open('w') as log:
        proc=subprocess.Popen(['php','-n','-d',f'session.save_path={tmp}','-d',f'auto_prepend_file={Path(__file__).with_name("db-double.php")}','-S',f'127.0.0.1:{port}','-t',str(ROOT)],env={**os.environ,'QA_CAPTURE':str(Path(tmp)/'trace.jsonl')},stdout=log,stderr=log)
        try:
            for _ in range(50):
                try:
                    with socket.create_connection(('127.0.0.1',port),timeout=.2): break
                except OSError: time.sleep(.1)
            def record(id,expected,actual,ok):
                rows.append([id,expected,actual,'PASS' if ok else 'FAIL']);print(*rows[-1],sep=' | ')
            s=requests.Session();s.trust_env=False
            for id,u,p,msg in [('H01','','','Username dan password wajib diisi!'),('H02','qa_staff','','Username dan password wajib diisi!'),('H03','not_registered','dummy','Username tidak ditemukan!'),('H04','qa_staff','bad','Password salah!')]:
                r=s.post(base+'auth/login.php',data={'username':u,'password':p},allow_redirects=False,timeout=5);record(id,msg,f'HTTP {r.status_code}; pesan={msg in r.text}',r.status_code==200 and msg in r.text)
            r=s.post(base+'auth/login.php',data={'username':'qa_staff','password':'FixtureOnly123!'},allow_redirects=False,timeout=5); record('H05','302 dashboard',f'{r.status_code} {r.headers.get("Location")}',r.status_code==302 and r.headers.get('Location')=='/cleaning/pages/dashboard.php')
            r=s.get(base+'pages/users.php',allow_redirects=False,timeout=5);record('H06','Staff ditolak 403',f'HTTP {r.status_code}',r.status_code==403)
            r=s.get(base+'auth/register.php',allow_redirects=False,timeout=5);record('H07','Register saat login redirect',f'{r.status_code} {r.headers.get("Location")}',r.status_code==302 and r.headers.get('Location')=='/cleaning/pages/dashboard.php')
            r=s.get(base+'auth/logout.php',allow_redirects=False,timeout=5); r2=s.get(base+'pages/dashboard.php',allow_redirects=False,timeout=5);record('H08','Logout; akses privat redirect login',f'{r.status_code}; {r2.status_code} {r2.headers.get("Location")}',r.status_code==302 and r2.status_code==302 and r2.headers.get('Location')=='/cleaning/auth/login.php')
            s=requests.Session();s.trust_env=False;r=s.get(base+'auth/register.php',timeout=5);token=re.search(r'name="csrf_token" value="([a-f0-9]+)"',r.text).group(1)
            r=s.post(base+'auth/register.php',data={'username':'dummy_new','password':'FixtureOnly123!','confirm_password':'FixtureOnly123!','role':'admin','csrf_token':token},timeout=5); import json
            trace=[json.loads(line) for line in (Path(tmp)/'trace.jsonl').read_text().splitlines()]; inserts=[x for x in trace if 'INSERT INTO users' in x[1]]; role=inserts[-1][2][-1] if inserts else None;record('H09','Role registrasi dipaksa staff',f'Role parameter INSERT={role}',role=='staff' and 'Registrasi berhasil!' in r.text)
        finally:proc.terminate();proc.wait(timeout=5)
with (OUT/'http-results.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f);w.writerow(['ID','Expected','Actual','Status']);w.writerows(rows)
print('TOTAL',len(rows),'PASS',sum(x[-1]=='PASS' for x in rows),'FAIL',sum(x[-1]=='FAIL' for x in rows)); raise SystemExit(any(x[-1]=='FAIL' for x in rows))
