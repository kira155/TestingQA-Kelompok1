# Test Completion Report – hasil lokal 4 Desember 2026

**Cleaning Service System | Kelompok 1 | Testing & Quality Assurance, UNPAM**

Status: **Selesai untuk scope pengujian lokal; belum memenuhi kriteria final integrasi/approval.** Tidak ada pengujian atau perubahan pada website produksi. Paket jadwal 3–6 Desember dibuat pada 2 Desember; perubahan digabung dan diuji ulang pada 4 Desember. Tidak menyatakan commit 5/6 Desember telah terjadi.

## Ringkasan eksekusi terbaru

| Pemeriksaan | Metode | Jumlah | PASS | FAIL | Bukti |
|---|---|---:|---:|---:|---|
| Review source/regresi | Statis | 7 | 7 | 0 | test_source_regressions.txt |
| Review defect | Statis | 5 | 5 | 0 | test_defect_patches.txt |
| Session & hak akses | HTTP lokal, sesi dummy | 12 | 12 | 0 | test_auth_session.txt |
| Filter dan stok | PHP + SQLite fixture | 18 | 18 | 0 | test_stock_filter.txt |
| Permintaan/masuk/keluar | PHP + mock mysqli | 22 | 22 | 0 | test_action_flows.txt |
| Guard route privat | HTTP lokal tanpa DB, empat kelompok tes | 4 | 4 | 0 | test_private_routes.txt |
| Form dan validasi | Chromium offline, HTML PHP fixture | 11 | 11 | 0 | browser-results.csv dan evidence/ |
| Login, logout, registrasi | HTTP fixture | 9 | 9 | 0 | http-results.csv |
| **Total pemeriksaan** | **Bukan 88 KDT unik** | **88** | **88** | **0** | console masing-masing |
| Sintaks PHP (aplikasi + driver) | PHP lint, terpisah | 30 | 30 | 0 | php-lint.txt |
| Database asli | 12 assertion disiapkan | 0 dieksekusi | – | – | ../../testing/mysql/README.md |

KDT tetap 56 kasus manual: 7 PARTIAL, 49 NOT RUN pada lembar asli. `kdt-traceability.csv` mencakup seluruh 56 ID, dengan 46 ID memiliki kaitan bukti lokal tambahan dan 10 tanpa bukti tambahan yang cocok, tanpa mengganti status manual. Bukti khusus TC-002 yang baru merupakan screenshot offline, bukan website hosting. Nilai PASS lokal tidak membuktikan semua requirement maupun seluruh cabang. Branch/decision coverage tidak diukur (tidak ada Xdebug/coverage tool).

## Defect dan risiko tersisa

SRC-001–008: patch/migrasi sebelumnya tersedia, masih perlu pemeriksaan runtime database dan review. SRC-009–011: tiga patch paket 6 Desember diterapkan dan lulus retest lokal. SRC-012–013: temuan baru pada guard ekspor dan action session; patch diterapkan, retest lokal lulus. Semua status integrasi tetap terbuka/pending; jangan menganggap 13 bug sudah CLOSED. Catatan D-01–D-09 tetap dipertahankan, sebagian berkaitan dengan SRC.

## Kesimpulan dan batasan

Aplikasi layak dilanjutkan ke staging untuk pengujian manual, belum direkomendasikan sebagai release final produksi. MariaDB/MySQL, mysqli, konkurensi, persistensi, laporan ekspor dengan data asli, E2E, validasi QA profesional dan persetujuan anggota belum tersedia/terverifikasi. Chromium tidak dapat melakukan navigasi live lokal pada lingkungan ini; digunakan pemeriksaan DOM offline terpisah. Acuan ISO/IEC/IEEE 29119-5:2024 yang tersedia pada repository merujuk preview terbatas; tidak ada klaim sertifikasi atau conformance penuh. Tidak dilakukan verifikasi referensi jurnal tambahan.

## Kriteria persetujuan

- Jalankan database test pada DB kosong, cek GitHub Actions; lanjutkan semua langkah KDT pada staging.
- Selesaikan retest integrasi setiap defect, catat risiko yang masih diterima.
- Isi wawancara dan validasi narasumber sebenarnya; minta tiap anggota mengonfirmasi catatan kontribusi.
- Reviewer kelompok: belum ditandatangani. Keputusan release: PENDING.
