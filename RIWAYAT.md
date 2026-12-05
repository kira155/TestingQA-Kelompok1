# Testing QA – Cleaning Service System

**Arsip sebelum pengujian lengkap.** Lihat [ringkasan aktif](README.md) untuk angka dan status yang dipakai pada penyerahan.

**Kelompok 1 | Testing & Quality Assurance | Teknik Informatika – Universitas Pamulang**

> **Status proyek: Tahap finalisasi dan validasi akhir**  
> Update 5 Desember 2026 — pengujian tambahan API, security, unit, Gray Box dan KDT otomatis telah dilakukan. Performance Testing tidak termasuk scope. CI patch terbaru, pelaksanaan UAT, review QA dan approval masih perlu konfirmasi.

## Anggota kelompok

| No. | Nama | NIM |
|---|---|---|
| 1 | Abdul Kholik | 231011400097 |
| 2 | Ahmad Reza | 231011403385 |
| 3 | Akbar Rusmanto | 231011401424 |
| 4 | Adjie Febrianto | 231011400092 |

## Tentang aplikasi

Cleaning Service System merupakan aplikasi pengelolaan stok barang cleaning, mulai dari permintaan, penerimaan hingga pengeluaran barang. Pengujian dilakukan untuk memastikan fungsi aplikasi sesuai kebutuhan, mengurangi kesalahan pencatatan stok dan memeriksa hak akses pengguna.

