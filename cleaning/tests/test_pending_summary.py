"""Run exact page SQL using SQLite fixture (not MariaDB or HTTP)."""
import re, sqlite3, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def query(page,var):
    text=(ROOT/'pages'/page).read_text()
    return re.search(r'\$'+var+r' = \$conn->query\("(.*?)"\)',text,re.S)[1]
class Pending(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(':memory:'); self.db.row_factory=sqlite3.Row
        self.db.create_function('CONCAT',-1,lambda *a: ''.join(map(str,a)))
        self.db.executescript('''CREATE TABLE barang(id_barang, nama_barang, satuan, harga_barang, stok_sekarang, kategori, gambar); CREATE TABLE users(id_user,username); CREATE TABLE permintaan(id_permintaan INTEGER PRIMARY KEY,id_barang,id_user,qty,estimasi_harga,estimasi_total,tanggal,keterangan); CREATE TABLE transaksi(id_barang,jenis,qty,total_harga,notes); INSERT INTO barang VALUES(1,'A','pcs',100,10,'chemical',NULL),(2,'B','pcs',100,10,'chemical',NULL); INSERT INTO users VALUES(1,'qa');''')
    def tearDown(self): self.db.close()
    def req(self,id,qty): self.db.execute("INSERT INTO permintaan VALUES(?,1,1,?,100,100,'2026-12-04','')",(id,qty))
    def receipt(self,id,qty,item=1,kind='masuk'): self.db.execute('INSERT INTO transaksi VALUES(?,?,?,0,?)',(item,kind,qty,'REQ-'+str(id)+' | QA'))
    def totals(self):
        a=dict(self.db.execute(query('permintaan.php','summary')).fetchone()); b=list(self.db.execute(query('transaksi_masuk.php','permintaanBelumTerpenuhi')))
        self.assertEqual((a['total_pending'],a['total_sisa']),(len(b),sum(x['diminta']-x['sudah_masuk'] for x in b)))
        return a
    def test_empty(self): self.assertEqual(self.totals(),dict(total_request=0,total_qty=0,total_sisa=0,total_pending=0))
    def test_over_60(self):
        for i in range(1,66): self.req(i,2 if i!=1 else 5)
        self.receipt(1,2); self.receipt(65,2)
        self.assertEqual(len(list(self.db.execute(query('permintaan.php','riwayat')))),60)
        self.assertEqual(self.totals(),dict(total_request=65,total_qty=133,total_sisa=129,total_pending=64))
    def test_exact_match_and_over_received(self):
        self.req(1,5); self.req(12,3); self.receipt(12,5); self.receipt(1,1); self.receipt(1,20,2); self.receipt(1,10,kind='keluar')
        self.assertEqual(self.totals(),dict(total_request=2,total_qty=8,total_sisa=4,total_pending=1))
if __name__=='__main__': unittest.main(verbosity=2)
