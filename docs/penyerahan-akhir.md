# Ringkasan penyerahan akhir — Kelompok 1

**Cleaning Service System | Testing & Quality Assurance | 8 Desember 2026**

**Status: Technical Testing Completed — Ready for Final Review.** Status ini berarti rangkaian pengujian teknis yang dilaporkan telah dilaksanakan pada lingkungan yang dinyatakan. Bukan klaim bahwa seluruh jalur kode teruji, UAT telah disetujui, atau aplikasi telah memperoleh persetujuan rilis.

## Kesimpulan teknis

Berdasarkan hasil pengujian yang terdokumentasi, seluruh 56 kasus Keyword-Driven Testing (KDT) dan 308 langkah per browser tercatat PASS pada Chromium, Firefox, dan WebKit pada 5 Desember. Database dan integrasi tercatat 26/26 PASS. Retest lokal 8 Desember mencatat 74 pemeriksaan komponen, 13 unit, 9 API, 17 keamanan HTTP, 6 CSRF, 6 recovery PHP dan 37 pemeriksaan sintaks PASS. Suite dapat beririsan. Berdasarkan bukti tersebut, rekomendasi review dokumen adalah aplikasi layak diajukan untuk evaluasi akhir perkuliahan dan penerimaan staging; bukan persetujuan pengguna atau rilis.

## Dokumen utama untuk penilaian

| Dokumen | Lokasi |
|---|---|
| Laporan akhir Word | [Laporan_Final_QA.docx](../results/2026-12-08-final/Laporan_Final_QA.docx) |
| Rekap teknis Excel | [Rekap_QA_Kelompok_1.xlsx](../results/2026-12-05-verifikasi/Rekap_QA_Kelompok_1.xlsx) |
| Test plan | [Test plan](test-plan.md) |
| Standar dan batas klaim | [Metodologi](methodology-and-standard.md) |
| 56 kasus KDT | [Kasus](../test-cases/keyword-test-cases.csv) |
| 308 langkah KDT | [Langkah](../test-cases/keyword-steps.csv) |
| 25 keyword | [Library](../test-cases/keyword-library.csv) |
| Bukti tiga browser | [Indeks kasus](../results/2026-12-08-final/kdt-final-index.csv) |
| Hasil retest dan coverage | [Laporan teknis](../results/2026-12-08-final/report.md) |
| Register defect | [Review closure](../results/2026-12-08-final/defect-closure-review.csv) |
| Sesi review profesional | [Dokumentasi wawancara](../interview/qa-interview-evidence-2026-12-08.md) |
| Review persiapan UAT | [Pemetaan bukti](../results/2026-12-08-final/uat-technical-readiness.csv) |
| JMeter | [Laporan yang tersedia](performance-testing-report.md) |
| Persetujuan | [Form konfirmasi](konfirmasi-final.md) |

## Review internal berbasis dokumen

- KDT: seluruh 56 ID dan 308 kombinasi urutan, keyword, parameter serta rujukan evidence cocok pada setiap browser. Audit ini tidak menjalankan ulang browser.
- UAT: 7 dari 8 skenario memiliki bukti teknis terkait; satu (UAT-06, pengelolaan pengguna oleh Admin) memiliki pemetaan parsial. Status pelaksanaan oleh pengguna tetap 0/8. Kemudahan penggunaan belum dinilai oleh pengguna.
- Defect: 19 temuan aplikasi dan satu kendala QA memiliki catatan retest. Penutupan resmi mengikuti verifikasi versi target dan persetujuan pihak terkait.
- QA profesional: rekaman sesi Heri Setiawan tersedia, dengan lima cuplikan materi. Isi saran, jabatan, tanggal wawancara dan persetujuan belum terverifikasi. Tidak ada kutipan atau keputusan yang dibuat atas nama narasumber.
- Performance: dua skenario JMeter GET login dengan satu virtual user telah tercatat. Tidak ada pengujian beban tambahan atau klaim kapasitas pengguna bersamaan.

## Batas dan konfirmasi terakhir

| Item | Status saat penyerahan |
|---|---|
| KDT otomatis | 56/56 PASS per browser |
| KDT manual | 7 PARTIAL, 49 NOT RUN; perlu keputusan dosen jika diwajibkan manual |
| UAT | Hasil pengguna belum tersedia |
| QA profesional | Sesi terdokumentasi, rekomendasi dan persetujuan belum dikonfirmasi |
| Persetujuan anggota | Belum tercatat |
| CI | Snapshot 5 Desember mencatat integrity/non-performance berhasil, runtime database berhasil tetapi job component gagal pada pemeriksaan repository. Audit lokal paket ini lulus; hasil CI pada commit baru belum tersedia. |

Tidak ada hasil pengujian atau persetujuan fiktif. Acuan KDT adalah ISO/IEC/IEEE 29119-5:2024 (preview terbatas), tanpa klaim kepatuhan penuh. Rekaman asli tidak disertakan; pastikan izin publikasi screenshot wawancara.

## Cara memeriksa paket

Dari root repository jalankan `python scripts/verify_repository.py` dan `python scripts/verify_final_evidence.py`. Kedua script mengaudit konsistensi dokumen dan bukti yang tersimpan, bukan mengulang pengujian runtime. Untuk menjalankan ulang browser/MariaDB gunakan [panduan staging](../testing/staging/README.md). Setelah push, periksa tiga workflow di [GitHub Actions](https://github.com/kira155/TestingQA-Kelompok1/actions).
