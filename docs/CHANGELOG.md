# Update aktual 4 Desember 2026

- Membersihkan sisa penanda merge conflict pada script transaksi dan dua dokumen. Enam script diuji kembali: 68 PASS, 0 FAIL. README diperbarui untuk tahap finalisasi.

- Memperbaiki nama folder, menghapus duplikasi script di actions, memulihkan laporan 3 Desember dan menggabungkan paket jadwal 3–6 Desember.
- Menerapkan patch session/filter SRC-009–011; memperbaiki guard ekspor dan action (SRC-012–013).
- Menjalankan 88 pemeriksaan lokal, seluruhnya lulus; 30 file PHP lulus lint. Menyimpan screenshot offline TC-002.
- Menambahkan runner MySQL, workflow QA, laporan completion lokal dan pemetaan KDT. MySQL, E2E, wawancara dan approval tetap pending.
- Entri jadwal 5/6 Desember di bawah merupakan paket yang disiapkan 2 Desember, bukan riwayat commit yang diverifikasi.

# Catatan Perubahan

## 6 Desember 2026

- Menyiapkan perbaikan SRC-009, SRC-010 dan SRC-011.
- Menjalankan 64 pemeriksaan regresi lokal, seluruhnya PASS.
- Cek sintaks 30 file PHP tanpa error.
- Retest integrasi MySQL dan browser masih diperlukan.

## 5 Desember 2026

- Menguji pengeluaran barang, batas stok, akses hapus transaksi dan rollback.
- 7 skenario komponen lokal PASS; MySQL dan browser belum diuji.
- Menambahkan catatan hasil dan memperbarui script pengujian.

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

## 4 Desember 2026 – Paket validasi akhir
- Menjalankan ulang 88 pemeriksaan lokal dan menambahkan runner HTTP database asli (11 pemeriksaan; belum dieksekusi).
- Menambahkan pencatat manual 56 KDT, lembar 308 langkah, paket review QA, laporan dan approval pending.
- CI menyimpan artefak pengujian database dan integrasi.

## 4 Desember 2026 – Bukti CI
- Memperbaiki koneksi MariaDB CI dengan `--skip-ssl` pada loopback (commit ad39456).
- Workflow #5 dan #6 sukses; artifact #6 berisi 12 DB dan 11 integrasi PASS.
- Menambahkan bukti asli, pemetaan KDT, review defect dan pembaruan laporan. Status manual serta approval tetap pending.

## 4 Desember – finalisasi teknis aktual
- CI #6 lulus 23/23 pada versi sebelumnya.
- Perbaiki SRC-014 ringkasan pending dan SRC-015 validasi ID/qty; retest lokal 102 PASS, 34 lint PASS.
- Siapkan REG-008, FU-009, SRC-015 runtime di CI dan Xdebug coverage; belum dieksekusi versi patch.
- Pemetaan terkait 55/56; manual dan approval tetap pending.
