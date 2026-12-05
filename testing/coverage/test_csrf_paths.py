"""White-box basis/condition tests for cleaning_require_post_csrf only.
Each input executes actual PHP guard in isolated process, records status/continuation.
"""
import subprocess,tempfile,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
code='''session_start();$_SESSION=['cleaning_csrf'=>'qa-fixture-token'];$_SERVER['REQUEST_METHOD']=$argv[1];$kind=$argv[2];if($kind==='array')$_POST['csrf_token']=['qa-fixture-token'];elseif($kind==='wrong')$_POST['csrf_token']='wrong';elseif($kind==='valid')$_POST['csrf_token']='qa-fixture-token';register_shutdown_function(function(){echo "\\nQA_STATUS=".(http_response_code()?:200);});require $argv[3];cleaning_require_post_csrf();echo "QA_CONTINUE";'''
rows=[]
with tempfile.TemporaryDirectory() as t:
    for method,kind,expected in [('GET','valid',405),('PUT','valid',405),('POST','missing',403),('POST','array',403),('POST','wrong',403),('POST','valid',200)]:
        r=subprocess.run(['php','-n','-d',f'session.save_path={t}','-r',code,method,kind,str(ROOT/'cleaning/includes/csrf.php')],capture_output=True,text=True,timeout=10)
        ok=r.returncode==0 and f'QA_STATUS={expected}' in r.stdout and ('QA_CONTINUE' in r.stdout)==(expected==200)
        rows.append({'method':method,'token':kind,'expected':expected,'actual':r.stdout.strip(),'status':'PASS' if ok else 'FAIL'})
print(json.dumps(rows,indent=2,ensure_ascii=False));raise SystemExit(any(x['status']=='FAIL' for x in rows))
