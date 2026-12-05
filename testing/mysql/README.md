# Uji database asli (CI lulus 4 Desember 2026)

Untuk hasil versi terbaru, lihat [verifikasi lokal](../../results/2026-12-05-verifikasi/report.md).

1. Buat database kosong bernama `cleaning_qa_test` di XAMPP/phpMyAdmin; **jangan menggunakan database produksi**.
2. Import `cleaning/database/schema.sql` ke database tersebut. Jangan import demo_data.sql untuk runner ini.
3. Di CMD pada root repository:

```bat
set CLEANING_DB_HOST=127.0.0.1
set CLEANING_DB_NAME=cleaning_qa_test
set CLEANING_DB_USER=root
set CLEANING_DB_PASS=
C:\xampp\php\php.exe testing\mysql\test_database.php
```

Gunakan user/password database uji sendiri. Runner menolak DB selain `cleaning_qa_test` atau tabel yang tidak kosong, menggunakan transaksi dan rollback; nomor auto-increment mungkin bertambah. 12 assertion: insert/update/delete trigger, perubahan jenis/item, foreign key, REQ-1 vs REQ-12, saldo, savepoint, dan rollback. Hasil console harus disimpan. Suite DB ini tidak menguji konkurensi HTTP; suite integrasi di bawah menguji skenario tersebut secara terpisah. GitHub Actions `qa-runtime.yml` disiapkan agar pengujian database juga dapat berjalan pada layanan MariaDB terisolasi. Workflow #6 sukses dengan 12 DB assertion dan 11 integrasi PASS; lihat [bukti](../../results/2026-12-04-ci/report.md).

Untuk manual E2E, buat database uji kedua (bukan database runner), import schema dan demo_data, buat akun dengan `cleaning/scripts/create_admin.php` dan registrasi staff, jalankan aplikasi via XAMPP. Uji permintaan 5 unit, terima 3 lalu 2, tolak penerimaan lebih; barang keluar 3 dari stok 10; cek laporan dan file ekspor; uji dua sesi yang meminta stok yang sama. Lakukan 56 KDT menurut `docs/test-procedures.md` dan simpan bukti. Jangan deploy folder pengujian atau fixture ke hosting.

## Runner integrasi HTTP (tambahan 4 Desember)

Setelah `test_database.php` lulus dan tabel tetap kosong, jalankan dari root repository:

```cmd
set CLEANING_DB_HOST=127.0.0.1
set CLEANING_DB_NAME=cleaning_qa_test
set CLEANING_DB_USER=root
set CLEANING_DB_PASS=
python -m pip install requests beautifulsoup4
python testing\mysql\test_integration.py --php C:\xampp\php\php.exe --out results\integration-run
```

Runner menolak DB yang tidak kosong, host non-loopback atau nama selain `cleaning_qa_test`. Pastikan schema telah diimpor tanpa demo data. Runner membuat akun dummy dengan password acak, dua server HTTP loopback, dan tiga barang; fixture tertinggal untuk audit, sehingga **buat ulang DB uji** sebelum rerun. Jangan gunakan DB produksi. Hasil berupa CSV, summary JSON, snapshot dummy dan HTML laporan (token CSRF field disamarkan). Jangan unggah data yang tidak diizinkan. Tes 11 skenario tersebut lulus melalui MariaDB GitHub Actions #6; workflow GitHub Actions menjalankan 12 DB assertion, kemudian runner integrasi, lalu menyimpan artifact `qa-database-integration-evidence` meskipun gagal. Periksa job `database` dan unduh artifact sebelum menyatakan hasil PASS.

## Retest patch 4 Desember
Runner kini memiliki 14 assertion HTTP/CLI (11 sebelumnya + SRC-015, REG-008, FU-009). CI #6 sebelumnya 11 PASS; tiga skenario tambahan belum dijalankan pada MariaDB. Opsi Xdebug lihat [coverage](../coverage/README.md).
