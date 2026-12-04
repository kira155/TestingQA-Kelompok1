"""Retest halaman stok: PHP asli, adapter query SQLite dan data dummy.
Jalankan: python cleaning/tests/test_stock_filter.py
"""
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
from html import unescape
from urllib.parse import urlencode

HERE = Path(__file__).resolve().parent


def query():
    req = json.load(sys.stdin)
    db = sqlite3.connect(':memory:')
    db.row_factory = sqlite3.Row
    db.executescript('''
        CREATE TABLE barang (id_barang INTEGER PRIMARY KEY, nama_barang TEXT,
            kategori TEXT, satuan TEXT, stok_awal INTEGER, stok_sekarang INTEGER);
        CREATE TABLE transaksi (id_barang INTEGER, jenis TEXT, qty INTEGER);
        INSERT INTO barang VALUES
          (1,'Sabun Tangan','chemical','liter',5,99),
          (2,'Sabun Lantai','chemical','liter',2,2),
          (3,'Kain Pel','peralatan','pcs',4,4),
          (4,'Sapu','peralatan','pcs',5,5),
          (5,'Sikat','peralatan','pcs',0,0),
          (6,'Pembersih & Kaca','chemical','liter',10,10);
        INSERT INTO transaksi VALUES (1,'masuk',3),(1,'masuk',2),
          (1,'keluar',6),(2,'keluar',1),(6,'keluar',10);
    ''')
    print(json.dumps([dict(r) for r in db.execute(req['sql'], req['params'])]))


def render(params=None):
    env = dict(os.environ, QA_PYTHON=sys.executable, QA_STOCK_SCRIPT=str(Path(__file__).resolve()))
    return subprocess.run(['php', '-n', '-d', 'display_errors=stderr',
        str(HERE / 'stock_test_driver.php'), urlencode(params or {})],
        capture_output=True, text=True, env=env, timeout=15)


def plain(s):
    return ' '.join(unescape(re.sub(r'<[^>]*>', '', s)).split())


def rows(html):
    body = re.search(r'<tbody>(.*?)</tbody>', html, re.S).group(1)
    cells = [[plain(c) for c in re.findall(r'<td\b[^>]*>(.*?)</td>', tr, re.S)]
             for tr in re.findall(r'<tr\b[^>]*>(.*?)</tr>', body, re.S)]
    return {c[1]: c for c in cells if len(c) == 9}


def result(params=None):
    p = render(params)
    if p.returncode != 0:
        raise AssertionError(p.stderr.strip().splitlines()[0])
    return p.stdout, rows(p.stdout)


ALL = {'Sabun Tangan', 'Sabun Lantai', 'Kain Pel', 'Sapu', 'Sikat', 'Pembersih & Kaca'}
CHEM = {'Sabun Tangan', 'Sabun Lantai', 'Pembersih & Kaca'}
EQUIP = {'Kain Pel', 'Sapu', 'Sikat'}
LOW = {'Sabun Tangan', 'Sabun Lantai', 'Kain Pel'}
EMPTY = {'Sikat', 'Pembersih & Kaca'}


def names(params, expected):
    h, r = result(params)
    return set(r) == expected, f"baris={sorted(r)}; jumlah={len(r)}"


def aggregate():
    _, r = result()
    c = r['Sabun Tangan']
    return c[3:7] == ['5','+5','-6','4'], f"awal/masuk/keluar/akhir={c[3:7]} (cache dummy=99)"


def boundary():
    _, r = result()
    values = {n: (r[n][6], r[n][8].split()[0]) for n in ['Sikat','Sabun Lantai','Kain Pel','Sapu']}
    return list(values.values()) == [('0','Habis'),('1','Menipis'),('4','Menipis'),('5','Cukup')], str(values)


def no_match():
    h, r = result({'nama':'BarangTidakAdaXYZ987'})
    return not r and h.count('Tidak ada barang ditemukan.') == 2, f"baris={len(r)}; pesan kosong desktop+mobile={h.count('Tidak ada barang ditemukan.')}"


def reset():
    h, r = result({'kategori':'chemical','nama':'Sabun','status':'menipis'})
    h2, r2 = result()
    return 'href="stok.php"' in h and set(r2) == ALL, f"hasil sebelum={len(r)}, setelah URL reset={len(r2)}"


def mobile():
    h, r = result({'status':'menipis'})
    cards = [plain(x) for x in re.findall(r'<div class="stock-name">(.*?)</div>', h, re.S)]
    return set(cards) == set(r) == LOW, f"nama kartu={sorted(cards)}"


def escaping():
    h, r = result({'nama':'Pembersih & Kaca'})
    return set(r) == {'Pembersih & Kaca'} and 'Pembersih &amp; Kaca' in h, f"baris={list(r)}; HTML escaped={'Pembersih &amp; Kaca' in h}"


def invalid_array():
    p = render({'nama[]':'Sabun'})
    error = next((line for line in (p.stderr+'\n'+p.stdout).splitlines() if 'TypeError' in line), '')
    return p.returncode == 0 and not error, f"exit={p.returncode}; {error.strip() or 'tidak ada TypeError'}"


def main():
    tests = [
      ('ST-R01','Semua barang',lambda:names({},ALL)),
      ('ST-R02','Kategori Chemical',lambda:names({'kategori':'chemical'},CHEM)),
      ('ST-R03','Kategori Peralatan',lambda:names({'kategori':'peralatan'},EQUIP)),
      ('ST-R04','Cari nama Sabun',lambda:names({'nama':'Sabun'},{'Sabun Tangan','Sabun Lantai'})),
      ('ST-R05','Pencarian tidak ditemukan',no_match),
      ('ST-R06','Spasi pencarian',lambda:names({'nama':'  Sabun  '},{'Sabun Tangan','Sabun Lantai'})),
      ('ST-R07','Status Habis',lambda:names({'status':'habis'},EMPTY)),
      ('ST-R08','Status Menipis',lambda:names({'status':'menipis'},LOW)),
      ('ST-R09','Status Cukup',lambda:names({'status':'cukup'},{'Sapu'})),
      ('ST-R10','Kombinasi kategori, nama dan status',lambda:names({'kategori':'chemical','nama':'Sabun','status':'menipis'},{'Sabun Tangan','Sabun Lantai'})),
      ('ST-R11','Hitung stok dari riwayat',aggregate),
      ('ST-R12','Batas status 0,1,4,5',boundary),
      ('ST-R13','Reset melalui URL',reset),
      ('ST-R14','Data kartu mobile vs tabel',mobile),
      ('ST-R15','Nama berkarakter ampersand',escaping),
      ('ST-R16','Parameter nama berbentuk array',invalid_array),
      ('ST-R17','Parameter kategori berbentuk array',lambda:names({'kategori[]':'chemical'},ALL)),
      ('ST-R18','Parameter status berbentuk array',lambda:names({'status[]':'habis'},ALL)),
    ]
    print('Pengujian komponen stok | PHP CLI + SQLite fixture (bukan MySQL)')
    fail = 0
    for id_, name, fn in tests:
        try:
            ok, detail = fn()
        except Exception as e:
            ok, detail = False, repr(e)
        fail += not ok
        print(f"{id_} {'PASS' if ok else 'FAIL'} | {name} | {detail}")
    print(f'TOTAL {len(tests)} | PASS {len(tests)-fail} | FAIL {fail}')
    return int(fail > 0)


if __name__ == '__main__':
    if sys.argv[1:] == ['--query']:
        query()
    else:
        sys.exit(main())
