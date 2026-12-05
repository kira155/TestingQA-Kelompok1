# Retest lanjutan — 5 Desember 2026
Kelompok 1 — Cleaning Service System. Acuan pendekatan: ISO/IEC/IEEE 29119-5:2024 (KDT); bukan klaim sertifikasi/kepatuhan penuh.

## Eksekusi
Basis: repository versi 9 + paket NonPerformance tanggal 5 Desember. Source aplikasi tidak diubah oleh paket ini. Seluruh hasil berikut lokal, dengan data dummy.

| Suite | PASS | PARTIAL | NOT RUN | Langkah PASS |
|---|---:|---:|---:|---:|
| KDT DOM sebelumnya | 21 | 0 | — | 81 |
| KDT stok PHP/SQLite | 7 | 0 | — | 48 |
| KDT HTTP autentikasi | 6 | 0 | — | 29 |
| KDT layout | 4 | 4 | — | 41 |
| Gabungan 56 kasus | 38 | 4 | 14 | 199/308 |

Tidak ada FAIL pada hasil akhir suite KDT yang dijalankan. 8 langkah PARTIAL, 101 NOT RUN. Perbedaan mekanisme: stok menggunakan form/link asli tetapi navigasi diintersep untuk menjalankan query SQLite melalui PHP; HTTP menggunakan session dummy dan bukti respons teks, bukan screenshot; layout offline dengan CDN diblokir. Kasus dengan navigasi/visual/login yang tidak diverifikasi sepenuhnya ditandai PARTIAL. Status manual historis tidak diubah. Eksekusi fixture tidak membuktikan data hosting. Bukti historis integrasi CI #6 tetap berlaku pada versi saat itu; tidak disalin menjadi PASS KDT.

Percobaan awal stok diblokir kebijakan navigasi browser lokal; adapter diganti dengan intersepsi form. Intersepsi submit diperbaiki agar auto-submit kategori tidak menyebabkan navigasi eksternal. Pada layout, locator tabel Barang Masuk diperketat ke dua tabel yang dimaksud. Hasil rerun final tersedia. Tidak ada perubahan source produksi untuk memaksa hasil lulus.

## Tambahan White Box dan recovery
- 6/6 CSRF path tests PASS. Empat jalur basis guard CSRF, bukan coverage aplikasi penuh.
- 6/6 recovery PASS: login, akses, server dihentikan, server restart dengan session persisten, logout, login ulang. Bukan load/endurance/performance, bukan database disaster recovery.
- Firefox/WebKit dan pengukuran Xdebug pada database CI masih menunggu eksekusi workflow; MariaDB/mysqli tidak tersedia lokal.

## Bukti dan status akhir
- [KDT kasus](combined/cases.csv), [langkah](combined/steps.csv), [ringkasan](combined/summary.json).
- [CSRF path](csrf-paths.json), [recovery](recovery.json).
- [White Box](../../testing/coverage/unit-white-box.md).
- 14 kasus belum dieksekusi penuh: lihat rekap. 4 kasus parsial perlu langkah yang belum diverifikasi. UAT pengguna, QA profesional, approval kelompok perlu konfirmasi asli. Status Closed defect tidak dipaksakan sebelum retest pada patch terbaru. Performance Testing dikecualikan atas permintaan.
