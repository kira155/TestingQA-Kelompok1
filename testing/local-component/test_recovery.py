"""Functional recovery (not load/performance): PHP restart and session lifecycle.
Uses dummy DB adapter, temporary session directory. No production traffic.
"""
import json,os,socket,subprocess,tempfile,time
from pathlib import Path
import requests
ROOT=Path(__file__).resolve().parents[2];rows=[]
def record(id,expected,actual,ok):rows.append(dict(id=id,expected=expected,actual=actual,status='PASS' if ok else 'FAIL'))
with tempfile.TemporaryDirectory() as tmp:
    with socket.socket() as s:s.bind(('127.0.0.1',0));port=s.getsockname()[1]
    base=f'http://127.0.0.1:{port}/cleaning/';p=None;s=requests.Session();s.trust_env=False
    def start():
        p=subprocess.Popen(['php','-n','-d',f'session.save_path={tmp}','-d',f'auto_prepend_file={ROOT}/testing/local-component/db-double.php','-S',f'127.0.0.1:{port}','-t',str(ROOT)],env={**os.environ,'QA_CAPTURE':str(Path(tmp)/'trace.jsonl')},stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        for _ in range(60):
            try:
                with socket.create_connection(('127.0.0.1',port),timeout=.2):return p
            except OSError:time.sleep(.1)
        p.terminate();p.wait();raise RuntimeError('Server not ready')
    def get(path):return s.get(base+path,timeout=5,allow_redirects=False)
    def login():return s.post(base+'auth/login.php',data={'username':'qa_staff','password':'FixtureOnly123!'},timeout=5,allow_redirects=False)
    try:
        p=start();r=login();record('REC-01','Login 302',r.status_code,r.status_code==302 and r.headers.get('Location')=='/cleaning/pages/dashboard.php');r=get('pages/dashboard.php');record('REC-02','Dashboard 200',r.status_code,r.status_code==200)
        p.terminate();p.wait(timeout=5);p=None
        try:get('pages/dashboard.php');unavailable=False
        except requests.ConnectionError:unavailable=True
        record('REC-03','Stopped server unavailable',unavailable,unavailable)
        p=start();r=get('pages/dashboard.php');record('REC-04','Dashboard restored using persistent test session',r.status_code,r.status_code==200 and '<title>Dashboard</title>' in r.text)
        get('auth/logout.php');r=get('pages/dashboard.php');record('REC-05','Logout invalidates access',r.status_code,r.status_code==302 and r.headers.get('Location')=='/cleaning/auth/login.php')
        r=login();r2=get('pages/dashboard.php');record('REC-06','New login after recovery',{'login':r.status_code,'dashboard':r2.status_code},r.status_code==302 and r2.status_code==200)
    finally:
        if p is not None:p.terminate();p.wait(timeout=5)
        s.close()
print(json.dumps(rows,indent=2));raise SystemExit(any(x['status']=='FAIL' for x in rows))
