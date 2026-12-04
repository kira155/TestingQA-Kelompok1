# Test Completion Report – Finalisasi & Validasi

**Cleaning Service System | Kelompok 1 | UNPAM**  
Tanggal pengujian: 4 Desember 2026. Basis: ZIP `TestingQA-Kelompok1-main (7)` ditambah patch README/merge 4 Desember. Status: **laporan akhir sementara, CI lulus, PENDING manual dan persetujuan**.

## 1. Tujuan dan scope

Memverifikasi ulang fungsi aplikasi pengelolaan stok, hak akses, permintaan, penerimaan/pengeluaran, dan dokumentasi. Test basis: test plan, 56 KDT, 308 langkah, 25 keyword, source code PHP dan schema SQL. Acuan ISO/IEC/IEEE 29119-5:2024 digunakan sebagaimana dokumentasi proyek; tidak mengklaim sertifikasi atau kesesuaian standar penuh.

## 2. Hasil aktual terbaru

| Area | PASS | FAIL | Catatan |
|---|---:|---:|---|
| Action permintaan/masuk/keluar | 22 | 0 | Mock mysqli |
| Auth/session | 12 | 0 | Sesi dummy |
| Defect patch review | 5 | 0 | Statis |
| Private routes | 4 | 0 | HTTP lokal |
| Source regressions | 7 | 0 | Statis |
| Stock/filter | 18 | 0 | SQLite fixture |
| Browser form | 11 | 0 | Chromium offline |
| Login/registrasi HTTP | 9 | 0 | Dummy DB |
| **Total retest lokal** | **88** | **0** | Bukan 88 KDT unik |
| PHP lint | 32 | 0 | 30 file cleaning + 2 runner database |
| Database MariaDB CI | 12 | 0 | Workflow #6 |
| Integrasi HTTP CI | 11 | 0 | Workflow #6; 4 assertion E2E |

Bukti: [local retest](local-retest.txt), [browser](browser-console.txt), [HTTP](http-console.txt), [lint](php-lint.txt), [DB CI](../2026-12-04-ci/database-console.txt), [integrasi CI](../2026-12-04-ci/integration-console.txt), [integritas](integrity.txt). 88 pemeriksaan ini merupakan pengulangan suite sebelumnya, bukan tambahan 88 kasus.

## 3. Database dan integrasi

Workflow [#6](https://github.com/kira155/TestingQA-Kelompok1/actions/runs/47368928072) menghasilkan 12/12 assertion database dan 11/11 pemeriksaan integrasi HTTP lulus. Bukti asli tersimpan pada [laporan CI](../2026-12-04-ci/report.md). Kegagalan lingkungan lokal (mysqli tidak tersedia) dipertahankan sebagai riwayat, bukan status terbaru. Runner memeriksa login Staff, HTTP 403, persistensi permintaan, penerimaan parsial, penolakan kelebihan, stok keluar, dua request paralel, laporan dan logout. Dua request paralel tidak membuktikan semua kemungkinan race condition. Ekspor HTML `.xls` diperiksa sebagai HTML dan attachment, bukan file workbook Excel native.


## 4. Manual KDT

Status lembar asli: 7 PARTIAL, 49 NOT RUN, 0 PASS/FAIL manual lengkap. Seluruh 56 kasus dan 308 langkah tercantum pada preview prosedur dan lembar kerja. Pencatat interaktif menyimpan hasil operator dan bukti; tidak mengeksekusi klik atau menyatakan PASS otomatis. 46 kasus memiliki pemetaan bukti lokal historis; 15 kasus memiliki [bukti CI terkait](../2026-12-04-ci/kdt-ci-traceability.csv). Ini tidak mengubah status manual. Pengujian branch coverage belum diukur. [Panduan manual](../../docs/manual-kdt-runbook.md).

## 5. Defect, penyimpangan dan risiko

13 laporan SRC tersedia. SRC-009–013 telah mendapat patch dan retest lokal; SRC-004 dan SRC-005 mendapat bukti CI pada query REQ dan trigger schema; cakupan retest aplikasi penuh dan migrasi produksi belum diverifikasi. [Review defect](../2026-12-04-ci/defect-ci-review.md). Tidak ada penutupan resmi baru. Review sumber menemukan potensi validasi ID barang pada permintaan (harga fallback 0 dan schema tanpa FK permintaan); perlu skenario runtime tambahan sebelum disimpulkan. Risiko residual: integritas transaksi DB, konkurensi, role aktual, file laporan, deployment hosting dan bukti manual. Tidak dilakukan transaksi pada produksi.

## 6. QA professional validation

Paket review internal dan pertanyaan wawancara tersedia. Belum ada jawaban, nama narasumber, persetujuan publikasi atau validasi profesional yang diterima. [Paket review](../../interview/qa-review-package.md).

## 7. Kesimpulan dan approval

Pengujian lokal dan CI database/integrasi lulus pada scope yang diuji. Rekomendasi: selesaikan KDT manual pada staging, review defect dan persetujuan. Tidak cukup bukti untuk menyatakan aplikasi siap release produksi atau seluruh tugas selesai. Laporan disusun dan siap direview; [lembar approval](../../docs/final-approval.md) menunggu persetujuan asli anggota dan reviewer. Tidak mengklaim kontribusi anggota yang belum dikonfirmasi.
