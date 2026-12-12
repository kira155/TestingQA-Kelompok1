# Testing & Quality Assurance — Cleaning Service System

**Universitas Pamulang · Teknik Informatika · Kelompok 1**

**Status: FINAL — Pengujian teknis dan dokumentasi selesai**  
Versi penyerahan: 12 Desember 2026  
Acuan KDT: ISO/IEC/IEEE 29119-5:2024

Repository ini merupakan hasil akhir tugas Testing & Quality Assurance pada aplikasi Cleaning Service System. Pengujian berfokus pada fungsi login, hak akses, pengelolaan stok, permintaan barang, transaksi masuk dan keluar, serta laporan. Hasil pengujian, perbaikan program, dan dokumentasi disimpan dalam repository ini sebagai bahan penilaian akhir.

## 1. Anggota kelompok

| Nama | NIM |
|---|---|
| Abdul Kholik | 231011400097 |
| Ahmad Reza | 231011403385 |
| Akbar Rusmanto | 231011401424 |
| Adjie Febrianto | 231011400092 |

## 2. Hasil akhir pengujian

| Metode | Hasil terdokumentasi |
|---|---|
| Keyword-Driven Testing | **56/56 test case PASS** pada setiap browser |
| Keyword steps | 308/308 PASS pada setiap browser; 25 keyword |
| Black Box, Gray Box dan System Testing | Bukti pengujian fungsional dan E2E tersedia |
| Unit Testing | 13/13 PASS |
| Component & Regression Testing | 80/80 PASS |
| Database Testing | 12/12 PASS |
| Integration Testing | 14/14 PASS |
| API Testing | 9/9 PASS |
| Security Testing | 18/18 PASS (17 HTTP, 1 DOM) |
| Compatibility Testing | Chromium, Firefox dan WebKit |
| Recovery Testing | 6/6 PHP dan 3/3 MariaDB PASS |
| PHP Syntax Check | 37/37 PASS |
| Performance Testing | 2 skenario JMeter terdokumentasi, 0% error |
| White Box Testing | Coverage terukur dan laporan tersedia |
| Bug Management | 19 temuan aplikasi dan 1 kendala QA terdokumentasi; bukti retest tersedia |

Angka di atas berasal dari hasil verifikasi 5 Desember 2026 dan laporan JMeter yang tersedia. Retest 8 Desember mencatat 74 pemeriksaan komponen, 13 unit, 9 API, 17 keamanan HTTP, 6 CSRF, 6 recovery PHP dan 37 lint lulus. Suite dapat beririsan; 56 adalah jumlah kasus KDT unik, bukan penjumlahan semua pemeriksaan.

### Keyword-Driven Testing

| Browser | Test case | Langkah keyword |
|---|---:|---:|
| [Chromium](results/2026-12-05-verifikasi/chromium/kasus.csv) | 56/56 PASS | 308/308 PASS |
| [Firefox](results/2026-12-05-verifikasi/firefox/kasus.csv) | 56/56 PASS | 308/308 PASS |
| [WebKit](results/2026-12-05-verifikasi/webkit/kasus.csv) | 56/56 PASS | 308/308 PASS |

### White Box Coverage

| Metrik | Hasil |
|---|---:|
| Line coverage | 72,63% (706/972) |
| Basic block coverage | 60,94% (284/466) |
| Control-flow edge coverage | 45,67% (295/646) |

Coverage berdasarkan 17 file aplikasi yang teramati oleh Xdebug, bukan seluruh source code. [Detail coverage](results/2026-12-05-verifikasi/coverage.json).

### Performance Testing

| Skenario | Request | Rata-rata respons | Error rate |
|---|---:|---:|---:|
| PT-001 | 100 | 249 ms | 0% |
| PT-002 | 1.000 | 84 ms | 0% |

Dua skenario JMeter menggunakan satu virtual user untuk GET halaman login, bukan 100 atau 1.000 pengguna bersamaan. Tidak ada pengujian beban tambahan. [Laporan performance](docs/performance-testing-report.md).

## 3. Checklist hasil penyerahan

