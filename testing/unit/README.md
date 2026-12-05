# Unit testing

Untuk hasil versi terbaru, lihat [verifikasi lokal](../../results/2026-12-05-verifikasi/report.md).
Jalankan `php testing/unit/test_stock_status.php` dari root. Kode aplikasi `statusStok()` dipindahkan ke helper murni tanpa perubahan aturan. 6 boundary/representative cases dan 3 CSRF token checks. Action-flow tests adalah component tests karena melibatkan session, action dan mock DB, bukan unit murni. Lihat [console](../../results/2026-12-05-nonperformance/unit-console.txt).
