# Coverage Xdebug (CI integrasi)

Untuk hasil versi terbaru, lihat [verifikasi lokal](../../results/2026-12-05-verifikasi/report.md).

Workflow `QA runtime checks` mempertahankan `mariadb --skip-ssl` untuk DB sementara di loopback. Xdebug aktif hanya pada job database; runner HTTP meminta capture per request via auto_prepend_file (juga CLI admin). `coverage-summary.json` tersedia dalam artifact CI jika eksekusi berhasil. `coverage-raw/` berisi output Xdebug tanpa nilai input/credential. Ringkasan melaporkan line, basic block Xdebug, dan outgoing control-flow edge hit/total pada file yang teramati; file yang tidak dimuat tidak masuk denominator. Ini bukan coverage semua file atau persentase semua keputusan bisnis. Jangan jalankan di produksi. Tidak ada target angka yang dibuat-buat. Jika capture gagal, log dan artifact tetap harus diperiksa.

Lokal, opsional jika MariaDB dan Xdebug tersedia: setelah menyiapkan DB uji kosong sesuai `../mysql/README.md`, jalankan `python testing/mysql/test_integration.py --out qa-ci-evidence/integration --coverage-dir qa-ci-evidence/coverage-raw`, lalu `python testing/coverage/summarize.py qa-ci-evidence/coverage-raw qa-ci-evidence/coverage-summary.json`.
