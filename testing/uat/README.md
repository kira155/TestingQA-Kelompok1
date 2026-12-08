# UAT – rencana pelaksanaan dan berita acara

Untuk persiapan, pengguna dapat melihat [pengujian teknis yang terkait](../../results/2026-12-05-verifikasi/Rekap_QA_Kelompok_1.xlsx) pada tab UAT. Hasil penggunaan dan keputusan diisi setelah skenario dijalankan langsung oleh Admin atau Staff.
**Status: NOT RUN, belum ada persetujuan pengguna.** Tujuan: memastikan alur stok sesuai pekerjaan pengguna Admin dan Staff. Gunakan database staging, bukan produksi. UAT dilakukan oleh pengguna yang berwenang; penguji menjelaskan tujuan, tidak mengisi hasil atas nama pengguna.

Kriteria masuk: akun dummy dan data awal disepakati, fungsi prioritas telah diuji, daftar risiko tersedia. Kriteria penerimaan usulan: semua skenario kritis lulus atau ada deviasi tertulis yang diterima pengguna, tidak ada defect kritis terbuka, pengguna dapat menyelesaikan tugas tanpa bantuan berlebihan. Catat actual result, evidence, dan keputusan per kasus pada `uat-cases.csv`.

## Berita acara
- Tanggal / versi aplikasi / lingkungan: ____________________
- Nama pengguna Admin: ____________________
- Nama pengguna Staff: ____________________
- Catatan usability dan kendala: ____________________
- Keputusan (diterima / revisi / ditolak): ____________________
- Defect atau risiko yang diterima: ____________________
- Nama, tanggal dan persetujuan pengguna: ____________________
- Nama, tanggal dan persetujuan ketua tim: ____________________

Hasil pengujian teknis otomatis tidak menjadi tanda tangan penerimaan. Setelah UAT, tautkan bukti ke laporan akhir dan perbarui lembar approval.

## Pembaruan 8 Desember
[Pemetaan delapan skenario terhadap bukti teknis](../../results/2026-12-08-final/uat-technical-readiness.csv) telah diperiksa. UAT-06 masih parsial secara kesiapan teknis karena bukti UI pengelolaan pengguna oleh Admin belum tercakup pada mapping ini. Status UAT manusia tetap 0/8; gunakan [form konfirmasi final](../../docs/konfirmasi-final.md).
