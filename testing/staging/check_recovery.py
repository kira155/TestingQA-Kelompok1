"""Snapshot, pemeriksaan pascarestart, dan pemulihan dump ke schema uji kosong."""
import argparse
from datetime import date
from decimal import Decimal
import hashlib
import json
import os
from pathlib import Path
import subprocess

import pymysql

TABLES={'barang':'id_barang','permintaan':'id_permintaan','transaksi':'id_transaksi','users':'id_user'}

def connect(name):
    return pymysql.connect(host='127.0.0.1',port=int(os.getenv('CLEANING_DB_PORT','3306')),
            user=os.environ['CLEANING_DB_USER'],password=os.environ['CLEANING_DB_PASS'],database=name)

def digest(db):
    result={}
    with db.cursor() as cur:
        for table,pk in TABLES.items():
            cur.execute(f'SELECT * FROM {table} ORDER BY {pk}')
            rows=cur.fetchall()
            payload=json.dumps(rows,default=str,ensure_ascii=False,separators=(',',':')).encode()
            result[table]={'baris':len(rows),'sha256':hashlib.sha256(payload).hexdigest()}
        cur.execute('SHOW TRIGGERS')
        result['trigger']=sorted(row[0] for row in cur.fetchall())
    return result

def main(args):
    src='cleaning_qa_test'
    dst='cleaning_qa_restore'
    if os.environ.get('CLEANING_DB_NAME')!=src or os.environ.get('CLEANING_DB_HOST')!='127.0.0.1':
        raise ValueError('Gunakan cleaning_qa_test lokal yang berisi data hasil uji integrasi.')
    options=['--no-defaults','--skip-ssl','--protocol=tcp','-h127.0.0.1','-P'+os.getenv('CLEANING_DB_PORT','3306'),
             '-u'+os.environ['CLEANING_DB_USER']]
    env={**os.environ,'MYSQL_PWD':os.environ['CLEANING_DB_PASS']}
    args.out.mkdir(exist_ok=True,parents=True)
    snap=args.out/'sebelum.json'
    with connect(src) as db:
        original=digest(db)
        if not original['transaksi']['baris']:raise ValueError('Siapkan transaksi dummy terlebih dahulu.')
        if args.mode=='simpan':
            with args.dump.open('xb') as file:
                subprocess.run(['mariadb-dump',*options,'--single-transaction','--skip-lock-tables','--triggers',src],env=env,stdout=file,check=True)
            args.dump.chmod(0o600)
            snap.write_text(json.dumps(original,indent=2)+'\n')
            return
    before=json.loads(snap.read_text())
    with connect(dst) as restore:
        with restore.cursor() as cur:
            cur.execute('SHOW TABLES')
            if cur.fetchall(): raise ValueError('Target cleaning_qa_restore harus kosong.')
    with args.dump.open('rb') as file:
        subprocess.run(['mariadb',*options,dst],env=env,stdin=file,check=True)
    with connect(dst) as db:
        restored=digest(db)
        with db.cursor() as cur:
            cur.execute("SELECT id_barang,stok_sekarang FROM barang WHERE nama_barang='QA Out'")
            item,base=cur.fetchone()
            cur.execute("INSERT INTO transaksi(id_barang,jenis,qty,tanggal) VALUES (%s,'masuk',1,CURDATE())",(item,))
            cur.execute('SELECT stok_sekarang FROM barang WHERE id_barang=%s',(item,))
            updated=cur.fetchone()[0]
            db.rollback()
            cur.execute('SELECT stok_sekarang FROM barang WHERE id_barang=%s',(item,))
            final=cur.fetchone()[0]
    rows=[
      {'ID':'REC-01','Uji':'Isi empat tabel dan nama trigger setelah restart MariaDB','Status':'PASS' if original==before else 'FAIL'},
      {'ID':'REC-02','Uji':'Isi empat tabel dan nama trigger setelah restore','Status':'PASS' if restored==before else 'FAIL'},
      {'ID':'REC-03','Uji':'Trigger stok dan rollback setelah restore','Aktual':[base,updated,final],'Status':'PASS' if [updated,final]==[base+1,base] else 'FAIL'}]
    (args.out/'hasil.json').write_text(json.dumps({'pengujian':rows,'setelah_restart':original,'setelah_restore':restored},indent=2)+'\n')
    print([(x['ID'],x['Status']) for x in rows])
    return int(any(x['Status']!='PASS' for x in rows))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=['simpan','pulihkan'])
    p.add_argument('--dump',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path)
    raise SystemExit(main(p.parse_args()))
