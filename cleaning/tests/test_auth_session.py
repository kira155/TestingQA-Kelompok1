"""Uji HTTP lokal untuk session guard; tidak memakai database atau akun asli.
Jalankan: python cleaning/tests/test_auth_session.py
"""
import shutil
import socket
import subprocess
import tempfile
import time
import unittest
import urllib.error
import urllib.request
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOGIN = '/cleaning/auth/login.php'
DASHBOARD = '/cleaning/pages/dashboard.php'


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class AuthSessionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not shutil.which('php'):
            raise unittest.SkipTest('PHP CLI belum tersedia')
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        base = Path(cls.tmp.name)
        cls.sessions = base / 'sessions'
        cls.sessions.mkdir()
        docroot = base / 'www'
        app = docroot / 'cleaning'
        shutil.copytree(ROOT, app, ignore=shutil.ignore_patterns('tests', 'uploads'))
        # Endpoint uji hanya dibuat di folder sementara, tidak masuk aplikasi.
        for name, code in {
            'login_guard': "require __DIR__.'/middleware/auth.php'; requireLogin(); echo 'OK';",
            'admin_guard': "require __DIR__.'/middleware/auth.php'; requireAdmin(); echo 'OK';",
            'alternate_guard': "require __DIR__.'/includes/auth.php'; echo 'OK';",
        }.items():
            (app / (name + '.php')).write_text('<?php ' + code, encoding='utf-8')
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 0))
            port = sock.getsockname()[1]
        cls.url = f'http://127.0.0.1:{port}'
        cls.php = ['php', '-d', f'session.save_path={cls.sessions}']
        cls.server = subprocess.Popen(cls.php + ['-S', f'127.0.0.1:{port}', '-t', str(docroot)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        cls.addClassCleanup(cls.stop_server)
        for _ in range(50):
            try:
                with socket.create_connection(('127.0.0.1', port), timeout=0.2):
                    break
            except OSError:
                time.sleep(0.1)
        else:
            raise RuntimeError('PHP server tidak siap')
        cls.opener = urllib.request.build_opener(NoRedirect())

    @classmethod
    def stop_server(cls):
        cls.server.terminate()
        cls.server.wait(timeout=5)

    def seed(self, role='staff', user_id=1, age=0):
        sid = uuid.uuid4().hex
        code = "session_id($argv[1]); session_start(); $_SESSION=['id_user'=>(int)$argv[2], 'role'=>$argv[3], 'username'=>'qa_dummy', 'login_time'=>time()-(int)$argv[4]]; session_write_close();"
        subprocess.run(self.php + ['-r', code, sid, str(user_id), role, str(age)], check=True, capture_output=True)
        return sid

    def get(self, path, sid=None):
        headers = {'Cookie': 'PHPSESSID=' + sid} if sid else {}
        req = urllib.request.Request(self.url + path, headers=headers)
        try:
            response = self.opener.open(req, timeout=5)
        except urllib.error.HTTPError as exc:
            response = exc
        with response:
            return response.code, response.headers.get('Location'), response.read().decode(errors='replace')

    def check_response(self, path, sid, status, location=None):
        actual, redirect, _ = self.get(path, sid)
        print(f'  HTTP {actual}; Location: {redirect or "-"}', flush=True)
        self.assertEqual((actual, redirect), (status, location))

    def test_01_guest_login_guard(self):
        self.check_response('/cleaning/login_guard.php', None, 302, LOGIN)

    def test_02_guest_admin_guard(self):
        self.check_response('/cleaning/admin_guard.php', None, 302, LOGIN)

    def test_03_staff_login_guard(self):
        self.check_response('/cleaning/login_guard.php', self.seed(), 200)

    def test_04_staff_admin_guard(self):
        self.check_response('/cleaning/admin_guard.php', self.seed(), 403)

    def test_05_admin_guard(self):
        self.check_response('/cleaning/admin_guard.php', self.seed('admin'), 200)

    def test_06_logged_in_login_redirect(self):
        self.check_response(LOGIN, self.seed(), 302, DASHBOARD)

    def test_07_logged_in_register_redirect(self):
        self.check_response('/cleaning/auth/register.php', self.seed(), 302, DASHBOARD)

    def test_08_logout_and_reuse_cookie(self):
        sid = self.seed()
        self.check_response('/cleaning/login_guard.php', sid, 200)
        self.check_response('/cleaning/auth/logout.php', sid, 302, LOGIN + '?logout=success')
        self.check_response('/cleaning/login_guard.php', sid, 302, LOGIN)

    def test_09_alternate_guard_expired(self):
        self.check_response('/cleaning/alternate_guard.php', self.seed(age=32400), 302, LOGIN + '?timeout=1')

    def test_10_main_guard_expired(self):
        # Kebijakan 8 jam berasal dari includes/auth.php; cek konsistensi middleware utama.
        self.check_response('/cleaning/login_guard.php', self.seed(age=32400), 302, LOGIN + '?timeout=1')

    def test_11_main_guard_zero_id(self):
        self.check_response('/cleaning/login_guard.php', self.seed(user_id=0), 302, LOGIN)

    def test_12_main_guard_negative_id(self):
        self.check_response('/cleaning/login_guard.php', self.seed(user_id=-1), 302, LOGIN)


if __name__ == '__main__':
    unittest.main(verbosity=2)
