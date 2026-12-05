# Gray Box, system dan recovery testing

Untuk hasil versi terbaru, lihat [verifikasi lokal](../../results/2026-12-05-verifikasi/report.md).
Penguji mengetahui aturan schema, query dan saldo, kemudian memeriksa hasil antarmuka/HTTP. Pemetaan berikut merujuk bukti aktual, bukan tambahan PASS baru.

| ID | Input / tindakan | Cross-check / hasil | Evidence |
|---|---|---|---|
| GB-01 | Stok awal 5, masuk 5, keluar 6 | Cache dummy 99 diabaikan; saldo UI 4 dari riwayat SQL | ST-R11 |
| GB-02 | Kategori/status stok | Kartu mobile dan tabel berisi baris sama | ST-R14 |
| GB-03 | 65 permintaan termasuk penerimaan lama | Ringkasan query global 64 pending dan 129 sisa | test_pending_summary.py |
| GB-04 | Simulasi gagal insert transaksi masuk/keluar | rollback; saldo 10 tetap | test_4_07, test_5_07 |
| GB-05 | Penerimaan sebagian | DB asli CI #6: stok 13, sisa 2, Partial | INT-04 |
| GB-06 | Penerimaan lengkap | DB asli CI #6: stok 15, sisa 0, Complete | E2E-001 |
| GB-07 | Dua transaksi bersamaan | DB asli CI #6: hanya satu tercatat, sisa 1 | FU-004 |
| GB-08 | Laporan bulanan | DB asli CI #6: halaman dan ekspor sama | E2E-003 |

Bukti lokal terbaru: [component console](../../results/2026-12-05-nonperformance/component-console.txt). Bukti versi sebelum patch: [CI #6](../../results/2026-12-04-ci/report.md). System/E2E otomatis telah dijalankan pada versi lama; E2E browser dengan database asli terbaru dan recovery setelah restart/restore backup belum dibuktikan. Tidak melakukan scalability atau load test sesuai pengecualian performance.
