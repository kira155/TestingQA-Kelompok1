# Checklist finalisasi repository — 4 Desember 2026

| Tahap | Status |
|---|---|
| Test plan, KDT 56/308/25, evidence | Tersedia |
| Retest patch lokal | 102 PASS; 34 PHP lint PASS |
| CI MariaDB/integrasi #6 | 23 PASS (versi sebelum patch) |
| SRC-014/015 | Patch dan retest lokal; CI baru pending |
| REG-008/FU-009/SRC-015 | Runner integrasi siap |
| Xdebug branch/edge coverage | Pengukuran disiapkan; hasil pending |
| Manual KDT | 7 PARTIAL, 49 NOT RUN; 55/56 memiliki bukti terkait |
| QA eksternal, anggota | Pending review/approval |

Lihat [laporan terbaru](../results/2026-12-04-hardening/report.md). Upload file patch ke repository dengan .git tetap utuh, review diff, commit dan push. Buka Actions → QA runtime checks. Unduh artifact qa-database-integration-evidence dan verifikasi 12 DB + 14 integrasi serta coverage-summary.json; jika ada error jangan tandai PASS. Jangan deploy fixture ke produksi.
