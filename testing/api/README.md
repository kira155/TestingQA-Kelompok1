# API / HTTP contract testing

Untuk hasil versi terbaru, lihat [verifikasi lokal](../../results/2026-12-05-verifikasi/report.md).
Aplikasi memakai endpoint PHP form-urlencoded, HTML, redirect dan session cookie, bukan REST JSON. Uji kontrak berdasarkan perilaku aktual. Runner mengikat server hanya ke 127.0.0.1 dan memakai fixture dummy (tanpa persistensi database). Tidak menargetkan hosting. Jalankan dari root:

```bash
python -m pip install requests
python testing/api/test_http_contract.py results/api-run
```

| Endpoint | Method | Akses / hasil yang diharapkan |
|---|---|---|
| auth/login.php | POST | Login sah → 302 dashboard; input salah → 200 pesan |
| auth/register.php | POST | CSRF; role selalu staff |
| auth/logout.php | GET | Sesi berakhir, redirect login |
| pages/dashboard.php | GET | Sesi sah; guest → 302 login |
| pages/stok.php | GET | Filter nama, kategori, status; output HTML |
| pages/users.php | GET | Admin; staff → 403 |
| pages/export_laporan.php | GET | Sesi sah; attachment laporan |
| pages/laporan_bulanan.php | GET | Sesi sah; parameter bulan/tahun, export=excel |
| actions/permintaan_action.php | POST | Sesi + CSRF; buat/catat masuk/hapus permintaan |
| actions/transaksi_action.php | POST | Sesi + CSRF; input transaksi; hapus admin |
| actions/barang_action.php | POST | Admin + CSRF; mutasi barang |
| actions/user_action.php | POST | Admin + CSRF; pengelolaan pengguna |
| actions/admin_action.php | POST | Admin + CSRF; pembersihan massal dinonaktifkan |

Bukti aktual: [API dan Security](../../results/2026-12-05-nonperformance/api/results.csv). Postman collection hanya contoh kontrak GET aman; set base_url pada server uji lokal sendiri. Untuk verifikasi SQL engine asli gunakan suite MariaDB terpisah.
