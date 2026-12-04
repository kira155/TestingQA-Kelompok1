"""Uji action PHP lokal dengan mock mysqli; bukan uji MySQL/hosting.
python cleaning/tests/test_action_flows.py 3   # permintaan
python cleaning/tests/test_action_flows.py 4   # barang masuk
python cleaning/tests/test_action_flows.py 5   # barang keluar
"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(target, post, role='staff', method='POST', received=0, fail=False, token=True):
    tx = {'id_barang': 1, 'jenis': 'masuk', 'qty': received, 'notes': 'REQ-1 | awal'}
    state = {'barang': {'1': {'harga_barang': 2500, 'stok_sekarang': 10}},
             'permintaan': {'1': {'id_barang': 1, 'qty': 5}},
             'transaksi': {'1': tx} if received else {}, 'fail_insert': fail}
    data = dict(target=target, post=dict(post, csrf_token='qa-token' if token else 'bad'),
                role=role, method=method, state=state)
    # PHP json_decode mengubah key numerik menjadi integer; JSON hasil bisa array atau object.
    with tempfile.TemporaryDirectory() as tmp:
        p = subprocess.run(['php', '-n', '-d', 'display_errors=stderr', '-d', f'session.save_path={tmp}',
                            str(HERE/'action_test_driver.php')], input=json.dumps(data),
                           text=True, capture_output=True, timeout=10)
    if p.returncode or 'QA_RESULT=' not in p.stdout:
        raise AssertionError(f'PHP exit {p.returncode}: {p.stderr}')
    result = json.loads(p.stdout.split('QA_RESULT=')[-1]); result['stderr'] = p.stderr
    return result


def records(obj):
    return list(obj.values()) if isinstance(obj, dict) else obj


class Flows(unittest.TestCase):
    def check(self, r, flash, stock=10, n=0):
        self.assertEqual(r['flash']['type'], flash)
        self.assertEqual(r['state']['barang']['1']['stok_sekarang'], stock)
        self.assertEqual(len(records(r['state']['transaksi'])), n)

    def request(self, action='buat_permintaan', **kw):
        return run('permintaan', dict(action=action, id_barang=1, qty=3, **kw))

    def receive(self, qty, **kw):
        return run('permintaan', dict(action='catat_masuk', id_permintaan=1, qty_masuk=qty), **kw)

    def move(self, jenis, qty, item=1, **kw):
        return run('transaksi', dict(action='input_transaksi', jenis=jenis, id_barang=item, qty=qty), **kw)

    def test_3_01_create(self):
        r=self.request(); self.check(r,'success'); row=records(r['state']['permintaan'])[-1]
        self.assertEqual((row['qty'],row['estimasi_total']),(3,7500))
    def test_3_02_zero_qty(self):
        r=run('permintaan',dict(action='buat_permintaan',id_barang=1,qty=0)); self.check(r,'danger'); self.assertEqual(len(records(r['state']['permintaan'])),1)
    def test_3_03_missing_item(self):
        r=run('permintaan',dict(action='buat_permintaan',qty=3)); self.check(r,'danger')
    def test_3_04_delete_unused(self):
        r=self.request('hapus_permintaan',id_permintaan=1); self.check(r,'success'); self.assertEqual(len(records(r['state']['permintaan'])),0)
    def test_3_05_delete_received(self):
        r=run('permintaan',dict(action='hapus_permintaan',id_permintaan=1),received=2); self.check(r,'warning',n=1); self.assertEqual(len(records(r['state']['permintaan'])),1)
    def test_3_06_invalid_csrf(self):
        r=run('permintaan',dict(action='buat_permintaan',id_barang=1,qty=3),token=False); self.assertEqual(r['http'],403); self.assertEqual(r['events'],[])
    def test_3_07_unknown_action(self):
        r=self.request('unknown'); self.check(r,'danger'); self.assertEqual(r['events'],[])
    def test_3_08_get_denied(self):
        r=run('permintaan',dict(action='buat_permintaan'),method='GET'); self.assertEqual(r['http'],405); self.assertEqual(r['events'],[])
    def test_3_09_unknown_item(self):
        r=run('permintaan',dict(action='buat_permintaan',id_barang=99,qty=3)); self.check(r,'danger')
        self.assertEqual(r['flash']['msg'],'Barang tidak ditemukan.')
        self.assertEqual(len(records(r['state']['permintaan'])),1)
        self.assertFalse(any(x.startswith('INSERT INTO permintaan') for x in r['events']))
    def test_3_10_invalid_item_shape(self):
        for invalid in (-1, '1abc', [1], '1.5'):
            with self.subTest(invalid=invalid):
                r=run('permintaan',dict(action='buat_permintaan',id_barang=invalid,qty=3)); self.check(r,'danger')
                self.assertEqual(r['events'],[])
                self.assertEqual(len(records(r['state']['permintaan'])),1)
    def test_3_11_invalid_qty_shape(self):
        for invalid in ([3], '3abc', '1.5', -1):
            with self.subTest(invalid=invalid):
                r=run('permintaan',dict(action='buat_permintaan',id_barang=1,qty=invalid)); self.check(r,'danger')
                self.assertEqual(r['events'],[])
                self.assertEqual(len(records(r['state']['permintaan'])),1)
    def test_4_01_incoming(self):
        r=self.move('masuk',3); self.check(r,'success',13,1); self.assertEqual(records(r['state']['transaksi'])[0]['total_harga'],7500); self.assertIn('commit',r['events'])
    def test_4_02_zero(self):
        self.check(self.move('masuk',0),'danger')
    def test_4_03_missing_item(self):
        r=self.move('masuk',2,item=99); self.check(r,'danger'); self.assertIn('rollback',r['events'])
    def test_4_04_partial_receipt(self):
        r=self.receive(2); self.check(r,'success',12,1); self.assertEqual(records(r['state']['transaksi'])[0]['notes'],'REQ-1')
    def test_4_05_over_receipt(self):
        r=self.receive(4,received=2); self.check(r,'danger',10,1); self.assertIn('rollback',r['events'])
    def test_4_06_exact_remainder(self):
        self.check(self.receive(3,received=2),'success',13,2)
    def test_4_07_failed_insert(self):
        r=self.move('masuk',2,fail=True); self.check(r,'danger'); self.assertIn('rollback',r['events'])
    def test_5_01_outgoing(self):
        r=self.move('keluar',3); self.check(r,'success',7,1); self.assertEqual(records(r['state']['transaksi'])[0]['total_harga'],7500)
    def test_5_02_exact_stock(self):
        self.check(self.move('keluar',10),'success',0,1)
    def test_5_03_over_stock(self):
        r=self.move('keluar',11); self.check(r,'danger'); self.assertIn('rollback',r['events'])
    def test_5_04_negative(self):
        self.check(self.move('keluar',-1),'danger')
    def test_5_05_invalid_type(self):
        r=self.move('other',1); self.check(r,'danger'); self.assertEqual(r['events'],[])
    def test_5_06_staff_delete(self):
        r=run('transaksi',dict(action='hapus_transaksi',id_transaksi=1),received=2); self.check(r,'danger',10,1); self.assertEqual(r['events'],[])
    def test_5_07_failed_insert(self):
        r=self.move('keluar',2,fail=True); self.check(r,'danger'); self.assertIn('rollback',r['events'])


if __name__=='__main__':
    day=sys.argv[1] if len(sys.argv)>1 else ''
    names=unittest.defaultTestLoader.getTestCaseNames(Flows)
    suite=unittest.TestSuite(Flows(n) for n in names if not day or n.startswith('test_'+day+'_'))
    if not suite.countTestCases(): sys.exit('Pilih 3, 4, atau 5')
    sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
