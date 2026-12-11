# Cleaning Service System — Testing & Quality Assurance

Kelompok 1 · Teknik Informatika · Universitas Pamulang  
**Status: pengujian teknis terdokumentasi; penerimaan pengguna masih menunggu UAT.**  
**Review repository terakhir: 12 Desember 2026.**

Repository ini berisi aplikasi latihan Cleaning Stock, test case, script pengujian, bukti historis, laporan, dan panduan penyerahan. Paket telah ditinjau terhadap 16 PDF materi Testing dan QA yang diberikan bersama repository.

> **Penting:** PASS pada hasil historis bukan berarti seluruh pengujian diulang pada 12 Desember. UAT oleh Admin/Staff masih 0/8. KDT manual masih 7 PARTIAL dan 49 NOT RUN. Jangan mengubah status tersebut tanpa eksekusi dan bukti nyata.

## Mulai dari sini

1. [Peta kesesuaian dengan 16 pertemuan](docs/nonperformance-matrix.md)
2. [Test Plan](docs/test-plan.md)
3. [Panduan pelaksanaan UAT](testing/uat/panduan-pelaksanaan.md)
4. [Laporan review lokal 12 Desember](results/2026-12-12-review/report.md)
5. [Ringkasan penyerahan akhir](docs/penyerahan-akhir.md)
6. [Panduan update GitHub](docs/github-upload-guide.md)

## Ringkasan hasil yang tersedia

| Pengujian | Hasil | Batas interpretasi |
|---|---|---|
| KDT otomatis lintas browser | 56/56 kasus dan 308/308 langkah pada Chromium, Firefox, WebKit (5 Desember) | Bukti historis; audit konsistensi 12 Desember bukan eksekusi browser baru. |
| Script komponen lokal | 74 pemeriksaan lulus (12 Desember) | Menggunakan PHP CLI, mock/fixture, SQLite, dan pemeriksaan source; bukan seluruhnya database produksi. |
| Unit | 13/13 lulus (12 Desember) | 9 pemeriksaan status stok/CSRF dan 4 pemeriksaan role. |
| HTTP contract + security | 26/26 lulus (12 Desember) | Endpoint PHP lokal dengan fixture; bukan REST JSON API penuh atau penetration test. |
| Jalur CSRF | 6/6 lulus (12 Desember) | Guard CSRF lokal. |
| Recovery | 6/6 lulus (12 Desember) | Simulasi server dan session lokal. |
| PHP lint | 37/37 file lulus (12 Desember) | Pemeriksaan sintaks, bukan uji fungsi. |
| Database & integrasi MariaDB | 12/12 database + 14/14 integrasi (bukti historis 5 Desember) | Tidak dijalankan ulang pada review lokal 12 Desember. |
| White Box / Xdebug | Line 72,63%; basic block 60,94%; edge 45,67% pada 17 file teramati (bukti 5 Desember) | Tidak mewakili seluruh source aplikasi. |
| Performance JMeter | 100 dan 1.000 GET request, satu virtual user, 0% error tercatat | Uji terbatas satu endpoint; bukan 100/1.000 pengguna bersamaan. |
| UAT pengguna | 0/8 hasil pengguna | Belum dilaksanakan; lihat runbook UAT. |

Hasil review 12 Desember dan file console tersedia di [results/2026-12-12-review](results/2026-12-12-review/).

## Status penyelesaian

- [x] Test Plan, 30 test case fungsional, 56 KDT, 308 langkah dan 25 keyword.
- [x] Black Box, Gray Box, White Box terbatas, Unit, Integration dan System Testing terdokumentasi.
- [x] Automation, Regression, HTTP contract, Security, Recovery dan laporan Performance terbatas tersedia.
- [x] Register temuan, laporan Word, rekap Excel dan bukti historis tersedia.
- [x] Review konsistensi repository dan bukti historis dijalankan ulang 12 Desember.
- [ ] UAT Admin/Staff: 0/8; perlu pengguna nyata mengisi hasil, tanggal dan bukti.
- [ ] KDT manual: 7 PARTIAL, 49 NOT RUN; lakukan jika diminta dosen atau minta persetujuan tertulis untuk menerima bukti otomatis.
- [ ] Konfirmasi reviewer QA, persetujuan anggota, dan persetujuan pengguna.
- [ ] Push commit baru dan periksa seluruh workflow GitHub Actions.

## Pemetaan anggota

| Nama | NIM | Fokus yang diusulkan |
|---|---|---|
| Abdul Kholik | 231011400097 | Regresi kode, retest temuan dan GitHub Actions |
| Ahmad Reza | 231011403385 | Login, hak akses dan tampilan |
| Akbar Rusmanto | 231011401424 | Database, stok, permintaan dan transaksi E2E |
| Adjie Febrianto | 231011400092 | Dokumentasi, UAT dan wawancara QA |

## Ruang lingkup dan batas klaim

- Aplikasi memakai endpoint PHP form-urlencoded, HTML, redirect dan session cookie. Pengujian API di repository lebih tepat disebut **HTTP contract testing**, bukan klaim REST JSON API lengkap.
- Performance testing yang tersedia hanya dua skenario JMeter pada halaman login menggunakan satu virtual user. Belum ada stress, spike, endurance, volume, atau concurrent-user test.
- Security testing bersifat defensif dan terbatas pada aplikasi sendiri di localhost/fixture. Bukan pentest hosting.
- UAT hanya dapat dinyatakan selesai setelah Admin/Staff yang mewakili pengguna menjalankan skenario dan mengisi hasil serta keputusan.
- Acuan KDT ISO/IEC/IEEE 29119-5:2024 digunakan sebagai referensi desain terbatas; repository tidak mengklaim full/tailored conformance.

## Perintah verifikasi cepat

Jalankan dari root repository:

```bash
python scripts/verify_repository.py
python scripts/verify_final_evidence.py
```

Kedua perintah mengaudit konsistensi file dan bukti historis, bukan menjalankan ulang browser, database, atau UAT. Untuk langkah runtime lihat [panduan staging](testing/staging/README.md).
