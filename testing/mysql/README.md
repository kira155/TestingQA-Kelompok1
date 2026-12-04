# Uji database asli (belum dijalankan pada 4 Desember)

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

Gunakan user/password database uji sendiri. Runner menolak DB selain `cleaning_qa_test` atau tabel yang tidak kosong, menggunakan transaksi dan rollback; nomor auto-increment mungkin bertambah. 12 assertion: insert/update/delete trigger, perubahan jenis/item, foreign key, REQ-1 vs REQ-12, saldo, savepoint, dan rollback. Hasil console harus disimpan. Ini belum menguji konkurensi dua sesi HTTP atau E2E aplikasi. GitHub Actions `qa-runtime.yml` disiapkan agar pengujian database juga dapat berjalan pada layanan MariaDB terisolasi. Workflow belum pernah dijalankan di GitHub; status harus dicek setelah upload.

Untuk manual E2E, buat database uji kedua (bukan database runner), import schema dan demo_data, buat akun dengan `cleaning/scripts/create_admin.php` dan registrasi staff, jalankan aplikasi via XAMPP. Uji permintaan 5 unit, terima 3 lalu 2, tolak penerimaan lebih; barang keluar 3 dari stok 10; cek laporan dan file ekspor; uji dua sesi yang meminta stok yang sama. Lakukan 56 KDT menurut `docs/test-procedures.md` dan simpan bukti. Jangan deploy folder pengujian atau fixture ke hosting.
