"""Interactive manual KDT recorder. The operator, not this script, executes each step.
Resume from generated session; original historical CSV is never overwritten.
"""
import argparse,csv,datetime,shutil,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--tester',required=True);p.add_argument('--environment',required=True);p.add_argument('--out',required=True);p.add_argument('--case',action='append');p.add_argument('--list',action='store_true');a=p.parse_args()
OUT=Path(a.out).resolve();OUT.mkdir(parents=True,exist_ok=True)
def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
cases=read(ROOT/'test-cases/keyword-test-cases.csv');steps=read(ROOT/'test-cases/keyword-steps.csv');library={x['Keyword']:x for x in read(ROOT/'test-cases/keyword-library.csv')}
selected=set(a.case or [x['ID'] for x in cases]);unknown=selected-{x['ID'] for x in cases}
if unknown:p.error('Unknown case: '+','.join(sorted(unknown)))
path=OUT/'case-results.csv'; step_path=OUT/'step-results.csv'
old=read(path) if path.exists() else [];old_steps=read(step_path) if step_path.exists() else []
case_fields=['ID','Status','Actual_Result','Tester','Tanggal','Environment','Bukti_Baru'];step_fields=['ID','Urutan','Keyword','Parameter','Status','Actual','Tester','Tanggal','Environment']
def write(path,rows,fields):
    temp=path.with_suffix('.tmp')
    with temp.open('w',newline='',encoding='utf-8-sig') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
    temp.replace(path)
def ask(prompt,allowed=None):
    while True:
        v=input(prompt).strip()
        if v and (allowed is None or v.upper() in allowed):return v.upper() if allowed else v
        print('Isi nilai yang valid.')
for c in cases:
    id=c['ID']
    if id not in selected:continue
    group=[s for s in steps if s['ID']==id]
    print('\n'+id+' - '+c['Skenario']);print('Precondition:',c['Precondition'],'\nData:',c['Test_Data'],'\nExpected:',c['Expected_Result'])
    if a.list:
        for s in group:print(s['Urutan'],s['Keyword'],s['Parameter'])
        continue
    if any(r['ID']==id for r in old):
        if ask('Sudah dicatat. Ulangi? Y/N: ',{'Y','N'})=='N':continue
    proceed=ask('Precondition terpenuhi? Y/N/S (skip): ',{'Y','N','S'})
    if proceed=='S':continue
    stamp=datetime.datetime.now().astimezone().isoformat(timespec='seconds'); recorded=[];status='BLOCKED'; evidence=''
    if proceed=='N':actual=ask('Kendala nyata: ')
    else:
        for s in group:
            print(f"{s['Urutan']}. {s['Keyword']} — {s['Parameter']}")
            print('Definisi:', ' | '.join(v for k,v in library[s['Keyword']].items() if k!='Keyword' and v))
            state=ask('Hasil langkah P (pass)/F (fail)/B (blocked): ',{'P','F','B'})
            observed=ask('Observasi aktual: '); recorded.append(dict(ID=id,Urutan=s['Urutan'],Keyword=s['Keyword'],Parameter=s['Parameter'],Status={'P':'PASS','F':'FAIL','B':'BLOCKED'}[state],Actual=observed,Tester=a.tester,Tanggal=stamp,Environment=a.environment))
            if state!='P':break
        status='FAIL' if any(r['Status']=='FAIL' for r in recorded) else 'BLOCKED' if any(r['Status']=='BLOCKED' for r in recorded) else 'PASS'
        actual=ask('Ringkasan hasil aktual terhadap expected: ')
        if status in {'PASS','FAIL'}:
            while True:
                raw=input('Path bukti PNG/JPG/TXT (atau kosong untuk PARTIAL): ').strip().strip('"')
                if not raw:
                    if status=='PASS':status='PARTIAL'
                    actual+=' [Bukti belum dilampirkan]'
                    break
                src=Path(raw).expanduser()
                if src.is_file() and src.suffix.lower() in {'.png','.jpg','.jpeg','.txt'}:
                    dest=OUT/'evidence'/f'{id}-{datetime.datetime.now().strftime("%Y%m%d%H%M%S%f")}{src.suffix.lower()}';dest.parent.mkdir(exist_ok=True);shutil.copy2(src,dest);evidence=str(dest.relative_to(OUT));break
                print('File tidak ditemukan atau format tidak sesuai.')
    old=[r for r in old if r['ID']!=id]+[dict(ID=id,Status=status,Actual_Result=actual,Tester=a.tester,Tanggal=stamp,Environment=a.environment,Bukti_Baru=evidence)]
    old_steps=[r for r in old_steps if r['ID']!=id]+recorded
    write(path,old,case_fields);write(step_path,old_steps,step_fields)
if not a.list:
    from collections import Counter
    print('Status sesi (kasus lain NOT RUN):',dict(Counter(r['Status'] for r in old)),'NOT RUN:',len(cases)-len(old))
