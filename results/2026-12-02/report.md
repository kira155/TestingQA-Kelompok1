# Retest Stok Barang dan Filter – 2 Desember 2026

Jadwal commit: 2 Desember 2026. Pengujian disiapkan dan dijalankan pada 1 Desember 2026 malam WIB, sebelum tanggal commit. Acuan dokumentasi: ISO/IEC/IEEE 29119-5:2024 sebagaimana dipakai di repository. Ini pengujian komponen tambahan, bukan klaim eksekusi KDT manual lengkap.

## Lingkungan

- Source: `TestingQA-Kelompok1-main (5).zip`, halaman `cleaning/pages/stok.php` tanpa perubahan.
- PHP CLI 8.4.24, Python 3 dan SQLite in-memory melalui adapter mysqli khusus tes.
- Session Staff dummy; 6 master barang dan 5 transaksi dummy. Tidak memakai data produksi.
- Query SELECT asli dari PHP dijalankan melalui SQLite; hasilnya dirender oleh halaman PHP asli. MySQL, browser, CSS dan JavaScript tidak dieksekusi.

## Hasil

| ID | Skenario | Expected / actual ringkas | Status |
|---|---|---|---|
| ST-R01 | Semua barang | 6 barang / 6 | PASS |
| ST-R02 | Chemical | 3 chemical / 3 | PASS |
| ST-R03 | Peralatan | 3 peralatan / 3 | PASS |
| ST-R04 | Cari Sabun | Sabun Tangan dan Sabun Lantai / sesuai | PASS |
| ST-R05 | Nama tidak ditemukan | 0 baris dan pesan kosong desktop & mobile / sesuai | PASS |
| ST-R06 | Spasi pencarian | 2 hasil / 2 | PASS |
| ST-R07 | Habis | 2 barang stok 0 / 2 | PASS |
| ST-R08 | Menipis | 3 barang stok 1–4 / 3 | PASS |
| ST-R09 | Cukup | 1 barang stok 5 / 1 | PASS |
| ST-R10 | Filter gabungan | 2 barang / 2 | PASS |
| ST-R11 | Hitung stok | 5 + (3+2) - 6 = 4 / 4, meski cache dummy 99 | PASS |
| ST-R12 | Batas status | 0 Habis, 1 dan 4 Menipis, 5 Cukup / sesuai | PASS |
| ST-R13 | Reset URL | Tautan reset tersedia dan URL tanpa filter kembali 6 barang / sesuai | PASS |
| ST-R14 | Data kartu mobile | Nama barang sesuai tabel / sesuai | PASS |
| ST-R15 | Karakter & | Pembersih & Kaca ditemukan dan di-escape pada HTML / sesuai | PASS |
| ST-R16 | Parameter nama array | Tidak fatal error / TypeError, exit 255 | FAIL |

Total: 16; PASS 15; FAIL 1. Bug baru: [SRC-011](../../bug-reports/SRC-011.md).

## Hubungan dengan test case sebelumnya

TC-009: ST-R01, ST-R11, ST-R14; TC-010: ST-R02–03; TC-011: ST-R04–06, ST-R15–16; TC-012: ST-R13; ST-001: ST-R08; ST-002: ST-R09; ST-003: ST-R07. ST-R10 dan ST-R12 menambah cakupan gabungan dan batas. Status KDT manual sebelumnya tetap (7 PARTIAL, 49 NOT RUN); bukti komponen ini tidak menggantikan tes browser/MySQL. FU-006/FU-007 belum ditutup karena perlu data dan pembandingan antarhalaman nyata.

Catatan dari review 28 November: angka tab status mengikuti hasil filter aktif; belum dianggap bug karena kebutuhan angka global belum dikonfirmasi. Form nama/kategori tidak menyimpan hidden status; perilaku UI ketika berganti filter perlu dicek di browser.

## Menjalankan ulang

Dari root repository: `python cleaning/tests/test_stock_filter.py` (PHP CLI dengan opsi `-n`, session dan proc_open tersedia; Python 3 dengan sqlite3). Script mengembalikan exit 1 selama ST-R16 gagal. Driver hanya untuk CLI; jangan dipasang di webroot produksi.

Bukti: [console.txt](console.txt). Tidak ada perubahan source aplikasi atau database produksi. Penguji anggota kelompok belum dikonfirmasi. Hasil ini perlu direview anggota sebelum commit.

Rencana berikutnya: pengujian permintaan barang.
