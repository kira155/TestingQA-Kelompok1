"""Isolated real-DB HTTP integration. No mock; never points at hosted website.
Requires requests, beautifulsoup4, mysqli, and an imported EMPTY cleaning_qa_test.
Run DB unit checks first. Leaves fixture rows for inspection; recreate the test DB before rerun.
"""
import argparse, csv, datetime, json, os, secrets, socket, subprocess, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[2]
P=argparse.ArgumentParser(); P.add_argument('--php',default='php'); P.add_argument('--out',required=True); P.add_argument('--coverage-dir'); a=P.parse_args()
OUT=Path(a.out).resolve(); OUT.mkdir(parents=True,exist_ok=True)
rows=[]; env={**os.environ,'QA_FIXTURE_PASSWORD':secrets.token_urlsafe(24)}
php_args=[a.php]
if a.coverage_dir:
    coverage=Path(a.coverage_dir).resolve(); coverage.mkdir(parents=True,exist_ok=True)
    env.update(QA_COVERAGE_DIR=str(coverage),XDEBUG_MODE='coverage')
    php_args += ['-d','auto_prepend_file='+str(ROOT/'testing/coverage/collect.php')]
def record(id,expected,actual,ok):
    rows.append([id,expected,str(actual),'PASS' if ok else 'FAIL']); print(*rows[-1],sep=' | ',flush=True)
def fixture(mode):
    p=subprocess.run([a.php,str(Path(__file__).with_name('integration_fixture.php')),mode],env=env,capture_output=True,text=True,timeout=20)
    if p.returncode: raise RuntimeError(p.stderr.strip() or 'Fixture failed')
    return json.loads(p.stdout)
def save(name,r):
    # Redact session-specific CSRF tokens from HTML evidence.
    soup=BeautifulSoup(r.text,'html.parser')
    for node in soup.select('input[name=csrf_token]'): node['value']='[REDACTED]'
    (OUT/(name+'.html')).write_text(str(soup),encoding='utf-8')
def new_session():
    s=requests.Session(); s.trust_env=False; return s
def get(s,base,path): return s.get(base+path,timeout=12,allow_redirects=False)
def login(s,base,user):
    r=s.post(base+'auth/login.php',data={'username':user,'password':env['QA_FIXTURE_PASSWORD']},timeout=12,allow_redirects=False)
    return r.status_code==302 and r.headers.get('Location')=='/cleaning/pages/dashboard.php'
def token(s,base,page):
    r=get(s,base,'pages/'+page+'.php'); node=BeautifulSoup(r.text,'html.parser').select_one('input[name=csrf_token]')
    if r.status_code!=200 or not node: raise RuntimeError('No CSRF token on '+page)
    return node['value']
def post(s,base,endpoint,data,tok):
    return s.post(base+'actions/'+endpoint+'_action.php',data={**data,'csrf_token':tok},timeout=12,allow_redirects=False)
def stock(snap,id): return int(next(x['stok_sekarang'] for x in snap['barang'] if int(x['id_barang'])==id))
def get_id(snap,name): return int(next(x['id_barang'] for x in snap['barang'] if x['nama_barang']==name))
def req_cells(r):
    for tr in BeautifulSoup(r.text,'html.parser').select('tr'):
        if 'QA Request' in tr.get_text():
            fields={td.get('data-label'):td.get_text(' ',strip=True) for td in tr.select('td[data-label]')}
            if 'Sisa' in fields:return [fields['Sisa'],fields['Status']]
    return []
