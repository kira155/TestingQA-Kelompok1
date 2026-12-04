# Panduan eksekusi KDT manual – 56 kasus

Status per 4 Desember 2026: 7 PARTIAL, 49 NOT RUN pada lembar historis. Tidak ada klaim hasil manual baru. 308 langkah dan 25 keyword sudah diperiksa konsistensinya. Bukti pengujian otomatis tidak menggantikan eksekusi manual.

## Persiapan

- Siapkan database staging terpisah (misalnya `cleaning_qa_manual`), bukan database kerja/produksi dan bukan DB yang digunakan runner integrasi. Import schema dan data dummy, buat akun admin/staff uji. Jalankan PHP dari root repository dengan `CLEANING_DB_NAME` menunjuk database manual.
- Akses `http://127.0.0.1:8080/cleaning/auth/login.php`. Buat snapshot awal. Jangan menguji transaksi di website produksi.
- Untuk kasus Baygon/HIT, Chinoff dan snapshot status stok, siapkan jumlah sesuai precondition atau dokumentasikan angka pengganti yang disepakati sebelum eksekusi. Gunakan [prosedur](test-procedures.md).
- Rekam hanya bukti data dummy tanpa password, cookie, token atau identitas sensitif.

## Jalankan pencatat manual (CMD dari root repo)

```cmd
python scripts/run_manual_kdt.py --tester "Nama penguji" --environment "XAMPP staging, build/commit ..." --out results/manual-kdt-run
```

Untuk mengerjakan satu kasus:

```cmd
python scripts/run_manual_kdt.py --tester "Nama penguji" --environment "XAMPP staging, build/commit ..." --out results/manual-kdt-run --case TC-001
```

`--case` bisa diulang; `--list` hanya menampilkan prosedur, tidak mencatat hasil. Penguji menjalankan setiap langkah di browser/DB, mencatat observasi P/F/B dan melampirkan bukti. Pencatat membuat `case-results.csv`, `step-results.csv`, `evidence/`. Eksekusi dapat diteruskan; jika kasus sudah tercatat akan ada pilihan ulangi. Jangan jalankan dua pencatat bersamaan pada folder output yang sama. Gunakan folder output terpisah per anggota jika pengujian paralel. Laporan penguji asli harus ditinjau sebelum status pada CSV KDT utama diubah.

- PASS: seluruh langkah berhasil dan bukti tersedia.
- FAIL: hasil tidak sesuai expected (bila bukti kurang, catat kekurangan, jangan ubah menjadi PASS).
- BLOCKED: prasyarat atau langkah tidak dapat dijalankan.
- PARTIAL: langkah terlihat berhasil namun bukti belum dilampirkan atau eksekusi belum lengkap.
- NOT RUN: belum tercatat pada sesi baru.

Alternatif tanpa script: isi `test-cases/manual-kdt-step-worksheet.csv`, lalu rangkum tiap kasus dengan aktual, tester, tanggal, lingkungan, status dan bukti. Lembar ini adalah template, bukan hasil eksekusi.
