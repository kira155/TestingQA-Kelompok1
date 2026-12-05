# Cleaning Service System — Pengujian Kelompok 1

Teknik Informatika, Universitas Pamulang. Praktikum Testing dan Quality Assurance, 5 Desember 2026.

**56 dari 56 kasus KDT lulus di Chromium, Firefox, dan WebKit.** Masing-masing menjalankan 308 langkah pada aplikasi PHP dan MariaDB lokal. Pada contoh permintaan 5 unit, penerimaan 3 lalu 2 menaikkan saldo dari 10 menjadi 13 lalu 15. UAT, wawancara praktisi QA dan persetujuan anggota masih menunggu peserta.

[Laporan Word](results/2026-12-05-verifikasi/Laporan_QA_Kelompok_1.docx) · [Rekap Excel](results/2026-12-05-verifikasi/Rekap_QA_Kelompok_1.xlsx) · [Hasil dan bukti](results/2026-12-05-verifikasi/report.md)

## Anggota dan fokus review

| Nama | NIM | Fokus yang diusulkan |
|---|---|---|
| Abdul Kholik | 231011400097 | Regresi kode, retest temuan dan GitHub Actions |
| Ahmad Reza | 231011403385 | Login, hak akses dan tampilan pada beberapa ukuran layar |
| Akbar Rusmanto | 231011401424 | Database, stok, permintaan dan transaksi ujung ke ujung |
| Adjie Febrianto | 231011400092 | Dokumentasi bukti, persiapan UAT dan wawancara QA |

## Apa yang dilengkapi

- Konflik merge pada driver pengujian transaksi dan changelog sudah diperbaiki. Setelah itu 80 tes komponen lulus dan 37 file PHP lolos lint.
- Seluruh kasus pada lembar keyword berjalan di aplikasi lokal seperti pada browser pengguna, termasuk alur yang memerlukan HTTP, CLI atau pencocokan ke database. REG-010 mencakup pengulangan 30 kasus awal.
- Hasil database pada versi yang diuji adalah 12/12 pemeriksaan MariaDB dan 14/14 pemeriksaan integrasi HTTP. Cakupan Xdebug dan hasil restart serta restore disertakan.
- Menu pada 768 piksel dan gambar cadangan di detail Barang Masuk sudah diperbaiki. Bukti awal dan hasil retest tersedia pada [register temuan](results/2026-12-05-verifikasi/register-temuan.csv).

## Hal yang masih terbuka

| Kegiatan | Status | Tempat mencatat bukti |
|---|---|---|
| KDT manual | 7 kasus parsial, 49 belum dijalankan secara manual. Jika dosen meminta uji manual, lengkapi hasil atau dokumentasikan persetujuan atas bukti otomatis. | [Lembar langkah](test-cases/manual-kdt-step-worksheet.csv) |
| UAT Admin dan Staff | Belum ada hasil langsung dari pengguna untuk 8 skenario. | [Skenario](testing/uat/uat-cases.csv) dan [berita acara](testing/uat/README.md) |
| Wawancara dan validasi profesional | Menunggu jawaban narasumber. | [Form validasi](interview/qa-validation-template.md) |
| Persetujuan empat anggota | Belum ada keputusan individu. | [Persetujuan](docs/final-approval.md) |

Performance testing dikecualikan. Hasil GitHub Actions untuk salinan sumber dicatat di [rekaman CI](results/2026-12-05-verifikasi/ci-github.json). Paket perbaikan ini diuji lokal dan belum memiliki run GitHub sendiri.

[Materi dan cakupan](docs/nonperformance-matrix.md) · [Pemetaan kebutuhan](docs/requirements-traceability-matrix.md) · [Cara uji ulang](testing/staging/README.md) · [Riwayat sebelumnya](RIWAYAT.md) · [Hasil lanjutan fixture](results/2026-12-05-finalization/report.md)
