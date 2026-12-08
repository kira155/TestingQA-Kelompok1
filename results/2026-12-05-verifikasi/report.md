# Laporan teknis pengujian — 5 Desember 2026

Aplikasi yang diuji adalah Cleaning Service System pada ZIP proyek Kelompok 1. Seluruh transaksi praktikum memakai MariaDB lokal. Data utama mencakup barang dengan stok 0, 2, 4, 5, 10 dan 35 unit. Setiap mesin browser menggunakan basis data terpisah.

| Pengujian | Hasil | Bukti |
|---|---|---|
| Chromium 156.0.8078.79 | 56/56 kasus, 308/308 langkah | [Kasus](chromium/kasus.csv), [langkah](chromium/langkah.csv), [bukti](chromium/bukti/) |
| Firefox 153.0 | 56/56 kasus, 308/308 langkah | [Kasus](firefox/kasus.csv), [langkah](firefox/langkah.csv) |
| WebKit 26.5 | 56/56 kasus, 308/308 langkah | [Kasus](webkit/kasus.csv), [langkah](webkit/langkah.csv) |
| Unit | 9/9 stok dan token, 4/4 peran | [Stok dan token](unit.txt), [peran](unit-peran.jsonl) |
| Komponen | 80/80 lulus | [Output unittest](component.txt) |
| MariaDB dan integrasi | 12/12 dan 14/14 lulus | [Database](database.txt), [hasil per pemeriksaan](integrasi/integration-results.csv) |
| Kontrak HTTP, keamanan dan login | 9/9 kontrak, 17/17 keamanan HTTP, 1/1 DOM, 9/9 login | [Kontrak dan keamanan HTTP](api/results.csv), [DOM](dom/summary.json), [login](login/http-results.csv) |
| Jalur CSRF | 6/6 lulus | [Jalur](csrf.json) |
| Pemulihan | 6/6 pemeriksaan restart PHP, 3/3 untuk restart MariaDB, restore serta rollback | [Server PHP](restart-php.json), [MariaDB](pemulihan/hasil.json) |
| Review tambahan | 6/8 sebelum perbaikan dan 8/8 sesudahnya | [Sebelum](review-sebelum/hasil.json), [sesudah](review-sesudah/hasil.json) |
| Sintaks PHP | 37/37 file | [Lint](php-lint.txt) |

**Penghitungan.** 56 merupakan jumlah kasus unik. Pengujian yang sama berjalan pada tiga mesin. Di setiap putaran, REG-010 benar-benar mengulang TC-001–030. Folder ulang-tc menyimpan pelaksanaan tersebut. Hasil login, keamanan, komponen dan integrasi dapat menguji bagian yang sama.

**Perkembangan.** Paket awal mencatat 21 kasus otomatis lulus. Retest fixture berikutnya mencatat 38 lulus, 4 parsial dan 14 belum dijalankan. Retest dalam folder ini memakai aplikasi PHP dengan MariaDB nyata dan 56 kasus terverifikasi. [Laporan fixture](../2026-12-05-finalization/report.md).

**White Box.** Pada 28 sampel yang mencakup 17 file aplikasi, Xdebug mencatat 706/972 baris, 284/466 blok dasar dan 295/646 lintasan keluar terlewati. Statistik dihitung pada file yang teramati. [Rincian per file](coverage.json) dan [rekaman mentah](coverage-raw.zip).

**Temuan lapangan uji.** Dalam dua permintaan keluar yang berlangsung bersamaan, hanya satu transaksi 4 dari stok 5 tersimpan. Untuk 66 permintaan, dua halaman dan DB sama-sama menunjukkan 64 permintaan pending dengan 129 unit tersisa. Ekspor melalui tombol di browser menyamai kelima kolom kuantitas pada 11 baris laporan yang tampil. File .xls tersebut juga dibuka melalui LibreOffice Calc. [Kelima kuantitas dari 11 barang](chromium/ekspor-dibuka-di-calc.csv) tetap sama. [Register temuan](register-temuan.csv).

**Jejak versi.** Pada commit sumber cc5a2ff, job database dari runtime #12 sukses dan job komponen gagal. Dua workflow lain yang diperiksa berhasil. Pada salinan ZIP terdapat konflik merge di driver PHP dan changelog. Konflik sudah diperbaiki dan tes komponen telah dijalankan lokal. Perbaikan ini belum memiliki run baru di GitHub. [Metadata GitHub yang diperiksa](ci-github.json).

**Penerimaan.** Tersedia 8 skenario UAT. Belum ada hasil pengguna Admin/Staff, jawaban wawancara profesional atau persetujuan empat anggota yang terverifikasi. Bukti KDT manual terakhir mencatat 7 parsial dan 49 belum dijalankan. [Form UAT](../../testing/uat/README.md) dan [lembar review](../../docs/final-approval.md).

## Pembaruan status — 8 Desember 2026
Bukti sesi review dengan Heri Setiawan diterima. Lihat [dokumentasi sesi](../../interview/qa-interview-evidence-2026-12-08.md) dan [pembaruan validasi](../2026-12-08/report.md). Paragraf penerimaan di atas adalah status pada tanggal pengujian; keputusan reviewer, UAT dan persetujuan anggota tetap belum dikonfirmasi.