procs=[]; logs=[]; error=None
try:
    if env.get('CLEANING_DB_NAME')!='cleaning_qa_test': raise RuntimeError('BLOCKED: CLEANING_DB_NAME must be cleaning_qa_test')
    initial=fixture('seed'); ids={n:get_id(initial,n) for n in ['QA Request','QA Out','QA Race']}
    with tempfile.TemporaryDirectory() as tmp:
        bases=[]
        try:
            for i in range(2):
                with socket.socket() as sock: sock.bind(('127.0.0.1',0)); port=sock.getsockname()[1]
                log=(OUT/f'php-server-{i+1}.log').open('w'); logs.append(log)
                p=subprocess.Popen([*php_args,'-d',f'session.save_path={tmp}','-S',f'127.0.0.1:{port}','-t',str(ROOT)],env=env,stdout=log,stderr=log); procs.append(p)
                for j in range(60):
                    try:
                        with socket.create_connection(('127.0.0.1',port),timeout=.2): break
                    except OSError: time.sleep(.1)
                else: raise RuntimeError('PHP server did not start')
                bases.append(f'http://127.0.0.1:{port}/cleaning/')
            base,base2=bases; s=new_session(); t=new_session()
            ok=login(s,base,'qa_staff_a') and login(t,base2,'qa_staff_b'); record('INT-01','Two staff logins redirect to dashboard',ok,ok)
            if not ok: raise RuntimeError('Login prerequisite failed')
            r=get(s,base,'pages/users.php'); record('INT-02','Staff users page 403',r.status_code,r.status_code==403)
            day=datetime.date.today().isoformat(); pt=token(s,base,'permintaan')
            item=ids['QA Request']; post(s,base,'permintaan',{'action':'buat_permintaan','id_barang':item,'qty':5,'tanggal':day,'keterangan':'QA integration'},pt)
            snap=fixture('snapshot'); req=[x for x in snap['permintaan'] if int(x['id_barang'])==item]; record('INT-03','Request qty 5 persists',len(req),len(req)==1 and int(req[0]['qty'])==5)
            if len(req)!=1: raise RuntimeError('Request prerequisite failed')
            reqid=req[0]['id_permintaan']
            def receive(q): return post(s,base,'permintaan',{'action':'catat_masuk','id_permintaan':reqid,'qty_masuk':q,'tanggal_masuk':day,'notes':'QA'},pt)
            receive(3); r=get(s,base,'pages/permintaan.php'); save('partial',r); actual=[stock(fixture('snapshot'),item),req_cells(r)]; record('INT-04','Stock 13; remaining 2, Partial',actual,actual==[13,['2','Partial']])
            receive(3); actual=stock(fixture('snapshot'),item); record('INT-05','Excess receipt rejected; stock 13',actual,actual==13)
            receive(2); r=get(s,base,'pages/permintaan.php'); save('complete',r); actual=[stock(fixture('snapshot'),item),req_cells(r)]; record('E2E-001','Stock 15; remaining 0, Complete',actual,actual==[15,['0','Complete']])
            ot=token(s,base,'transaksi_keluar'); ot2=token(t,base2,'transaksi_keluar'); outid=ids['QA Out']; raceid=ids['QA Race']
            def outgoing(sess,b,id,q,tok): return post(sess,b,'transaksi',{'action':'input_transaksi','jenis':'keluar','id_barang':id,'qty':q,'tanggal':day,'notes':'QA'},tok)
            outgoing(s,base,outid,3,ot); snap=fixture('snapshot'); hist=[int(x['qty']) for x in snap['transaksi'] if int(x['id_barang'])==outid and x['jenis']=='keluar']; actual=[stock(snap,outid),hist]; record('E2E-002','Stock 7 and one qty 3 history',actual,actual==[7,[3]])
            outgoing(s,base,outid,8,ot); actual=stock(fixture('snapshot'),outid); record('INT-06','Excess outgoing rejected; stock 7',actual,actual==7)
            with ThreadPoolExecutor(2) as ex:
                f1=ex.submit(outgoing,s,base,raceid,4,ot); f2=ex.submit(outgoing,t,base2,raceid,4,ot2); f1.result(); f2.result()
            snap=fixture('snapshot'); hist=[int(x['qty']) for x in snap['transaksi'] if int(x['id_barang'])==raceid]; actual=[stock(snap,raceid),hist]; record('FU-004','Two parallel HTTP attempts; only one qty 4 persists; stock 1',actual,actual==[1,[4]])
            query=f'?bulan={int(day[5:7])}&tahun={day[:4]}'
            r=get(s,base,'pages/laporan_bulanan.php'+query); save('monthly-report',r)
            x=get(s,base,'pages/laporan_bulanan.php'+query+'&export=excel'); save('monthly-export',x)
            def page_quantities(resp,name):
                row=BeautifulSoup(resp.text,'html.parser').select_one(f'tr[data-nama="{name.lower()}"]')
                if not row:return []
                return [c.get_text(strip=True) for c in row.select('td')]
            def export_quantities(resp,name):
                for row in BeautifulSoup(resp.text,'html.parser').select('tr'):
                    cells=[c.get_text(strip=True) for c in row.select('td')]
                    if len(cells)==14 and cells[2]==name:return [cells[i] for i in (5,6,8,10,12)]
                return []
            exp=[export_quantities(x,'QA Request'),export_quantities(x,'QA Out')]; page=[page_quantities(r,'QA Request'),page_quantities(r,'QA Out')]
            # Report columns: number, name, unit, price, opening, request qty/value, in qty/value, out qty/value, closing qty/value.
            pg=[[c[i] for i in (4,5,7,9,11)] if len(c)>=13 else [] for c in page]
            expected=[['10','5','5','-','15'],['10','-','-','3','7']]
            actual={'page':pg,'export':exp,'attachment':x.headers.get('Content-Disposition','')}
            record('E2E-003','Monthly page and HTML .xls export quantities agree; attachment',actual,r.status_code==200 and x.status_code==200 and pg==expected and exp==expected and 'attachment' in actual['attachment'])
            # Invalid item must be rejected by action without DB mutation or HTTP 500.
            before=fixture('snapshot'); nonexistent=max(int(x['id_barang']) for x in before['barang'])+10000
            bad=post(s,base,'permintaan',{'action':'buat_permintaan','id_barang':nonexistent,'qty':2,'tanggal':day},pt)
            bad_page=get(s,base,'pages/permintaan.php'); after=fixture('snapshot')
            save('invalid-item',bad_page)
            record('SRC-015','Unknown item redirects with warning; requests unchanged',{'status':bad.status_code,'unchanged':before==after},bad.status_code==302 and bad_page.status_code==200 and 'Barang tidak ditemukan.' in bad_page.text and before==after)
            # CLI provisioning: valid account, password hash, duplicate rejection, browser guard.
            env.update(CLEANING_ADMIN_USER='qa_cli_admin',CLEANING_ADMIN_PASSWORD=env['QA_FIXTURE_PASSWORD'])
            cmd=[*php_args,str(ROOT/'cleaning/scripts/create_admin.php')]
            created=subprocess.run(cmd,env=env,capture_output=True,text=True,timeout=15)
            duplicate=subprocess.run(cmd,env=env,capture_output=True,text=True,timeout=15)
            check=fixture('admin-check'); admin=new_session(); admin_ok=login(admin,base,'qa_cli_admin')
            blocked=get(admin,base,'scripts/create_admin.php').status_code
            cli_actual={'created':created.returncode,'duplicate':duplicate.returncode,'role':check['role'],'hash_ok':check['hash_ok'],'login':admin_ok,'http_guard':blocked}
            record('REG-008','CLI creates hashed admin, rejects duplicate and web access; admin can log in',cli_actual,created.returncode==0 and duplicate.returncode==1 and 'sudah terdaftar' in duplicate.stderr and check=={'role':'admin','hash_ok':True} and admin_ok and blocked==403 and env['CLEANING_ADMIN_PASSWORD'] not in created.stdout+created.stderr+duplicate.stdout+duplicate.stderr)
            # >60 requests: oldest partial must be counted even outside visible history.
            snap=fixture('pending-seed')
            r=get(s,base,'pages/permintaan.php'); incoming=get(s,base,'pages/transaksi_masuk.php'); save('pending-request',r); save('pending-incoming',incoming)
            def card(resp,label):
                for c in BeautifulSoup(resp.text,'html.parser').select('.summary-card'):
                    if c.select_one('small') and c.select_one('small').get_text(strip=True)==label:
                        return int(c.select_one('strong').get_text(strip=True).replace(',',''))
                return None
            expected=[0,0]
            for req in snap['permintaan']:
                ref='REQ-'+str(req['id_permintaan']); received=sum(int(tx['qty']) for tx in snap['transaksi'] if tx['jenis']=='masuk' and tx['id_barang']==req['id_barang'] and ((tx['notes'] or '')==ref or (tx['notes'] or '').startswith(ref+' | ')))
                remaining=max(0,int(req['qty'])-received); expected[0]+=int(remaining>0); expected[1]+=remaining
            actual={'request':[card(r,'Pending Request'),card(r,'Sisa Belum Masuk')],'incoming':[card(incoming,'Pending Request'),card(incoming,'Total Qty Pending')],'db':expected,'requests':len(snap['permintaan'])}
            record('FU-009','Both pages equal DB [64,129] with >60 requests and old partial',actual,r.status_code==200 and incoming.status_code==200 and actual['requests']>60 and actual['request']==actual['incoming']==expected==[64,129])
            get(s,base,'auth/logout.php'); r=get(s,base,'pages/dashboard.php'); record('E2E-004','Private dashboard redirects after logout',f'{r.status_code} {r.headers.get("Location")}',r.status_code==302 and r.headers.get('Location')=='/cleaning/auth/login.php')
            (OUT/'db-snapshot.json').write_text(json.dumps(fixture('snapshot'),indent=2),encoding='utf-8')
        finally:
            for p in procs:p.terminate()
            for p in procs:p.wait(timeout=8)
            for log in logs:log.close()
except Exception as e:
    error=str(e); print('BLOCKED/ERROR:',error)
finally:
    with (OUT/'integration-results.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(['ID','Expected','Actual','Status']);w.writerows(rows)
    result={'executed':len(rows),'pass':sum(x[-1]=='PASS' for x in rows),'fail':sum(x[-1]=='FAIL' for x in rows),'error':error}
    (OUT/'integration-summary.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(result)
raise SystemExit(2 if error else int(any(x[-1]=='FAIL' for x in rows)))
