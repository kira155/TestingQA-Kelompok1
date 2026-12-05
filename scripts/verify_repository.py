#!/usr/bin/env python3
"""Pemeriksaan konsistensi artefak QA, tanpa akses web, database, atau dependensi tambahan."""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / 'test-cases' / 'test-cases.csv'


def check():
    problems = []
    for folder in ('cleaning', 'testing', 'docs', 'scripts', '.github/workflows'):
        for path in (ROOT / folder).rglob('*'):
            if path.is_file() and path.suffix in {'.php', '.py', '.md', '.sql', '.yml'}:
                if re.search(r'^(?:<{7} |>{7} )', path.read_text(encoding='utf-8-sig'), re.M):
                    problems.append('Konflik merge belum diselesaikan: ' + str(path.relative_to(ROOT)))
    with CSV.open('r', encoding='utf-8-sig', newline='') as handle:
        rows = list(csv.DictReader(handle))
    ids = [row['ID'].strip() for row in rows]

    if len(ids) != 30:
        problems.append(f'Diharapkan 30 test case historis; ditemukan {len(ids)}.')
    if len(ids) != len(set(ids)):
        problems.append('ID test case duplikat ditemukan.')
    expected = [f'TC-{i:03d}' for i in range(1, 31)]
    if ids != expected:
        problems.append('Urutan atau ID test case tidak sesuai TC-001 s.d. TC-030.')
    if any(not row['Status'].strip() for row in rows):
        problems.append('Ada status test case yang kosong.')

    missing_evidence = []
    evidence_ref = set()
    for row in rows:
        for item in row.get('Evidence', '').split(';'):
            item = item.strip()
            if not item or item.lower() in {'-', 'belum teridentifikasi', 'n/a'}:
                continue
            if '/' in item or '\\' in item or not item.lower().endswith('.png'):
                problems.append(f"Format evidence tidak dikenal pada {row['ID']}: {item}")
                continue
            evidence_ref.add(item)
            path = ROOT / 'evidence' / item
            if not path.is_file():
                missing_evidence.append(f"{row['ID']}: {item}")
            elif path.read_bytes()[:8] != b'\x89PNG\r\n\x1a\n':
                problems.append(f'Bukan berkas PNG valid: {item}')
    if missing_evidence:
        problems.append('Bukti yang direferensikan belum ditemukan: ' + ', '.join(missing_evidence))

    for document in (ROOT / 'README.md', ROOT / 'results/test-execution-report.md'):
        content = document.read_text(encoding='utf-8')
        for raw_link in re.findall(r'\]\(([^)]+)\)', content):
            target = raw_link.split('#', 1)[0].strip()
            if not target or '://' in target or target.startswith(('mailto:', '#')):
                continue
            if not (document.parent / target).exists():
                problems.append(f'Link rusak pada {document.relative_to(ROOT)}: {target}')

    def load_csv(name):
        with (ROOT / 'test-cases' / name).open(encoding='utf-8-sig', newline='') as f:
            return list(csv.DictReader(f))
    cases = load_csv('keyword-test-cases.csv')
    steps = load_csv('keyword-steps.csv')
    library = load_csv('keyword-library.csv')
    case_ids = {x['ID'] for x in cases}
    keywords = {x['Keyword'] for x in library}
    if len(cases) != 56 or len(case_ids) != 56 or not set(ids).issubset(case_ids):
        problems.append('Daftar 56 kasus KDT tidak konsisten.')
    if len(keywords) != len(library):
        problems.append('Keyword duplikat.')
    for case in cases:
        group = [x for x in steps if x['ID'] == case['ID']]
        if not group or [int(x['Urutan']) for x in group] != list(range(1, len(group)+1)):
            problems.append('Urutan keyword tidak lengkap: ' + case['ID'])
        if not case['Expected_Result'] or not case['Precondition']:
            problems.append('Expected result / precondition kosong: ' + case['ID'])
        if case['Status'] in {'PASS', 'FAIL', 'PARTIAL'} and not all(case[k] for k in ('Actual_Result', 'Tester', 'Tanggal', 'Bukti_Baru')):
            problems.append('Hasil manual belum lengkap: ' + case['ID'])
        if case['Status'] == 'PARTIAL' and not (ROOT / case['Bukti_Baru']).is_file():
            problems.append('Bukti parsial hilang: ' + case['ID'])
    if any(x['Keyword'] not in keywords or x['ID'] not in case_ids for x in steps):
        problems.append('Referensi keyword atau ID tidak dikenal.')
    print(f'KDT: {len(cases)} kasus, {len(steps)} langkah, {len(keywords)} keyword')

    # Cegah terulangnya salah upload file kosong atau nama folder tanggal ber-spasi.
    for path in (ROOT / 'results').iterdir():
        if re.fullmatch(r'\d{4}-\d{2}-\d{2}\s*', path.name):
            if not path.is_dir() or path.name != path.name.strip():
                problems.append('Folder tanggal tidak valid: ' + path.name)
            elif not (path / 'report.md').is_file():
                problems.append('Laporan harian hilang: ' + path.name)
    for path in (ROOT / 'cleaning/actions').iterdir():
        if path.name.startswith('test_') or path.name.endswith('_test_driver.php'):
            problems.append('Script pengujian salah folder: ' + path.name)
    latest = ROOT / 'results/2026-12-04-final'
    if latest.is_dir():
        with (latest / 'kdt-traceability.csv').open(encoding='utf-8-sig', newline='') as f:
            mapped = list(csv.DictReader(f))
        if len(mapped) != 56 or {x['ID'] for x in mapped} != case_ids:
            problems.append('Pemetaan KDT lokal tidak lengkap.')
        with (latest / 'browser-results.csv').open(encoding='utf-8', newline='') as f:
            for row in csv.DictReader(f):
                img = latest / row['Evidence']
                if not img.is_file() or img.read_bytes()[:8] != b'\x89PNG\r\n\x1a\n':
                    problems.append('Bukti DOM offline tidak valid: ' + row['ID'])

    screenshots = list((ROOT / 'evidence').glob('*.png'))
    print(f'Test case CSV: {len(rows)} | ID unik: {len(set(ids))}')
    print(f'Evidence tercantum: {len(evidence_ref)} | PNG tersedia: {len(screenshots)}')
    print('Pemeriksaan: ID, status, referensi evidence, tanda tangan PNG, dan tautan Markdown.')
    if problems:
        print('\nGAGAL:')
        for item in problems:
            print(' - ' + item)
        return 1
    print('LULUS: konsistensi repository terverifikasi secara lokal.')
    return 0


if __name__ == '__main__':
    sys.exit(check())
