"""Pemeriksaan statis perbaikan defect D-01 sampai D-05 (FU-001 sampai FU-005).

Hanya membaca source PHP. Tidak menjalankan PHP, database, atau browser, jadi
lulusnya tes ini BUKAN bukti bahwa defect sudah CLOSED. Retest runtime di
lingkungan dengan MySQL tetap diperlukan.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def src(path):
    return (ROOT / path).read_text(encoding='utf-8')


def like_match(pattern, text):
    """Meniru LIKE MySQL untuk pola yang hanya memakai % sebagai wildcard."""
    regex = '^' + '.*'.join(re.escape(p) for p in pattern.split('%')) + '$'
    return re.match(regex, text, re.S) is not None


class DefectPatchChecks(unittest.TestCase):
    def test_d01_transaksi_wajib_login_sebelum_insert(self):
        code = src('actions/transaksi_action.php')
        self.assertIn('requireLogin();', code)
        self.assertLess(code.index('requireLogin();'), code.index('INSERT INTO transaksi'))
        self.assertLess(code.index('requireLogin();'), code.index("$_POST['action']"))

    def test_d02_staff_ditolak_403_sebelum_output_html(self):
        mw = src('middleware/auth.php')
        body = mw[mw.index('function requireAdmin'):]
        self.assertIn('http_response_code(403)', body)
        page = src('pages/users.php')
        self.assertLess(page.index('requireAdmin();'), page.index('includes/header.php'))

    def test_d03_binding_dan_validasi_tambah_barang(self):
        code = src('actions/barang_action.php')
        block = code[code.index("if ($action === 'tambah_barang')"):]
        self.assertIn('$stok_awal < 0', block)
        self.assertIn('$harga < 0', block)
        insert = re.search(r'INSERT INTO barang \(([^)]*)\) VALUES \(([^)]*)\)', block)
        kolom = [c.strip() for c in insert.group(1).split(',')]
        self.assertEqual(len(kolom), insert.group(2).count('?'))
        tipe = re.search(r'bind_param\("(\w+)"', block).group(1)
        # nama s, kategori s, harga i, satuan s, stok_awal i, stok_sekarang i, gambar s
        self.assertEqual(tipe, 'ssisiis')
        self.assertEqual(len(tipe), len(kolom))

    def test_d04_transaksi_atomik_dengan_lock(self):
        code = src('actions/transaksi_action.php')
        self.assertIn('begin_transaction()', code)
        self.assertLess(code.index('FOR UPDATE'), code.index('Stok tidak mencukupi'))
        self.assertLess(code.index('Stok tidak mencukupi'), code.index('INSERT INTO transaksi'))
        self.assertIn('commit()', code)
        self.assertIn('rollback()', code)

    def test_d05_pencocokan_permintaan_tidak_substring(self):
        code = src('actions/permintaan_action.php')
        self.assertIn("$reqPattern = $reqRef . ' | %';", code)
        self.assertIn('(notes=? OR notes LIKE ?)', code)
        self.assertNotIn("LIKE '%", code)
        # Simulasi: REQ-1 tidak boleh mengenai REQ-12 atau REQ-100.
        ref, pola = 'REQ-1', 'REQ-1 | %'
        cocok = lambda n: n == ref or like_match(pola, n)
        self.assertTrue(cocok('REQ-1'))
        self.assertTrue(cocok('REQ-1 | diterima gudang'))
        self.assertFalse(cocok('REQ-12'))
        self.assertFalse(cocok('REQ-100 | catatan'))
        self.assertFalse(cocok('XREQ-1'))


if __name__ == '__main__':
    unittest.main(verbosity=2)
