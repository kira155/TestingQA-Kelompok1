# Test Completion Report – Finalisasi & Validasi

**Cleaning Service System | Kelompok 1 | UNPAM**  
Tanggal pengujian: 4 Desember 2026. Basis: ZIP `TestingQA-Kelompok1-main (7)` ditambah patch README/merge 4 Desember. Status: **laporan akhir sementara, PENDING integrasi dan persetujuan**.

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
| Database asli | 0 | 0 | 12 assertion BLOCKED (mysqli tidak tersedia) |
| Integrasi HTTP asli | 0 | 0 | 11 pemeriksaan belum dieksekusi (BLOCKED) |

Bukti: [local retest](local-retest.txt), [browser](browser-console.txt), [HTTP](http-console.txt), [lint](php-lint.txt), [DB](database-console.txt), [integrasi](integration-blocked.txt), [integritas](integrity.txt). 88 pemeriksaan ini merupakan pengulangan suite sebelumnya, bukan tambahan 88 kasus.

## 3. Database dan integrasi

Schema dan runner DB diperiksa; penambahan runner HTTP memeriksa login dua staff, akses admin, persistensi permintaan, penerimaan 3+2, penolakan kelebihan, stok keluar, dua upaya keluar paralel, laporan bulanan dan ekspor, logout. Runner memakai DB `cleaning_qa_test` kosong dan dua server PHP loopback. 11 pemeriksaan adalah rancangan runner; belum terverifikasi runtime. Dua request paralel tidak membuktikan semua kemungkinan race condition. Ekspor HTML `.xls` diperiksa sebagai HTML dan attachment, bukan file workbook Excel native. Instalasi MariaDB tidak berhasil karena DNS/jaringan dibatasi; ekstensi mysqli tidak tersedia. Workflow CI disiapkan namun belum dijalankan di GitHub. [Panduan](../../testing/mysql/README.md).

## 4. Manual KDT

Status lembar asli: 7 PARTIAL, 49 NOT RUN, 0 PASS/FAIL manual lengkap. Seluruh 56 kasus dan 308 langkah tercantum pada preview prosedur dan lembar kerja. Pencatat interaktif menyimpan hasil operator dan bukti; tidak mengeksekusi klik atau menyatakan PASS otomatis. 46 kasus memiliki pemetaan bukti lokal historis. Pengujian branch coverage belum diukur. [Panduan manual](../../docs/manual-kdt-runbook.md).

## 5. Defect, penyimpangan dan risiko

13 laporan SRC tersedia. SRC-009–013 telah mendapat patch dan retest lokal; SRC-001–008 masih perlu validasi integrasi. Tidak ada penutupan resmi baru. Review sumber menemukan potensi validasi ID barang pada permintaan (harga fallback 0 dan schema tanpa FK permintaan); perlu skenario runtime tambahan sebelum disimpulkan. Risiko residual: integritas transaksi DB, konkurensi, role aktual, file laporan, deployment hosting dan bukti manual. Tidak dilakukan transaksi pada produksi.

## 6. QA professional validation

Paket review internal dan pertanyaan wawancara tersedia. Belum ada jawaban, nama narasumber, persetujuan publikasi atau validasi profesional yang diterima. [Paket review](../../interview/qa-review-package.md).

## 7. Kesimpulan dan approval

Pengujian lokal ulang lulus pada scope terbatas. Rekomendasi: lanjutkan staging, jalankan workflow database, selesaikan KDT manual dan review defect. Tidak cukup bukti untuk menyatakan aplikasi siap release produksi atau seluruh tugas selesai. Laporan disusun dan siap direview; [lembar approval](../../docs/final-approval.md) menunggu persetujuan asli anggota dan reviewer. Tidak mengklaim kontribusi anggota yang belum dikonfirmasi.
