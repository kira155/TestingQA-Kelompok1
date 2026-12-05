# Audit materi pertemuan 1–16 — 5 Desember 2026
Acuan pendekatan KDT: ISO/IEC/IEEE 29119-5:2024. Materi kuliah merupakan dasar daftar topik, bukan bukti semua teknik wajib untuk UAS.

| Pertemuan | Topik | Bukti / status aktual | Sisa |
|---:|---|---|---|
| 1 | Pengantar QA | Test plan, scope, kebutuhan | Review kelompok |
| 2 | Tahapan QA | Plan, monitoring, report | Approval |
| 3 | White Box | Review source; unit helper 3/3 jalur basis, 4/4 outcome keputusan | Xdebug seluruh file teramati, path/condition/loop/data flow lebih luas |
| 4 | Black & Gray Box | DOM, HTTP, SQLite, cross-check stok/DB | Browser staging |
| 5 | Unit Testing | 9 unit PASS; component suite terpisah | Perluasan unit untuk modul lain |
| 6 | Integration | 23 PASS pada CI #6 | CI patch terbaru |
| 7 | Functional & Non-functional | Functional regression, security, kompatibilitas Chromium | Usability pengguna; browser lain |
| 8 | System | E2E HTTP #6, rollback fixture | E2E browser DB asli, restart/restore |
| 9 | UAT | 8 skenario dan berita acara siap | Pelaksanaan oleh Admin/Staff |
| 10 | Automation | 21 KDT/81 langkah lulus, runner CI | 35 KDT lainnya belum dijalankan otomatis |
| 11 | Regression | 74 component PASS, 9 login HTTP, 26 API/security | Retest staging |
| 12 | API | 9 kontrak HTTP PASS; Postman GET contoh | Verifikasi endpoint lain di DB asli |
| 13 | Performance | Dikecualikan atas permintaan | Tidak dikerjakan |
| 14 | Security | 17 HTTP + 1 DOM PASS; 2 temuan terdokumentasi | Review deployment/DB asli, pemindaian staging berizin |
| 15 | Bug & quality | 17 SRC, status retest lokal dan risiko | Penutupan defect dengan bukti dan review |
| 16 | Dokumentasi | README, hasil, traceability, laporan terbaru | Validasi QA dan approval asli |

Dokumen metode: [unit](../testing/unit/README.md), [White Box](../testing/coverage/unit-white-box.md), [Gray Box/system](../testing/gray-box/README.md), [API](../testing/api/README.md), [security](../testing/security/README.md), [KDT](../testing/kdt/README.md), [compatibility](../testing/compatibility/README.md), [UAT](../testing/uat/README.md). [Laporan hasil](../results/2026-12-05-nonperformance/report.md).
