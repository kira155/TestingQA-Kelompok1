"""Fasilitas uji pada server HTTP localhost dan basis data khusus praktikum."""
from contextlib import contextmanager, ExitStack
from pathlib import Path
from urllib.parse import urlparse, urljoin
import hashlib
import mimetypes
import os
import re
import secrets
import socket
import subprocess
import tempfile
import time
import urllib.request

import pymysql

ROOT = Path(__file__).resolve().parents[2]
STOCK = [('Baygon / HIT','chemical',35), ('Chinoff 50 EC','chemical',2),
         ('Detergen/rinso','chemical',10), ('Kamper bola','chemical',4),
         ('Kapur Ajaib','chemical',0), ('Kifa','peralatan',8),
         ('Sabun tangan','chemical',6), ('Sapu lantai','peralatan',2),
         ('Lap habis','peralatan',0), ('Terima Praktikum','chemical',10),
         ('Keluar Praktikum','peralatan',10), ('Bersama Praktikum','chemical',5)]
ASSETS = ['https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css',
          'https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js',
          'https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.0/font/bootstrap-icons.css',
          'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css',
          'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css']

def assets(cache):
    cache.mkdir(parents=True, exist_ok=True)
    files = {}
    def fetch(url):
        file = cache / hashlib.sha256(url.encode()).hexdigest()
        if not file.is_file():
            with urllib.request.urlopen(url, timeout=30) as r:
                blob = r.read()
            file.write_bytes(blob)
        files[url] = file
        return file
    for url in ASSETS:
        asset = fetch(url)
        if url.endswith('.css'):
            for ref in re.findall(r'''url\(["']?([^) "']+)''', asset.read_text()):
                if ref != '' and not ref.startswith('data:') and re.search(r'\.(?:woff2?|ttf)(?:\?|$)',ref):
                    fetch(urljoin(url,ref))
    return files

def restrict_route(route, files):
    url = route.request.url
    if urlparse(url).hostname == '127.0.0.1':
        return route.continue_()
    if url in files:
        mime = mimetypes.guess_type(urlparse(url).path)[0] or 'application/octet-stream'
        return route.fulfill(body=files[url].read_bytes(), content_type=mime,
                             headers={'Access-Control-Allow-Origin':'*'})
    return route.abort()

def open_db():
    name = os.environ['CLEANING_DB_NAME']
    if os.environ.get('CLEANING_DB_HOST') != '127.0.0.1' or name not in {
            'cleaning_qa_ui','cleaning_qa_firefox','cleaning_qa_webkit','cleaning_qa_extra'}:
        raise ValueError('Gunakan 127.0.0.1 dan salah satu basis data praktikum pada README.')
    return pymysql.connect(host='127.0.0.1',port=int(os.getenv('CLEANING_DB_PORT','3306')),
                           user=os.environ['CLEANING_DB_USER'],password=os.environ['CLEANING_DB_PASS'],
                           database=name,autocommit=True,charset='utf8mb4')

def seed(db, password):
    with db.cursor() as cur:
        for table in ('users','barang','permintaan','transaksi'):
            cur.execute('SELECT COUNT(*) FROM '+table)
            if cur.fetchone()[0]:
                raise ValueError('Data awal harus kosong. Pilih basis data uji baru.')
        hashed = subprocess.run(['php','-r','echo password_hash(trim(fgets(STDIN)), PASSWORD_DEFAULT);'],
                                input=password+'\n',text=True,capture_output=True,check=True).stdout
        cur.executemany('INSERT INTO users(username,password,role) VALUES (%s,%s,%s)',
                        [(u,hashed,role) for u,role in [('qa_staff','staff'),('qa_staff_b','staff'),('qa_admin','admin')]])
        cur.executemany('INSERT INTO barang(nama_barang,kategori,satuan,harga_barang,stok_awal,stok_sekarang) '
                        "VALUES (%s,%s,'pcs',1000,%s,%s)",[(n,k,v,v) for n,k,v in STOCK])
        cur.execute("SELECT id_barang FROM barang WHERE nama_barang='Detergen/rinso'")
        detergent=cur.fetchone()[0]
        cur.execute("INSERT INTO transaksi(id_barang,id_user,jenis,qty,harga_satuan,total_harga,tanggal,notes) "
                    "VALUES (%s,1,'keluar',2,1000,2000,CURDATE(),'Pemakaian contoh')",(detergent,))
        cur.execute("SELECT id_barang FROM barang WHERE nama_barang='Kifa'")
        item=cur.fetchone()[0]
        for ident in (1,10):
            cur.execute("INSERT INTO permintaan(id_permintaan,id_barang,id_user,qty,tanggal,keterangan) "
                        "VALUES (%s,%s,1,2,CURDATE(),'Latihan referensi')",(ident,item))
        # TC-019 menampilkan dua tabel ketika permintaan dan penerimaan sebelumnya tersedia.
        cur.execute("INSERT INTO transaksi(id_barang,id_user,jenis,qty,harga_satuan,total_harga,tanggal,notes) "
                    "VALUES (%s,1,'masuk',1,1000,1000,CURDATE(),'REQ-10 | contoh')",(item,))

@contextmanager
def servers():
    with tempfile.TemporaryDirectory() as tmp, ExitStack() as stack:
        addresses=[]
        for _ in range(2):
            with socket.socket() as sock:
                sock.bind(('127.0.0.1',0))
                port=sock.getsockname()[1]
            log=stack.enter_context(tempfile.TemporaryFile())
            args=['php','-d','mysqli.default_port='+os.getenv('CLEANING_DB_PORT','3306'),
                  '-d','session.save_path='+tmp,'-S',f'127.0.0.1:{port}','-t',str(ROOT)]
            proc=subprocess.Popen(args,stdout=log,stderr=log)
            def stop(p=proc):
                p.terminate()
                p.wait(timeout=8)
            stack.callback(stop)
            for _ in range(70):
                if proc.poll() is not None: raise RuntimeError('PHP server berhenti sebelum siap.')
                try:
                    with socket.create_connection(('127.0.0.1',port),.2): break
                except OSError: time.sleep(.05)
            else: raise RuntimeError('PHP server belum siap.')
            addresses.append(f'http://127.0.0.1:{port}/cleaning/')
        yield addresses
