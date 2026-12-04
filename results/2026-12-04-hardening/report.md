# Finalisasi teknis – 4 Desember 2026

Basis: `TestingQA-Kelompok1-main (8).zip`; perbaikan SRC-014 dan SRC-015. Laporan ini menggantikan ringkasan terbaru, bukan menghapus bukti historis.

| Pemeriksaan ulang lokal | PASS | FAIL |
|---|---:|---:|
| Action request/incoming/outgoing (mock mysqli) | 25 | 0 |
| Session/auth | 12 | 0 |
| Defect patch review | 5 | 0 |
| Query ringkasan pending (SQLite) | 3 | 0 |
| Private routes | 4 | 0 |
| Source regression | 7 | 0 |
| Stock filter (SQLite) | 18 | 0 |
| Browser offline | 11 | 0 |
| HTTP login fixture | 9 | 0 |
| Browser gap retest | 8 | 0 |
| **Total lokal** | **102** | **0** |

Bukti: `component-console.txt`, `browser-console.txt`, `http-console.txt`, `gap-console.txt`, `php-lint.txt` (34 PHP lint PASS termasuk file pengujian). Screenshot dan CSV tersedia di subfolder. Scope lokal bukan eksekusi MariaDB asli atau KDT manual lengkap.

Bukti CI historis #6: 12 DB + 11 HTTP integration = 23 PASS; [workflow #6](https://github.com/kira155/TestingQA-Kelompok1/actions/runs/47368928072). Jika dijumlahkan untuk inventaris bukti, ada 125 pemeriksaan terkait (102 lokal versi patch + 23 CI versi sebelumnya); bukan 125 kasus unik dan bukan hasil integrasi versi patch.

## Perbaikan dan retest
- SRC-014: ringkasan global tidak dibatasi 60 histori, jumlah pending dan qty sisa konsisten pada query fixture 65 permintaan. Expected 64 pending / 129 qty sisa; lulus lokal. Tabel tetap maksimal 60 baris.
- SRC-015: ID/qty invalid ditolak, lookup barang parameterized, barang tak ada ditolak sebelum insert. Tiga metode test tambahan (termasuk beberapa subtest) lulus lokal.
- REG-008: runner CI memeriksa pembuatan admin CLI, hash password, duplikat, login admin, dan akses web 403. Belum ada hasil DB untuk runner tambahan.
- FU-009: runner CI membandingkan kedua halaman dengan snapshot DB berisi >60 request. Uji SQL lokal lulus; retest HTTP/MariaDB menunggu CI.
- Xdebug: workflow menyiapkan pengumpulan line/basic-block/outgoing-edge coverage pada file aplikasi yang teramati oleh integrasi. Belum ada persentase aktual; tidak mengklaim coverage seluruh repository.

## Status dan keputusan
55/56 ID KDT memiliki bukti pengujian terkait (54 sebelumnya + FU-009 query lokal); REG-008 menunggu eksekusi CI valid/duplikat. Manual tetap 7 PARTIAL / 49 NOT RUN. Runner bukan pengganti persetujuan dosen terhadap metode otomatis. Tidak ada defect ditutup tanpa review. QA profesional dan anggota belum memberikan approval. Tidak ada transaksi pada produksi. Rekomendasi: verifikasi workflow versi baru, selesaikan manual/deviasi, review QA, dan persetujuan sebelum rilis.
