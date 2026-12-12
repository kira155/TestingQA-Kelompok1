# Hasil Pengujian

**12 Desember 2026 — [Audit penyerahan akhir](2026-12-12/report.md).** Pemeriksaan konsistensi dokumen, evidence KDT dan fingerprint source; bukan eksekusi runtime baru.

**Finalisasi 8 Desember — [Retest dan audit bukti](2026-12-08-final/report.md).** [Word final](2026-12-08-final/Laporan_Final_QA.docx) · [Indeks KDT](2026-12-08-final/kdt-final-index.csv).

**8 Desember 2026 – [Pembaruan dokumentasi validasi QA](2026-12-08/report.md).** Bukti sesi review tersedia; bukan eksekusi pengujian baru. Hasil teknis 5 Desember tetap berlaku sebagai catatan versi yang diuji.

**Hasil terbaru.** [Laporan verifikasi](2026-12-05-verifikasi/report.md) memuat 56 kasus per mesin browser dan bukti MariaDB lokal. [Retest lanjutan pada fixture](2026-12-05-finalization/report.md) memuat tahap sebelumnya.

- [5 Desember – Non-performance QA](2026-12-05-nonperformance/report.md): 74 component, 9 unit, 9 API, 18 security PASS; 21 KDT / 81 langkah PASS, 35 NOT RUN. CI lama dan manual tetap terpisah.

- [Retest setelah merge, 4 Desember 2026](2026-12-04-final/post-merge-retest.txt): enam script lokal, 68 PASS, 0 FAIL; pemeriksaan integritas lulus.

- [4 Desember 2026 – Test Completion Report lokal](2026-12-04-final/report.md): 88 PASS / 0 FAIL, 30 PHP lint; 56 kasus manual belum seluruhnya dieksekusi. Bukti TC-002 offline baru.

- [30 November 2026](2026-11-30/report.md): pengecekan statis, sintaks PHP, konsistensi repository dan dua respons HTTP lokal.

- [23 November 2026](test-execution-report.md): hasil sesi Playwright, 29 PASS, 0 FAIL, 1 warning. Dua test case awal memiliki catatan PASS dari sesi lain.
- [28 November 2026](2026-11-28/report.md): 27 pemeriksaan komponen lokal, 25 PASS dan 2 FAIL, serta review kode PHP.
- [Laporan Word pengujian awal](Test_Execution_Report.docx).

CI sudah mencakup empat assertion E2E otomatis; eksekusi manual end-to-end dengan browser dan database uji belum lengkap.

- [28 November 2026 – dokumentasi tampilan website](2026-11-28/website-review.md): 14 screenshot dan catatan pengecekan lanjutan.

- [Lembar hasil KDT manual](../test-cases/keyword-test-cases.csv): 56 kasus; 7 PARTIAL, 49 NOT RUN. Isi hasil lengkap setelah pengujian manual.

- [Filter stok dan logout](2026-11-28/stock-filter-review.md): lima bukti tambahan.

- [1 Desember 2026 – session dan hak akses](2026-12-01/report.md): 11 skenario komponen HTTP lokal, 9 PASS dan 2 FAIL.

- [2 Desember 2026 – stok dan filter](2026-12-02/report.md): 16 skenario komponen PHP dengan adapter SQLite, 15 PASS dan 1 FAIL. Disiapkan 1 Desember malam untuk commit berikutnya.

- [3 Desember 2026 – Permintaan barang](2026-12-03/report.md): paket disiapkan dan diuji 2 Desember; hasil lokal, bukan E2E MySQL.

- [4 Desember 2026 – Barang masuk](2026-12-04/report.md): paket disiapkan dan diuji 2 Desember; hasil lokal, bukan E2E MySQL.

- [5 Desember 2026 – Barang keluar](2026-12-05/report.md): paket disiapkan dan diuji 2 Desember; hasil lokal, bukan E2E MySQL.

- [6 Desember 2026 – perbaikan dan retest](2026-12-06/report.md): 64 PASS, 0 FAIL pada pemeriksaan lokal; disiapkan 2 Desember.

## Validasi akhir – 4 Desember 2026
[Laporan sementara](2026-12-04-validation/report.md): retest 88/88 lokal lulus; database dan integrasi CI lulus setelah perbaikan koneksi. Manual dan approval masih pending.

## CI #6 – 4 Desember 2026
[Workflow](https://github.com/kira155/TestingQA-Kelompok1/actions/runs/47368928072) · [Laporan dan bukti](2026-12-04-ci/report.md): 12 DB PASS dan 11 integrasi PASS, 0 FAIL.

## Finalisasi teknis – 4 Desember
[Retest patch terbaru](2026-12-04-hardening/report.md): 102 PASS, 34 PHP lint PASS, 55/56 pemetaan bukti. CI #6 historis 23 PASS; CI patch dan coverage masih pending.
