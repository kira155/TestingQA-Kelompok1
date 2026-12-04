# Testing QA – Cleaning Service System

Tugas kelompok 1 mata kuliah Testing & Quality Assurance, Teknik Informatika, Universitas Pamulang.

## Anggota kelompok

| No. | Nama | NIM |
|---|---|---|
| 1 | Abdul Kholik | 231011400097 |
| 2 | Ahmad Reza | 231011403385 |
| 3 | Akbar Rusmanto | 231011401424 |
| 4 | Adjie Febrianto | 231011400092 |

## Tentang aplikasi

Cleaning Service System digunakan untuk mengelola stok, permintaan barang, barang masuk dan barang keluar. Tujuan pengujian ini untuk mengetahui apakah fitur tersebut berjalan sesuai dengan fungsinya dan mencari kesalahan yang masih ada.

Website: https://axioo-production.my.id/cleaning/auth/login.php

## Metode pengujian

Metode utama yang digunakan adalah Black Box dan White Box. Black Box berfokus pada input dan hasil yang ditampilkan aplikasi, sedangkan White Box melihat alur pada source code PHP. Pengujian ulang dilakukan setelah ada perubahan aplikasi. Langkah test case disusun menggunakan keyword-driven testing sesuai acuan ISO/IEC/IEEE 29119-5:2024. Playwright dan script lokal adalah bukti pengujian tambahan yang sudah ada.

## Update 4 Desember 2026

Repository dirapikan dan paket jadwal 3–6 Desember digabung pada 4 Desember. Retest: **88 PASS / 0 FAIL** (pemeriksaan lokal, statis, HTTP dummy, mock/SQLite dan Chromium offline), 30 file PHP lolos lint. Jumlah ini bukan 88 KDT unik. SRC-009–011 diperbaiki dan SRC-012–013 ditambahkan. Semua masih perlu retest integrasi.

- [Test Completion Report – hasil lokal](results/2026-12-04-final/report.md)
- [Pemetaan 56 KDT terhadap hasil lokal](results/2026-12-04-final/kdt-traceability.csv)
- [Checklist penyelesaian dan upload](docs/final-handoff.md)
- [Runner uji database asli](testing/mysql/README.md) dan [workflow QA runtime](.github/workflows/qa-runtime.yml)

Status manual KDT: 7 PARTIAL, 49 NOT RUN. Pengujian MySQL asli dan E2E belum dijalankan, wawancara QA belum dilakukan, dan laporan belum ditandatangani. Bukti TC-002 baru berupa screenshot offline. Laporan dan workbook lama dipertahankan sebagai catatan historis; status aktual terbaru ada pada dokumen update.

## Progres pengujian

| Tanggal | Kegiatan | Hasil |
|---|---|---|
| 23 November 2026 | Pengujian fitur login, stok dan transaksi menggunakan Playwright | 29 PASS, 0 FAIL, 1 warning |
| 24 November 2026 | Perubahan footer, registrasi dan navigasi; cek sintaks PHP | 27 file PHP lolos; uji fungsi belum lengkap |
| 28 November 2026 | Pengujian komponen lokal dan pengecekan source code | 25 PASS, 2 FAIL; 5 temuan kode (2 di antaranya juga muncul saat pengujian lokal) |
| 28 November 2026 | Dokumentasi tampilan 9 halaman website | 4 catatan untuk dicek ulang |

Total daftar test case awal adalah 30. Tidak semuanya dijalankan pada sesi Playwright 23 November. Bukti khusus TC-002 belum ditemukan.

## Update terakhir

Dari screenshot terbaru, tampilan sembilan halaman dan lima hasil filter/logout sudah didokumentasikan. Ada perbedaan angka stok antarhalaman dan beberapa hal yang perlu dicek ulang. [Catatan screenshot](results/2026-11-28/website-review.md).

Pada pengujian lokal versi 24 November, terdapat dua skenario yang belum sesuai: akses halaman kelola user dan transaksi tanpa sesi login. Dari pengecekan kode, ada tiga risiko tambahan pada proses tambah barang, perubahan stok dan pencocokan permintaan barang.

| Pekerjaan | Status |
|---|---|
| Test case awal | 30 skenario tersedia |
| Black Box manual pada versi terbaru | Bukti filter dan logout tersedia; uji fungsi belum selesai |
| White Box (review kode) | 10 pemeriksaan, 5 temuan |
| Regression testing | Sebagian |
| Perbaikan bug dan tes ulang | Belum dilakukan |
| Wawancara QA | Belum dilakukan |

Hasil 28 November berasal dari 3 uji HTTP biasa, 19 uji HTTP dengan database simulasi dan 5 pemeriksaan tampilan offline. MySQL belum tersedia di lingkungan tersebut. Jadi, hasil ini belum menjadi hasil pengujian manual pada website versi terbaru dengan database asli.

## File pengujian

- [Test plan](docs/test-plan.md) dan [acuan metode](docs/methodology-and-standard.md)
- [Daftar test case (Excel)](test-cases/test-cases.xlsx) / [CSV](test-cases/test-cases.csv)
- [Hasil pengujian awal](results/test-execution-report.md)
- [Hasil pengujian 28 November](results/2026-11-28/report.md)
- [Temuan screenshot terbaru](bug-reports/website-findings-2026-11-28.md)
- [Daftar bug](bug-reports/defects-2026-11-28.md) dan [status regression](results/2026-11-28/regression-status.csv)
- [Screenshot](evidence/), [riwayat perubahan](docs/CHANGELOG.md), dan [rencana pembagian tugas](docs/pembagian-tugas.md)
- [Pertanyaan wawancara QA](interview/qa-interview-questions.md)

## Revisi acuan 28 November

- [Keyword library](test-cases/keyword-library.csv), [56 test case manual](test-cases/keyword-test-cases.csv), [langkah keyword](test-cases/keyword-steps.csv), dan [test procedure](docs/test-procedures.md).
- [Workbook Excel](test-cases/test-cases.xlsx) berisi kasus historis dan lembar KDT baru.
- 30 kasus awal, 10 regresi, 9 cek ulang defect, 4 end-to-end dan 3 filter status. Tujuh kasus memiliki bukti sebagian (PARTIAL); 49 belum dijalankan (NOT RUN). Hasil historis tetap dipisahkan.

Acuan: ISO/IEC/IEEE 29119-5:2024, *Software and systems engineering — Software testing — Part 5: Keyword-driven testing*, edisi ke-2, Desember 2024. Acuan yang tersedia adalah preview 14 halaman (sampai klausul 5.2.1). Klausul 6–8 dan lampiran hanya terlihat pada daftar isi. Kelompok menggunakan konsep yang dapat diperiksa pada klausul 3, 4 dan 5; belum mengklaim full maupun tailored conformance karena persyaratan klausul 7 belum dapat diperiksa.

## Cek filter stok dan logout

Lima screenshot tambahan: Peralatan 28, Menipis 13, Cukup 25, Habis 13, dan pesan logout. [Hasil pengamatan dan langkah lanjutan](results/2026-11-28/stock-filter-review.md).
