"""Execute authentication KDT against localhost PHP and dummy account adapter.
HTTP response evidence, not a live MySQL or manual browser run.
"""
import argparse,csv,json,os,socket,subprocess,tempfile,time,re
from pathlib import Path
import requests
ROOT=Path(__file__).resolve().parents[2]
p=argparse.ArgumentParser();p.add_argument('--out',required=True);a=p.parse_args();OUT=Path(a.out).resolve();OUT.mkdir(parents=True,exist_ok=True);(OUT/'evidence').mkdir(exist_ok=True)
with (ROOT/'test-cases/keyword-steps.csv').open(encoding='utf-8-sig') as f:steps=list(csv.DictReader(f))
selected=['TC-006','TC-007','REG-007','REG-009','FU-002','E2E-004'];logs=[];summary=[]
with tempfile.TemporaryDirectory() as tmp:
    with socket.socket() as s:s.bind(('127.0.0.1',0));port=s.getsockname()[1]
    base=f'http://127.0.0.1:{port}/cleaning/'
    with (OUT/'server.log').open('w') as log:
        proc=subprocess.Popen(['php','-n','-d',f'session.save_path={tmp}','-d',f'auto_prepend_file={ROOT}/testing/local-component/db-double.php','-S',f'127.0.0.1:{port}','-t',str(ROOT)],env={**os.environ,'QA_CAPTURE':str(Path(tmp)/'trace.jsonl')},stdout=log,stderr=log)
        try:
            for _ in range(60):
                try:
                    with socket.create_connection(('127.0.0.1',port),timeout=.2):break
                except OSError:time.sleep(.1)
            else:raise RuntimeError('Server not ready')
            for id in selected:
                s=requests.Session();s.trust_env=False;data={};current=[x for x in steps if x['ID']==id];status='PASS';passed=0;observations=[];evidence='';r=None;redirect=None
                def get(path):return s.get(base+path,timeout=8,allow_redirects=False)
                def login():
                    a=get('auth/login.php');assert a.status_code==200
                    a=s.post(base+'auth/login.php',data={'username':'qa_staff','password':'FixtureOnly123!'},timeout=8,allow_redirects=False);assert a.status_code==302 and a.headers.get('Location')=='/cleaning/pages/dashboard.php';a=get('pages/dashboard.php');assert a.status_code==200 and '<title>Dashboard</title>' in a.text;return a
                try:
                    if id=='E2E-004':r=login()
                    if id=='TC-006':r=get('auth/login.php');assert r.status_code==200
                    for x in current:
                        k=x['Keyword'];par=x['Parameter'];ev='';actual=''
                        if status!='PASS':logs.append([id,x['Urutan'],k,par,'BLOCKED','Prasyarat gagal','']);continue
                        try:
                            if k=='IsiField':n=par.split('; ')[0];data[n]='invalid_fixture';actual=n+' disiapkan untuk POST'
                            elif k=='KlikTombol':r=s.post(base+'auth/login.php',data=data,timeout=8,allow_redirects=False);assert r.status_code==200;actual='POST HTTP 200'
                            elif k=='PeriksaPesan':assert 'Username tidak ditemukan!' in r.text;actual='Username tidak ditemukan!'
                            elif k=='MasukAkun':r=login();actual='HTTP 302 dashboard; GET dashboard 200'
                            elif k=='KirimRequestUji':r=get('scripts/create_admin.php');actual=f'HTTP {r.status_code}'
                            elif k=='BukaHalaman':
                                target={'Registrasi':'auth/register.php','Kelola User via URL':'pages/users.php','Dashboard via URL':'pages/dashboard.php'}[par];r=get(target);redirect=r.headers.get('Location');actual=f'HTTP {r.status_code}; Location {redirect}'
                                if id=='REG-009':assert r.status_code==302 and redirect=='/cleaning/pages/dashboard.php';r=get('pages/dashboard.php')
                                if id=='E2E-004':assert r.status_code==302 and redirect=='/cleaning/auth/login.php';r=get('auth/login.php')
                            elif k=='PeriksaHalaman':
                                if id=='TC-006':assert '<title>Login | Cleaning Stock Management</title>' in r.text and 'Ringkasan Sistem' not in r.text
                                elif id=='REG-009':assert redirect=='/cleaning/pages/dashboard.php' and r.status_code==200 and '<title>Dashboard</title>' in r.text
                                else:assert redirect=='/cleaning/auth/login.php' and r.status_code==200 and '<title>Login | Cleaning Stock Management</title>' in r.text
                                actual='Halaman sesuai ekspektasi'
                            elif k=='PeriksaRespons':assert r.status_code==403;assert id!='REG-007' or '<form' not in r.text.lower();actual='HTTP 403'
                            elif k=='KeluarAkun':r=get('auth/logout.php');assert r.status_code==302;actual='Logout HTTP 302'
                            elif k=='PeriksaHasil':assert observations;actual='Semua assertion sebelumnya lulus'
                            elif k=='SimpanBukti':
                                ev=f'evidence/{id}.txt';body=re.sub(r'(<input[^>]*name="csrf_token"[^>]*value=")[^"]+',r'\1REDACTED',r.text);(OUT/ev).write_text('\n'.join(observations)+'\n\n'+body,encoding='utf-8');evidence=ev;actual='Respons HTTP tersimpan; bukan screenshot'
                            else:raise RuntimeError(k)
                            observations.append(actual);passed+=1;logs.append([id,x['Urutan'],k,par,'PASS',actual,ev])
                        except Exception as e:status='FAIL';logs.append([id,x['Urutan'],k,par,'FAIL',str(e),'']);print(id,k,str(e),flush=True)
                except Exception as e:status='BLOCKED';logs.extend([id,x['Urutan'],x['Keyword'],x['Parameter'],'BLOCKED',str(e),''] for x in current)
                summary.append([id,status,passed,len(current),evidence,'HTTP PHP localhost; dummy account adapter; no browser/real DB']);print(id,status,passed,len(current),flush=True);s.close()
        finally:proc.terminate();proc.wait(timeout=5)
for name,header,rows in [('cases.csv',['ID','Status','StepsPassed','StepsTotal','Evidence','Scope'],summary),('steps.csv',['ID','Urutan','Keyword','Parameter','Status','Actual','Evidence'],logs)]:
    with (OUT/name).open('w',newline='',encoding='utf-8') as f:w=csv.writer(f);w.writerow(header);w.writerows(rows)
r={'cases':{s:sum(x[1]==s for x in summary) for s in ['PASS','FAIL','BLOCKED']},'steps_pass':sum(x[4]=='PASS' for x in logs),'steps_total':len(logs)};(OUT/'summary.json').write_text(json.dumps(r,indent=2)+'\n');print(r);raise SystemExit(bool(r['cases']['FAIL'] or r['cases']['BLOCKED']))
