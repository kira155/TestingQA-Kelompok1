# Acuan dan metode pengujian

Hasil teknis 5 Desember 2026 tersedia pada [laporan verifikasi](../results/2026-12-05-verifikasi/report.md). Status manual pada catatan di bawah mengikuti pelaksanaan yang didokumentasikan saat itu.

Acuan: ISO/IEC/IEEE 29119-5:2024, *Software and systems engineering — Software testing — Part 5: Keyword-driven testing*, edisi ke-2, Desember 2024.

Acuan yang tersedia adalah preview 14 halaman (sampai klausul 5.2.1). Klausul 6–8 dan lampiran hanya terlihat pada daftar isi. Kelompok menggunakan konsep yang dapat diperiksa pada klausul 3, 4 dan 5; belum mengklaim full maupun tailored conformance karena persyaratan klausul 7 belum dapat diperiksa.

## Metode yang dipakai
Black Box digunakan untuk mengecek fitur dari sisi pengguna. White Box digunakan untuk menelusuri kode PHP, kondisi dan alur transaksi. Keyword-driven testing (KDT) digunakan untuk menyusun langkah pengujian yang dapat dipakai ulang. Rancangan awal berorientasi manual. Pada 5 Desember, pelaksanaan diperluas menjadi KDT otomatis berbasis CSV dan browser dengan MariaDB uji. Hasil otomatis dan manual dicatat terpisah.

| Bagian preview | Penerapan pada tugas |
|---|---|
| 3.1, 3.6, 3.16, 3.26 | Precondition, data, expected result, actual result, status berdasarkan perbandingan |
| 3.8–3.14 | Library keyword berbentuk kata kerja; parameter; keyword sederhana dan composite |
| 3.15, 5.1 | Eksekusi manual historis dan otomatis dengan browser serta data uji |
| 3.25 dan 5.1 (Figure 1, halaman standar 7/PDF 13) | Test procedure berisi urutan test case; keyword case memetakan langkah manual dan otomatis |
| 5.2.1 | Domain layer (MasukAkun, CekBatasStok) dan test interface layer (IsiField, PilihOpsi, PeriksaData) |
| 4 | Batas penerapan dicatat; klaim kesesuaian belum dilakukan |

## Cara kerja
1. Tentukan fitur, kondisi, data awal dan hasil yang diharapkan.
2. Pilih keyword dari library dan susun urutannya. Keyword composite diuraikan mengikuti instruksi library.
3. Jalankan test procedure melalui runner otomatis atau secara manual; simpan hasil aktual, status, lingkungan, tanggal dan bukti sesuai metode.
4. Catat temuan dan uji ulang sesudah perbaikan. Jangan mengubah catatan hasil lama.

Contoh TC-007: `MasukAkun(akun uji, password)` terdiri dari membuka login, mengisi username dan password, menekan Login, lalu mengecek dashboard. Password diambil dari akun uji dan tidak disimpan di repository.

## Batas penerapan
Pilihan kelompok: CSV/Excel sebagai library, data dan lembar kerja; browser dan XAMPP sebagai lingkungan manual; pemeriksaan hasil oleh anggota. Runner otomatis tersedia di testing/staging/run.py dan menggunakan 25 keyword serta 308 langkah. Manual tetap tersedia jika diperlukan dosen. Hasil otomatis tidak dihitung sebagai hasil manual; keputusan penerimaan metode oleh dosen belum tercatat. Klausul 6–8 tidak dievaluasi karena teks lengkap belum tersedia; daftar isi hanya dipakai sebagai konteks. Tidak menempelkan PDF berhak cipta ke repo.

Referensi: ISO/IEC/IEEE 29119-5:2024, *Software and systems engineering — Software testing — Part 5: Keyword-driven testing*, edisi ke-2, Desember 2024.