**Website:** [Cleaning Service System](https://axioo-production.my.id/cleaning/auth/login.php)

## Update terbaru – 5 Desember 2026

| Pengujian | Hasil | Scope |
|---|---|---|
| Component regression | 74/74 PASS | PHP/SQLite/fixture lokal |
| Unit testing | 9/9 PASS | Helper stok dan CSRF |
| API / HTTP contracts | 9/9 PASS | HTTP lokal fixture |
| Security HTTP dan DOM | 18/18 PASS | Fixture lokal; bukan pentest penuh |
| Automated KDT | 21 PASS, 35 NOT RUN | 81/308 langkah; Chromium offline |
| Database & Integration | 23/23 PASS | CI #6 versi sebelumnya |
| PHP lint | 36/36 PASS | File PHP cleaning dan testing |
| UAT & professional validation | PENDING | Form siap; perlu pengguna/reviewer |
| Performance testing | Di luar scope | Tidak dikerjakan |

Dua temuan tambahan SRC-016 (parameter autentikasi array) dan SRC-017 (DOM text sink) diperbaiki dan diuji lokal. Retest CI versi baru masih diperlukan. Hasil suite dapat tumpang tindih; tidak dijumlahkan sebagai test case unik.

**Dokumen baru:** [Audit 16 pertemuan](docs/nonperformance-matrix.md) · [Laporan terbaru](results/2026-12-05-nonperformance/report.md) · [Excel hasil KDT](results/2026-12-05-nonperformance/KDT_Results_05_Des.xlsx) · [Laporan Word](results/2026-12-05-nonperformance/Test_Completion_Report_05_Des.docx) · [KDT 56 kasus](results/2026-12-05-nonperformance/kdt/cases.csv) · [308 langkah](results/2026-12-05-nonperformance/kdt/steps.csv) · [UAT](testing/uat/README.md).

**Workflow:** [QA runtime checks](.github/workflows/qa-runtime.yml) (DB dan Xdebug, SSL fix tetap) dan [QA non-performance checks](.github/workflows/qa-nonperformance.yml) (unit, API/security, Chromium/Firefox/WebKit).

## Ringkasan progres historis – 4 Desember

| 56 test case KDT | 102/102 pemeriksaan lokal | 23/23 DB & integrasi CI | 17 laporan SRC |
| :---: | :---: | :---: | :---: |
| Skenario tersedia | PASS pada retest patch 4 Des | PASS pada workflow #6 | Terdokumentasi |

### Checklist pekerjaan

- [x] Penyusunan test plan, test case dan matriks kebutuhan.
- [x] Penyusunan keyword library (25 keyword) dan keyword steps (308 langkah).
- [x] Dokumentasi pengujian Black Box awal dan review White Box.
- [x] Pengujian lokal login, session, hak akses, stok dan transaksi.
- [x] Regression testing lokal dan pencatatan temuan bug.
- [x] Perbaikan SRC-009 sampai SRC-013 serta retest lokal.
- [x] Penyusunan bukti, laporan lokal dan runner pengujian database.
- [x] Perapian repository dan penyelesaian sisa merge conflict.
- [x] Verifikasi GitHub Actions dan pengujian MariaDB: 12 DB + 11 integrasi PASS.
- [ ] Eksekusi ulang KDT manual termasuk E2E browser, retest defect tersisa dan pengukuran branch coverage.
- [ ] Wawancara, validasi hasil oleh QA profesional dan persetujuan anggota.
- [x] Penyusunan laporan akhir sementara dan lembar approval.
- [x] Memasukkan bukti integrasi ke laporan akhir sementara.
- [ ] Review dan persetujuan asli laporan akhir.

Checklist ini menunjukkan progres pekerjaan, bukan persentase kelulusan aplikasi.

## Paket validasi akhir (4 Desember)

Retest patch terbaru: **102 PASS, 0 FAIL**; 34 file PHP lulus lint (termasuk runner). Bukti CI #6: 23/23 PASS pada versi sebelum patch ini. [Laporan terbaru](results/2026-12-04-hardening/report.md).

| Tahap | Persiapan | Eksekusi / persetujuan |
|---|---|---|
| Database & Integration | 12 DB assertion + 11 pemeriksaan HTTP, CI dan panduan | **PASS 23/23 (CI #6)** |
| Manual KDT | 56 kasus, 308 langkah; pencatat dan lembar kerja siap | 7 PARTIAL, 49 NOT RUN historis |
| QA Professional Validation | Paket review internal, pertanyaan dan form siap | Belum ada validasi eksternal |
| Final Report & Approval | Laporan sementara dan lembar approval siap | Bukti CI dilampirkan; persetujuan PENDING |

- [Panduan database dan integrasi](testing/mysql/README.md)
- [Panduan manual KDT](docs/manual-kdt-runbook.md) · [Lembar 308 langkah](test-cases/manual-kdt-step-worksheet.csv)
- [Paket review QA](interview/qa-review-package.md) · [Approval](docs/final-approval.md)

## Database & Integration Testing — PASS

[Workflow #6](https://github.com/kira155/TestingQA-Kelompok1/actions/runs/47368928072) · [Laporan CI](results/2026-12-04-ci/report.md) · [Evidence](results/2026-12-04-ci/)

| Suite | PASS | FAIL |
|---|---:|---:|
| Database MariaDB | 12 | 0 |
| Integration HTTP | 11 | 0 |
| **Total CI** | **23** | **0** |

Empat assertion E2E otomatis lulus. Status manual tetap 7 PARTIAL dan 49 NOT RUN. 102 pemeriksaan lokal terbaru dan 23 assertion CI historis dilaporkan terpisah karena cakupannya dapat tumpang tindih.

## Hasil pengujian 4 Desember (historis)

| Bagian | PASS | FAIL |
|---|---:|---:|
| Review source dan regresi | 7 | 0 |
| Review perbaikan defect | 5 | 0 |
| Session dan hak akses | 12 | 0 |
| Stok dan filter | 18 | 0 |
| Permintaan barang | 11 | 0 |
| Barang masuk | 7 | 0 |
| Barang keluar | 7 | 0 |
| Akses halaman privat | 4 | 0 |
| Pemeriksaan form Chromium offline | 11 | 0 |
| Login, logout dan registrasi (HTTP fixture) | 9 | 0 |
| Ringkasan pending (SQLite) | 3 | 0 |
| Browser tambahan | 8 | 0 |
| **Total pemeriksaan lokal** | **102** | **0** |

Setelah merge, enam script pengujian dijalankan kembali: **68 PASS, 0 FAIL**. Hasil ini merupakan pengujian ulang subset dari 88 pemeriksaan sebelumnya, bukan penambahan jumlah test case. [Bukti retest setelah merge](results/2026-12-04-final/post-merge-retest.txt).

Pengujian tersebut menggunakan review statis, PHP lokal, HTTP dengan sesi dummy, mock database/SQLite dan Chromium offline. Pengujian MariaDB dan HTTP integrasi pada CI lulus 23/23; hosting versi terbaru belum diverifikasi.

### Validasi patch terbaru

- [x] Perbaikan ringkasan pending dan validasi ID/qty, retest lokal 102/102.
- [ ] CI patch terbaru: 12 DB + 14 integrasi (termasuk tiga assertion baru), Xdebug coverage.
- [ ] Verifikasi manual/QA dan persetujuan.

### Status keyword-driven testing

| Status manual | Jumlah |
|---|---:|
| PASS | 0 |
| FAIL | 0 |
| PARTIAL | 7 |
| NOT RUN | 49 |
| **Total** | **56** |

Sebanyak **55 dari 56** test case memiliki pemetaan bukti terkait (termasuk FU-009 query lokal). REG-008 menunggu eksekusi CI valid/duplikat. [Pemetaan terbaru](results/2026-12-04-hardening/kdt-evidence-review.csv). Status manual tetap dipisahkan dari hasil otomatis. Pemetaan historis lokal tetap disimpan. [Pemetaan CI terbaru](results/2026-12-04-ci/kdt-ci-traceability.csv) menautkan 15 dari 56 kasus ke assertion CI terkait; ini bukan 15 kelulusan manual. Bukti khusus TC-002 sudah tersedia berupa screenshot offline, bukan screenshot hosting.

### Status perbaikan bug

| ID | Bagian | Status |
|---|---|---|
| SRC-001–004, 006–008 | Akses transaksi, stok, permintaan, histori dan CSRF | Patch tersedia; perlu retest integrasi |
| SRC-005 | Trigger update transaksi | Trigger schema CI PASS; penerapan migrasi produksi belum diverifikasi |
| SRC-009–011 | Session timeout, ID pengguna dan filter stok | Retest lokal PASS |
| SRC-012–013 | Akses ekspor dan konsistensi guard session | Retest lokal PASS |
| SRC-014–015 | Ringkasan pending dan validasi ID/qty | Patch dan 6 pemeriksaan lokal PASS; menunggu CI |

[Review defect setelah CI](results/2026-12-04-ci/defect-ci-review.md) mencatat bukti baru tanpa menutup defect otomatis. Catatan D-01–D-09 tetap tersedia sebagai riwayat temuan.

## Riwayat pengerjaan

| Tanggal / jadwal | Kegiatan | Hasil |
|---|---|---|
| 23 Nov | Black Box menggunakan Playwright | 29 PASS, 0 FAIL, 1 warning |
| 24 Nov | Revisi footer, registrasi dan navigasi | 27 PHP lint PASS |
| 28 Nov | Review White Box, komponen lokal, dokumentasi KDT | 25 PASS, 2 FAIL; 5 temuan kode |
| 30 Nov | Retest source | 12 pemeriksaan statis PASS |
| 1 Des | Login, session dan hak akses | 9 PASS, 2 FAIL |
| 2 Des | Stok dan pencarian | 15 PASS, 1 FAIL |
| 3 Des (jadwal) | Permintaan barang | 8 PASS lokal |
| 4 Des (jadwal) | Barang masuk | 7 PASS lokal |
| 5 Des (jadwal) | Barang keluar | 7 PASS lokal |
| 6 Des (jadwal) | Bug fixing dan regression | 64 PASS lokal |
| 4 Des (aktual) | Konsolidasi hasil, perbaikan dan review repository | 88 PASS lokal; 30 PHP lint PASS |
| 4 Des (aktual) | Perbaikan sisa merge conflict | 68 PASS pada retest enam script |

Paket jadwal 3–6 Desember disiapkan pada 2 Desember dan dikonsolidasikan 4 Desember. Tanggal jadwal bukan klaim tanggal eksekusi/commit GitHub. Hasil historis disimpan terpisah dan tidak dijumlahkan dengan hasil terbaru.

## Dokumen dan bukti pengujian

| Dokumen | File |
|---|---|
| Perencanaan | [Test Plan](docs/test-plan.md) · [Metodologi](docs/methodology-and-standard.md) |
| Test Case | [Excel historis](test-cases/test-cases.xlsx) · [Excel pemetaan terbaru](results/2026-12-04-hardening/KDT_Evidence_Latest.xlsx) · [CSV awal](test-cases/test-cases.csv) · [KDT](test-cases/keyword-test-cases.csv) |
| Keyword-driven testing | [Keyword Library](test-cases/keyword-library.csv) · [Keyword Steps](test-cases/keyword-steps.csv) · [Prosedur](docs/test-procedures.md) |
| Traceability | [RTM](docs/requirements-traceability-matrix.md) · [Pemetaan hasil KDT](results/2026-12-04-final/kdt-traceability.csv) |
| Hasil terbaru | [Test Completion Report terbaru (Word)](results/2026-12-04-hardening/Test_Completion_Report.docx) · [Laporan teknis](results/2026-12-04-hardening/report.md) · [Laporan lokal historis](results/2026-12-04-final/report.md) · [Retest setelah merge](results/2026-12-04-final/post-merge-retest.txt) |
| Hasil historis | [Daftar laporan](results/README.md) · [Laporan awal](results/Test_Execution_Report.docx) |
| Bug & evidence | [Bug reports](bug-reports/) · [Screenshot awal](evidence/) · [Screenshot offline terbaru](results/2026-12-04-final/evidence/) |
| Validasi QA | [Pertanyaan wawancara](interview/qa-interview-questions.md) · [Form validasi](interview/qa-validation-template.md) |
| Pengerjaan | [Changelog](docs/CHANGELOG.md) · [Pembagian tugas](docs/pembagian-tugas.md) · [Handoff](docs/final-handoff.md) |

## Metode dan acuan

- Black Box: validasi input, output, navigasi dan fungsi aplikasi.
- White Box: penelusuran kondisi, query, alur source PHP dan pemeriksaan regresi; branch coverage Xdebug disiapkan untuk CI; belum ada hasil aktual.
- Keyword-driven testing: penyusunan langkah menggunakan keyword sesuai konsep ISO/IEC/IEEE 29119-5:2024 (*Software testing — Part 5: Keyword-driven testing*).

Acuan yang tersedia adalah preview 14 halaman sampai klausul 5.2.1. Klausul 6–8 dan lampiran hanya terlihat pada daftar isi. Proyek menggunakan konsep yang dapat diperiksa pada klausul 3–5 dan tidak mengklaim kesesuaian penuh atau tailored conformance terhadap standar.

## Tahap penyelesaian (termasuk tindak lanjut dari 4 Desember)

| Prioritas | Pekerjaan tersisa | Bukti yang diperlukan |
|---|---|---|
| 1 | Database & integrasi CI #6 — lulus (versi sebelumnya) | [23 PASS, 0 FAIL](results/2026-12-04-ci/report.md) |
| 2 | Uji KDT manual dan E2E browser pada staging; konfirmasi CI patch terbaru | Actual result, status, tester, tanggal dan screenshot; retest bug |
| 3 | Review White Box dan branch coverage | Hasil pengukuran coverage; validasi cabang kritis |
| 4 | Wawancara dan validasi QA | Jawaban narasumber asli dan tindak lanjut |
| 5 | Finalisasi laporan | Update workbook, laporan Word, referensi, kontribusi dan persetujuan anggota |

### Menjalankan pengecekan

Dari root repository, dengan Python dan PHP CLI tersedia:

```bash
python scripts/verify_repository.py
python cleaning/tests/test_action_flows.py
```

Pengujian database: ikuti [panduan MySQL](testing/mysql/README.md) atau buka GitHub Actions → **QA runtime checks** ([workflow](.github/workflows/qa-runtime.yml)). Gunakan database uji terisolasi, bukan database produksi. Jangan deploy fixture atau script pengujian ke hosting.

**Kesimpulan sementara:** pengujian lokal terbaru dan CI #6 lulus pada scope yang dijalankan. Keputusan release tetap menunggu CI patch terbaru, sisa KDT, UAT, verifikasi risiko, review QA dan persetujuan kelompok. Performance tidak dikerjakan.
