"""HTTP lokal tanpa MySQL: endpoint privat harus menolak akses sebelum query."""
import unittest
from test_auth_session import AuthSessionTests, LOGIN

class PrivateRoutes(AuthSessionTests):
    def test_13_export_without_login(self):
        for path in ('/cleaning/pages/export_laporan.php','/cleaning/pages/laporan_bulanan.php?export=excel'):
            with self.subTest(path=path): self.check_response(path,None,302,LOGIN)
    def test_14_export_expired(self):
        for path in ('/cleaning/pages/export_laporan.php','/cleaning/pages/laporan_bulanan.php?export=excel'):
            with self.subTest(path=path): self.check_response(path,self.seed(age=32400),302,LOGIN+'?timeout=1')
    def test_15_request_expired(self):
        self.check_response('/cleaning/actions/permintaan_action.php',self.seed(age=32400),302,LOGIN+'?timeout=1')
    def test_16_admin_action_expired(self):
        self.check_response('/cleaning/actions/admin_action.php',self.seed(age=32400,role='admin'),302,LOGIN+'?timeout=1')

if __name__=='__main__':
    suite=unittest.TestSuite(PrivateRoutes(n) for n in unittest.defaultTestLoader.getTestCaseNames(PrivateRoutes) if n.startswith(('test_13','test_14','test_15','test_16')))
    raise SystemExit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
