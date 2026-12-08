#!/usr/bin/env python3
"""Audit stored KDT results against source procedures; does not execute browser tests."""
import csv
from pathlib import Path
from collections import Counter
ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'results/2026-12-05-verifikasi'

def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def require(condition, message):
    if not condition:
        raise ValueError(message)

def main():
    cases = rows(ROOT / 'test-cases/keyword-test-cases.csv')
    steps = rows(ROOT / 'test-cases/keyword-steps.csv')
    ids = {r['ID'] for r in cases}
    expected = {(r['ID'],r['Urutan']):(r['Keyword'],r['Parameter']) for r in steps}
    require(len(cases)==len(ids)==56 and len(steps)==len(expected)==308, 'Source procedures inconsistent')
    nsteps = Counter(r['ID'] for r in steps)
    for engine in ('chromium','firefox','webkit'):
        folder = BASE / engine
        cr = rows(folder/'kasus.csv'); sr = rows(folder/'langkah.csv')
        actual = {(r['ID'],r['Urutan']):(r['Keyword'],r['Parameter']) for r in sr}
        require(len(cr)==56 and {r['ID'] for r in cr}==ids, engine+': missing/duplicate case')
        require(len(sr)==308 and actual==expected, engine+': keyword procedure mismatch')
        for r in cr:
            require(r['Status']=='PASS' and int(r['LangkahLulus'])==int(r['JumlahLangkah'])==nsteps[r['ID']], engine+': case/step mismatch '+r['ID'])
            require(bool(r['Aktual'].strip()) and bool(r['Bukti']) and (folder/r['Bukti']).is_file(), engine+': case evidence missing '+r['ID'])
        for r in sr:
            require(r['Status']=='PASS' and bool(r['Aktual'].strip()), engine+': step result missing '+r['ID']+'/'+r['Urutan'])
            require(not r['Bukti'] or (folder/r['Bukti']).is_file(), engine+': step evidence missing')
        print(f'{engine}: 56/56 case IDs, 308/308 exact keyword and parameter matches, PASS and evidence references verified')
    print('Manual status:', dict(Counter(r['Status'] for r in cases)))
    print('PASS: historical automated evidence consistency; not a new runtime execution or human approval.')

if __name__ == '__main__':
    main()