- [x] Test Plan, Test Case, Test Procedure dan Traceability Matrix tersedia.
- [x] Keyword Library dan 308 langkah pengujian tersedia.
- [x] Eksekusi KDT otomatis pada tiga browser terdokumentasi.
- [x] Pengujian unit, database, integrasi, API, security dan regression terdokumentasi.
- [x] White Box Coverage, compatibility, recovery dan laporan JMeter tersedia.
- [x] Bug report, register temuan, perbaikan dan bukti retest tersedia.
- [x] Dokumentasi sesi review QA profesional tersedia.
- [x] Pemetaan kesiapan teknis untuk delapan skenario UAT tersedia.
- [x] Laporan akhir Word, rekap Excel dan audit evidence tersedia.

## 4. Dokumen akhir

| Dokumen | File |
|---|---|
| Laporan akhir | [Laporan Final QA (Word)](results/2026-12-08-final/Laporan_Final_QA.docx) |
| Rekap hasil | [Rekap QA (Excel)](results/2026-12-05-verifikasi/Rekap_QA_Kelompok_1.xlsx) |
| Test Plan dan metode | [Test Plan](docs/test-plan.md) · [Metodologi](docs/methodology-and-standard.md) |
| KDT | [Test Case](test-cases/keyword-test-cases.csv) · [Keyword Library](test-cases/keyword-library.csv) · [Keyword Steps](test-cases/keyword-steps.csv) |
| Traceability | [RTM](docs/requirements-traceability-matrix.md) · [Indeks bukti KDT](results/2026-12-08-final/kdt-final-index.csv) |
| Hasil teknis | [Verifikasi 5 Desember](results/2026-12-05-verifikasi/report.md) · [Retest 8 Desember](results/2026-12-08-final/report.md) |
| Bug report | [Daftar bug](bug-reports/) · [Review defect](results/2026-12-08-final/defect-closure-review.csv) |
| Review QA | [Dokumentasi sesi Heri Setiawan](interview/qa-interview-evidence-2026-12-08.md) |
| UAT | [Review kesiapan teknis](results/2026-12-08-final/uat-technical-readiness.csv) |
| Penyerahan | [Ringkasan akhir](docs/penyerahan-akhir.md) · [Audit final 12 Desember](results/2026-12-12/report.md) |

## 5. Struktur repository

```text
TestingQA-Kelompok1/
├── cleaning/          Source aplikasi dan database
├── docs/              Perencanaan dan dokumentasi QA
├── test-cases/        Test case, keyword dan langkah pengujian
├── testing/           Script dan skenario pengujian
├── bug-reports/       Laporan temuan
├── evidence/          Screenshot pengujian
├── interview/         Dokumentasi review QA
├── results/           Hasil, laporan dan bukti pengujian
├── scripts/           Pemeriksaan konsistensi repository
└── .github/workflows/  Konfigurasi pengujian otomatis
```

## 6. Kesimpulan

Berdasarkan hasil yang terdokumentasi, 56 skenario KDT otomatis telah lulus pada ketiga browser. Pengujian database, integrasi, unit, regresi, API dan keamanan memberikan hasil yang mendukung kesiapan aplikasi untuk evaluasi akhir perkuliahan. Dokumentasi teknis dan bukti pengujian telah disusun sebagai paket final penyerahan tugas.

**Catatan lingkup penyerahan:** status final berlaku untuk dokumentasi dan pengujian teknis yang dilaporkan, bukan persetujuan rilis. Rekaman sesi review Heri Setiawan tersedia, namun rekomendasi dan persetujuan reviewer belum terkonfirmasi. UAT pengguna belum tercatat (0/8; 7 skenario memiliki bukti teknis terkait, 1 parsial). Catatan manual KDT tetap 7 PARTIAL dan 49 NOT RUN; eksekusi otomatis dipisahkan dari manual. Persetujuan anggota, penutupan resmi defect dan CI commit terbaru belum terverifikasi. Acuan KDT tidak berarti sertifikasi atau klaim kepatuhan penuh terhadap ISO. Rincian administrasi penerimaan tersedia pada [form konfirmasi akhir](docs/konfirmasi-final.md).

Audit repository pada 12 Desember memeriksa ulang konsistensi bukti yang tersimpan, bukan menjalankan ulang seluruh pengujian aplikasi. [Riwayat pengujian](results/README.md) · [Changelog](docs/CHANGELOG.md) · [GitHub Actions](https://github.com/kira155/TestingQA-Kelompok1/actions).
