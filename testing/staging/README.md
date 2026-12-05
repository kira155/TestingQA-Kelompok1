# Mengulang praktikum

Pakai salinan lokal dari folder proyek dan MariaDB uji. Dari akar proyek, impor `cleaning/database/schema.sql` ke database kosong bernama `cleaning_qa_ui`. Untuk menjalankan beberapa mesin browser bersamaan, gunakan database `cleaning_qa_firefox` dan `cleaning_qa_webkit` pada proses masing-masing. Runner mengisi empat tabel kosong dengan data contoh. Setiap putaran membutuhkan database uji baru.

Siapkan PHP CLI dengan mysqli, Python 3.12 dan akun MariaDB yang memiliki hak pada tabel praktikum. Atur `CLEANING_DB_HOST=127.0.0.1`, `CLEANING_DB_NAME`, `CLEANING_DB_USER`, dan `CLEANING_DB_PASS`. Port bawaan 3306 dapat diganti melalui `CLEANING_DB_PORT`. Jalankan perintah berikut dari akar proyek.

```
python -m pip install playwright pymysql requests beautifulsoup4
python -m playwright install chromium firefox webkit
python testing/staging/run.py --engine chromium --images --cache qa-assets --out qa-hasil/chromium
```

Dua server PHP lokal menangani uji dua transaksi yang dikirim bersamaan. Langkah uji mengikuti `test-cases/keyword-steps.csv`. Pengunduhan pertama menyimpan aset Bootstrap dan ikon dari versi yang digunakan aplikasi ke folder cache. `QA_CHROMIUM` dapat menunjuk ke Chromium yang sudah terpasang.

Setiap putaran menghasilkan `kasus.csv`, `langkah.csv`, `hasil.json` dan bukti per ID. Folder `ulang-tc/` berisi pengulangan TC-001–030 untuk REG-010. Jumlah 56 sudah mencakup REG-010. Bukti Chromium juga mencakup tangkapan layar halaman. Kasus database dan CLI menyimpan pengamatan dalam JSON.

Pemeriksaan tambahan tersedia di `check_review.py`. Gunakan database kosong `cleaning_qa_extra` dengan skema yang sama. Untuk uji pemulihan, jalankan paket integrasi di `testing/mysql/` lebih dulu. Perintah `python testing/staging/check_recovery.py simpan --dump backup-uji.sql --out qa-pemulihan` menyimpan data uji. Setelah MariaDB uji dimatikan secara normal lalu dijalankan kembali, jalankan perintah yang sama dengan mode `pulihkan` dan database target kosong `cleaning_qa_restore`.
