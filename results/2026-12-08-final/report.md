# Laporan finalisasi teknis — 8 Desember 2026

## Kesimpulan
Dokumentasi dan bukti teknis siap untuk diajukan dalam evaluasi akhir perkuliahan. Rekomendasi review dokumen: layak masuk tahap penerimaan pada staging; belum merupakan persetujuan rilis atau UAT. Lihat [ringkasan penyerahan akhir](../../docs/penyerahan-akhir.md). Tidak ada perubahan kode aplikasi pada paket finalisasi ini. Hasil pengujian performance yang sudah ada dipertahankan; tidak ada uji beban tambahan.

## Retest lokal 8 Desember
| Suite | PASS | FAIL | Lingkungan |
|---|---:|---:|---|
| Komponen (7 script) | 74 | 0 | PHP CLI, mock/SQLite dan pemeriksaan statis |
| Unit | 13 | 0 | PHP CLI |
| HTTP/API | 9 | 0 | Server uji lokal, fixture |
| Security HTTP | 17 | 0 | Server uji lokal, fixture |
| Jalur CSRF | 6 | 0 | PHP lokal |
| Recovery PHP | 6 | 0 | Restart server uji dan sesi fixture |
| PHP lint | 37 | 0 | File PHP di cleaning/ dan testing/ |

[Console retest](retest-console.txt) · [Lint](php-lint.txt) · [API dan keamanan](api/results.csv) · [Fingerprint source](source-sha256.txt). Suite tumpang tindih sehingga tidak dijumlahkan sebagai kasus unik.

## Verifikasi bukti historis 5 Desember
Audit CSV membandingkan ID, urutan, keyword, parameter, actual result, status dan keberadaan referensi bukti untuk **56 kasus dan 308 langkah pada masing-masing tiga browser**. Semuanya cocok. Ini audit bukti, bukan eksekusi browser baru.
- [Audit evidence](evidence-audit.txt), [indeks 56 kasus](kdt-final-index.csv).
- MariaDB 12/12 + integrasi 14/14, 4 alur E2E, coverage line 706/972, blok dasar 284/466, edge 295/646 pada 17 file teramati: [bukti teknis 5 Desember](../2026-12-05-verifikasi/report.md).
- Performance JMeter 2 skenario GET login, satu virtual user, error 0% tercatat: [laporan performance](../../docs/performance-testing-report.md). Bukan bukti kapasitas concurrent-user.

## Penerimaan dan risiko sisa
| Item | Status aktual | Tindakan |
|---|---|---|
| KDT otomatis | 56/56 per browser (bukti 5 Des) | Terverifikasi konsistensi |
| KDT manual | 7 PARTIAL, 49 NOT RUN | Eksekusi atau keputusan dosen atas penggantian otomatis |
| UAT | 0/8 oleh pengguna; 8/8 ada pemetaan bukti teknis terkait | Admin/Staff mengisi actual, bukti, keputusan |
| QA profesional | Rekaman tersedia, ucapan dan persetujuan belum terverifikasi | Reviewer mengonfirmasi identitas, masukan, keputusan |
| Defect | 19 temuan aplikasi + 1 kendala QA terdokumentasi, bukti retest tersedia | Verifikasi target dan keputusan closure |
| CI commit terbaru | Belum diverifikasi | Push dan periksa tiga workflow |
| Approval | Belum ada konfirmasi anggota/pengguna | Catat keputusan masing-masing |

[Persiapan UAT](uat-technical-readiness.csv) · [Review defect](defect-closure-review.csv) · [Form konfirmasi terpadu](../../docs/konfirmasi-final.md).

Tidak tersedia MariaDB/mysqli atau Xdebug di runtime 8 Desember; hasil integrasi dan coverage tetap berasal dari bukti sebelumnya. Tidak ada transkrip audio yang dapat diperiksa secara akurat. Acuan rancangan KDT tetap ISO/IEC/IEEE 29119-5:2024 (preview terbatas), tanpa klaim full/tailored conformance.
