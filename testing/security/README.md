# Security testing

Untuk hasil versi terbaru, lihat [verifikasi lokal](../../results/2026-12-05-verifikasi/report.md).
Pengujian terbatas aplikasi sendiri pada fixture localhost, bukan pentest hosting. Mencakup authorization, CSRF, parameter SQL sebagai bound value, escaping HTML, validasi tipe parameter, penolakan upload ekstensi/isi salah, logout dan DOM text sink. Hasil: 17 pemeriksaan SEC dari suite HTTP + 1 SEC-DOM-01 pada suite KDT. Tidak menyatakan SQL injection menyeluruh bebas risiko; engine SQL asli belum diuji untuk marker tersebut. Tidak ada pemindaian OWASP ZAP, uji brute force, review TLS/cookie deployment, validasi file gambar valid/ukuran penuh atau audit dependency menyeluruh. Uji tersebut memerlukan staging berizin, bukan server publik.

- [Hasil HTTP](../../results/2026-12-05-nonperformance/api/results.csv)
- [Bukti DOM](../../results/2026-12-05-nonperformance/kdt/evidence/SEC-DOM-01.png)
- [Temuan SRC-016](../../bug-reports/SRC-016.md) dan [SRC-017](../../bug-reports/SRC-017.md)
