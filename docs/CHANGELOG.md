# Catatan Perubahan

## 12 Desember 2026 — Finalisasi penyerahan

- Merapikan README menjadi ringkasan final pengujian dan dokumen penyerahan.
- Memeriksa ulang integritas repository, evidence KDT dan fingerprint source.
- Menyimpan hasil audit pada `results/2026-12-12/`.
- Tidak ada perubahan source, hasil runtime atau keputusan penerimaan.

## 8 Desember 2026 — Penyerahan teknis

- Mengaudit 56 kasus/308 langkah untuk setiap browser dan referensi bukti.
- Retest 74 komponen, 13 unit, 9 API, 17 security HTTP, 6 jalur CSRF, 6 recovery PHP dan lint 37 file.
- Menyiapkan indeks hasil, pemetaan UAT, register review defect dan form konfirmasi final.
- Menyelaraskan metode aktif dengan ISO/IEC/IEEE 29119-5:2024; audit lama dipertahankan sebagai arsip.
- Tidak ada perubahan source aplikasi maupun pengujian performance baru.

## 8 Desember 2026 — Dokumentasi review QA

- Menambahkan dokumentasi rekaman sesi bersama Heri Setiawan dan lima tangkapan layar asli.
- Memperbarui README, form review, laporan Word, dan lembar persetujuan sesuai status bukti.
- Menyelaraskan ringkasan dengan hasil 56/56 KDT per browser dan laporan JMeter yang sudah tersedia di repository.
- Masukan dan keputusan reviewer, UAT, persetujuan kelompok, dan CI pascaperbaikan belum dikonfirmasi. Tidak ada pengujian aplikasi baru atau perubahan source.

## Verifikasi lokal 5 Desember 2026

- Menyelesaikan konflik pada driver dan changelog, memperbaiki menu di 768 px serta gambar cadangan di detail barang.
- Menjalankan 56 kasus pada masing-masing dari tiga mesin browser. Bukti restart, restore, coverage dan validasi laporan ditambahkan. Lihat [hasil verifikasi](../results/2026-12-05-verifikasi/report.md).

## 5 Desember 2026

- Menguji API, security, unit dan automated KDT; 21 kasus / 81 langkah KDT lulus.
- Memperbaiki validasi input autentikasi dan DOM text sink (SRC-016/017).
- Menyesuaikan driver mock dengan prepared statement; 74 component checks lulus.
- Menambahkan CI lintas browser, dokumentasi Gray Box/White Box, UAT dan laporan akhir terbaru.
- Performance Testing tidak dikerjakan; persetujuan dan hasil CI patch masih pending.

## 4 Desember 2026

- Menguji penerimaan langsung, penerimaan sebagian, batas sisa permintaan dan rollback.
- 7 skenario komponen lokal PASS; MySQL dan browser belum diuji.
- Menambahkan catatan hasil dan memperbarui script pengujian.

## 3 Desember 2026

- Menguji tambah permintaan, validasi jumlah, hapus permintaan, csrf dan metode http.
- 8 skenario komponen lokal PASS; MySQL dan browser belum diuji.
- Menambahkan catatan hasil dan memperbarui script pengujian.

## 2 Desember 2026

- Menyiapkan hasil retest stok, pencarian dan filter untuk commit 2 Desember (dijalankan 1 Desember malam WIB).
- Menjalankan 16 skenario komponen lokal: 15 PASS dan 1 FAIL.
- Menambahkan script uji stok, console dan bug SRC-011 terkait parameter nama.
- Pengujian browser dan MySQL masih perlu dilakukan.

## 1 Desember 2026

- Menguji 11 skenario session dan hak akses secara lokal (9 PASS, 2 FAIL).
- Menambahkan script retest autentikasi dan bukti console.
- Mencatat dua temuan middleware (SRC-009 dan SRC-010).
- Login dengan database nyata masih perlu diuji.

## 30 November 2026

- Menjalankan ulang 12 pemeriksaan statis source PHP; seluruhnya lulus.
- Memeriksa sintaks 28 file PHP dan konsistensi file pengujian.
- Mengecek akses setup admin dan redirect logout melalui HTTP lokal.
- Mencatat kebutuhan retest transaksi dengan MySQL.

## 28 November 2026

- Menambahkan lima screenshot filter stok dan logout, serta tiga test case status stok. Tujuh kasus memiliki bukti sebagian.

- Mengganti acuan menjadi ISO/IEC/IEEE 29119-5:2024.
- Menyusun keyword library, 53 test case manual, langkah dan prosedur. Hasil lama dipertahankan; eksekusi ulang belum dilakukan.

- Menambahkan 9 screenshot halaman website dan catatan perbedaan stok untuk dicek ulang.

- Menambahkan hasil pemeriksaan lokal: 25 PASS dan 2 FAIL dari 27 skenario.
- Mencatat 5 temuan dari pengecekan kode PHP. Dua temuan juga muncul pada pengujian lokal.
- Memperbarui hasil pengujian ulang footer, registrasi dan navigasi.
- Menyimpan screenshot dan hasil eksekusi. Pengujian MySQL dan wawancara masih belum selesai.

## 24 November 2026

- Mengganti footer website menjadi Cleaning Stock Management.
- Membatasi registrasi publik menjadi akun Staff dan pembuatan Admin melalui terminal.
- Memperbaiki navigasi mobile, redirect dan konfigurasi koneksi database.
- Memeriksa sintaks 27 file PHP; seluruhnya lolos.
- Menambahkan 10 skenario regression testing dan script pengecekan file repository melalui GitHub Actions.
- Merapikan 37 screenshot pengujian awal.

## 23 November 2026

- Menjalankan pengujian login, stok, permintaan dan validasi transaksi dengan Playwright.
- Hasil satu sesi: 29 PASS, 0 FAIL, 1 warning. TC-001 dan TC-002 memiliki catatan PASS dari sesi terdahulu; screenshot khusus TC-002 belum ditemukan.

Source aplikasi disimpan di paket terpisah dari repository laporan QA.


## 2026-12-08 — Paket penyerahan

- Menggabungkan snapshot repository dan paket finalisasi; tidak ada perubahan source aplikasi.
- Menyediakan indeks penyerahan, review kesiapan UAT berbasis evidence, kesimpulan teknis, dan pesan konfirmasi.
- Menjalankan audit konsistensi repository dan bukti KDT, serta mencocokkan fingerprint source.
- Mempertahankan status penerimaan yang belum dikonfirmasi.
