"""Merge disjoint suite results without converting related assertions into KDT PASS."""
import argparse,csv,json
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
p=argparse.ArgumentParser();p.add_argument('--out',required=True);p.add_argument('suites',nargs='+');a=p.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
cases=read(ROOT/'test-cases/keyword-test-cases.csv');steps=read(ROOT/'test-cases/keyword-steps.csv');results={};step_results={}
for name in a.suites:
    d=Path(name)
    for c in read(d/'cases.csv'):
        if c['Status']=='NOT RUN':continue
        id=c['ID'];assert id not in results,('Duplicate case',id);results[id]=dict(c,Suite=str(d))
    for s in read(d/'steps.csv'):
        if s['Status']=='NOT RUN':continue
        key=(s['ID'],s['Urutan']);assert key not in step_results,('Duplicate step',key);step_results[key]=dict(s,Suite=str(d))
cs=[];ss=[]
for c in cases:
    id=c['ID'];group=[s for s in steps if s['ID']==id];g=[]
    for s in group:
        r=step_results.get((id,s['Urutan']),dict(s,Status='NOT RUN',Actual='',Evidence='',Suite=''));assert r['Keyword']==s['Keyword'] and r['Parameter']==s['Parameter'];g.append(r)
    ss.extend(g);counts=Counter(s['Status'] for s in g);status=results.get(id,{}).get('Status','NOT RUN');assert status!='PASS' or counts['PASS']==len(g);cs.append(dict(ID=id,Scenario=c['Skenario'],Status=status,StepsPassed=counts['PASS'],StepsTotal=len(g),Evidence=results.get(id,{}).get('Evidence',''),Scope=results.get(id,{}).get('Scope','Belum dieksekusi'),Suite=results.get(id,{}).get('Suite','')))
for filename,data in [('cases.csv',cs),('steps.csv',ss)]:
    with (out/filename).open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
r={'cases':dict(Counter(x['Status'] for x in cs)),'steps':dict(Counter(x['Status'] for x in ss)),'total_cases':len(cs),'total_steps':len(ss)};(out/'summary.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
