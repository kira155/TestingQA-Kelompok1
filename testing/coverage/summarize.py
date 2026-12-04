"""Merge Xdebug branch and line hit flags across requests; observed files only."""
import argparse, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def summarize(raw):
    files={}
    for p in sorted(raw.glob('*.json')):
        for filename,data in json.loads(p.read_text()).items():
            try: name=Path(filename).resolve().relative_to(ROOT).as_posix()
            except ValueError: continue
            if not name.startswith('cleaning/') or name.startswith('cleaning/tests/') or not isinstance(data,dict): continue
            f=files.setdefault(name,{'lines':{},'branches':{},'edges':{}})
            for line,hit in (data.get('lines') or {}).items():
                if hit != -2: f['lines'][line]=f['lines'].get(line,False) or hit>0
            for fn,func in (data.get('functions') or {}).items():
                for branch,info in func.get('branches',{}).items() if isinstance(func.get('branches',{}),dict) else enumerate(func.get('branches',[])):
                    key=f'{fn}:{branch}'
                    f['branches'][key]=f['branches'].get(key,False) or bool(info.get('hit'))
                    out=info.get('out',[]); hit=info.get('out_hit',[])
                    if isinstance(out,dict): out=list(out.values())
                    if isinstance(hit,dict): hit=list(hit.values())
                    for i,dest in enumerate(out):
                        edge=f'{key}:{i}:{dest}'
                        f['edges'][edge]=f['edges'].get(edge,False) or (i<len(hit) and bool(hit[i]))
    rows=[]
    for file,metrics in sorted(files.items()):
        r={'file':file}
        for kind in ('lines','branches','edges'):
            hits=sum(metrics[kind].values()); total=len(metrics[kind]); r[kind]={'hit':hits,'total':total,'percent':round(100*hits/total,2) if total else None}
        rows.append(r)
    totals={}
    for kind in ('lines','branches','edges'):
        hit=sum(x[kind]['hit'] for x in rows); total=sum(x[kind]['total'] for x in rows); totals[kind]={'hit':hit,'total':total,'percent':round(100*hit/total,2) if total else None}
    return {'scope':'Xdebug reported basic blocks (branch hit) and executable lines in observed application files only; plus outgoing control-flow edges; not full repository coverage or source-level decision coverage', 'raw_samples':len(list(raw.glob('*.json'))),'files':rows,'total':totals}
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('raw',type=Path); p.add_argument('out',type=Path); a=p.parse_args(); r=summarize(a.raw)
    a.out.parent.mkdir(parents=True,exist_ok=True); a.out.write_text(json.dumps(r,indent=2)+'\n'); print(json.dumps(r['total'],indent=2));
    if not r['raw_samples'] or not r['total']['branches']['total'] or not r['total']['branches']['hit']: raise SystemExit('No usable Xdebug branch data')
