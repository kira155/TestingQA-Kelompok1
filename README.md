# Cleaning Service System — Testing & Quality Assurance

Kelompok 1 · Teknik Informatika · Universitas Pamulang  
**Status: Technical Testing Completed — Ready for Final Review**  
**Pembaruan: 8 Desember 2026.** Pengujian teknis terdokumentasi; penerimaan pengguna dan persetujuan akhir belum dikonfirmasi.

**[Mulai dari ringkasan penyerahan akhir](docs/penyerahan-akhir.md)** — indeks laporan, hasil pengujian, review internal, dan batas klaim.  
Acuan rancangan KDT: **ISO/IEC/IEEE 29119-5:2024**.

Pengujian teknis lokal pada 5 Desember mencatat **56/56 kasus KDT lulus pada masing-masing Chromium, Firefox dan WebKit**. Sesi review dengan narasumber Heri Setiawan sudah memiliki bukti rekaman yang diterima 8 Desember. Tanggapan serta keputusan reviewer belum dikonfirmasi.

[Laporan Word](results/2026-12-05-verifikasi/Laporan_QA_Kelompok_1.docx) · [Rekap teknis Excel](results/2026-12-05-verifikasi/Rekap_QA_Kelompok_1.xlsx) · [Update validasi 8 Desember](results/2026-12-08/report.md) · [Dokumentasi wawancara](interview/qa-interview-evidence-2026-12-08.md)

[Laporan final Word](results/2026-12-08-final/Laporan_Final_QA.docx) · [Audit dan retest 8 Desember](results/2026-12-08-final/report.md) · [Form konfirmasi final](docs/konfirmasi-final.md)

## Ringkasan hasil pengujian

| Pengujian | Hasil terdokumentasi | Bukti |
|---|---|---|
| Automated KDT | 56/56 kasus, 308/308 langkah per browser | [Chromium](results/2026-12-05-verifikasi/chromium/kasus.csv), [Firefox](results/2026-12-05-verifikasi/firefox/kasus.csv), [WebKit](results/2026-12-05-verifikasi/webkit/kasus.csv) |
| Unit | 13/13 PASS | [Laporan](results/2026-12-05-verifikasi/report.md) |
| Komponen/regresi | 80/80 PASS | [Console](results/2026-12-05-verifikasi/component.txt) |
| Database dan integrasi lokal | 12/12 + 14/14 PASS | [Hasil](results/2026-12-05-verifikasi/integrasi/integration-results.csv) |
| HTTP/API dan keamanan | 9/9 + 18/18 PASS | [Hasil](results/2026-12-05-verifikasi/api/results.csv) |
| White Box (17 file teramati) | Line 72,63%; blok dasar 60,94%; edge 45,67% | [Xdebug](results/2026-12-05-verifikasi/coverage.json) |
| Recovery | 6/6 PHP + 3/3 MariaDB PASS | [Laporan](results/2026-12-05-verifikasi/report.md) |
| PHP lint | 37/37 PASS | [Console](results/2026-12-05-verifikasi/php-lint.txt) |
| Performance tambahan | 2 skenario JMeter GET login, 0% error tercatat | [Laporan JMeter](docs/performance-testing-report.md) |

Tabel ini mencatat hasil historis 5 Desember dan JMeter yang sudah tersedia. Retest lokal 8 Desember secara terpisah mencatat 74 komponen, 13 unit, 9 API, 17 security HTTP, 6 CSRF, 6 recovery PHP, dan 37 lint lulus. Audit CSV memverifikasi semua 56 ID dan 308 keyword/parameter per browser beserta bukti. [Hasil lengkap](results/2026-12-08-final/report.md). Suite dapat saling tumpang tindih; 56 adalah kasus KDT unik. Coverage terbatas pada file yang teramati, bukan seluruh aplikasi.

## Checklist finalisasi

- [x] Test planning, test case dan keyword library (25 keyword).
- [x] Black Box, Gray Box, White Box dan unit testing terdokumentasi.
- [x] Regression, database, integrasi, E2E, API, security dan recovery diuji lokal.
- [x] Automated KDT dan kompatibilitas tiga browser — 56/56 per browser.
- [x] Register temuan serta laporan teknis dan rekap Excel tersedia.
- [x] Bukti sesi review QA tersedia.
- [x] Audit konsistensi bukti KDT, retest lokal dan dokumentasi penyerahan.
- [x] Pemetaan bukti teknis untuk 8 skenario UAT (bukan UAT pengguna).
- [ ] Konfirmasi tanggal, jabatan, isi masukan dan keputusan narasumber QA.
- [ ] UAT Admin/Staff: 0/8 hasil pengguna tercatat.
- [ ] KDT manual: 7 PARTIAL, 49 NOT RUN; lengkapi jika diwajibkan, atau catat persetujuan dosen atas hasil otomatis.
- [ ] Persetujuan empat anggota dan pengguna.
- [ ] Konfirmasi CI untuk commit penyerahan. [Metadata CI 5 Desember](results/2026-12-05-verifikasi/ci-github.json): Integrity dan Non-performance sukses; Runtime database sukses, component gagal pada pemeriksaan repository. Audit lokal paket penyerahan lulus; status workflow commit baru belum tersedia.

## Review QA profesional

| Keterangan | Status |
|---|---|
| Narasumber yang disampaikan kelompok | Heri Setiawan |
| Bukti | Rekaman rapat daring, video 28 menit 03,72 detik |
| Materi yang terlihat | Repository, login, test case, test plan dan spreadsheet |
| Hasil validasi | Jawaban, rekomendasi dan keputusan belum diverifikasi |

[Laporan sesi dan screenshot](interview/qa-interview-evidence-2026-12-08.md) · [Form validasi](interview/qa-validation-template.md) · [Persetujuan akhir](docs/final-approval.md).

## Anggota dan fokus review

| Nama | NIM | Fokus yang diusulkan |
|---|---|---|
| Abdul Kholik | 231011400097 | Regresi kode, retest temuan dan GitHub Actions |
| Ahmad Reza | 231011403385 | Login, hak akses dan tampilan |
| Akbar Rusmanto | 231011401424 | Database, stok, permintaan dan transaksi E2E |
| Adjie Febrianto | 231011400092 | Dokumentasi, UAT dan wawancara QA |

## Catatan ruang lingkup

Paket non-performance sebelumnya tetap tidak mencakup uji beban. Repository terbaru telah memuat laporan performance terpisah dari kelompok: PT-001 (100 request, rata-rata 249 ms) dan PT-002 (1.000 request, rata-rata 84 ms). Keduanya memakai satu virtual user; bukan simulasi 100/1.000 pengguna bersamaan. Tidak ada ambang penerimaan performa, uji stress/spike/endurance atau pengujian performance baru pada update ini.

[Materi dan cakupan](docs/nonperformance-matrix.md) · [Pemetaan kebutuhan](docs/requirements-traceability-matrix.md) · [Cara uji ulang](testing/staging/README.md) · [Register temuan](results/2026-12-05-verifikasi/register-temuan.csv) · [Riwayat](RIWAYAT.md).
