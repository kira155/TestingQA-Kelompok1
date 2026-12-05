# Kebutuhan dan bukti pengujian

Kebutuhan dirangkum dari fitur aplikasi pada proyek. Bukti di bawah berasal dari pengujian teknis 5 Desember 2026. Penilaian pengguna dicatat tersendiri pada UAT.

| ID | Kebutuhan | Prioritas | Pengujian terkait |
|---|---|---|---|
| RQ-01 | Login hanya dengan kredensial valid dan session aktif | High | TC-003–007, E2E-004 |
| RQ-02 | Staff/admin hanya dapat membuka halaman sesuai role | Critical | FU-001, FU-002, REG-006 |
| RQ-03 | Daftar stok konsisten dengan ledger transaksi | Critical | FU-006, FU-007, LED-01 |
| RQ-04 | Permintaan barang mencatat qty dan request ID yang benar | High | FU-005, INT-03, SRC-015 |
| RQ-05 | Barang masuk menambah stok dan tidak melampaui request | Critical | E2E-001, INT-04, INT-05 |
| RQ-06 | Barang keluar menolak stok kurang dan memperbarui saldo | Critical | E2E-002, FU-004, INT-06 |
| RQ-07 | Registrasi tidak bisa menjadi admin melalui POST langsung | Critical | REG-005, REG-006 |
| RQ-08 | Perubahan master barang tidak merusak transaksi historis | Critical | HIS-01, HIS-02, DB-08 |
| RQ-09 | Laporan barang menampilkan agregasi masuk/keluar tanpa duplikasi | High | E2E-003, LED-01 |
| RQ-10 | Semua form perubahan data hanya menerima request sah dari session pengguna | Critical | SEC-05–09, CSRF, FU-001 |

[Bukti per kasus](../results/2026-12-05-verifikasi/chromium/kasus.csv) · [Integrasi](../results/2026-12-05-verifikasi/integrasi/integration-results.csv) · [Review master dan histori](../results/2026-12-05-verifikasi/review-sesudah/hasil.json) · [Kontrak HTTP](../results/2026-12-05-verifikasi/api/results.csv).
