# Cakupan materi perkuliahan

Pemetaan berikut menggunakan 16 PDF pertemuan yang menyertai proyek. Pertemuan 13 dikecualikan. Angka uji dihitung di dalam setiap suite.

| Pertemuan | Topik | Hasil | Catatan |
|---:|---|---|---|
| 1 | Pengantar QA | Tujuan dan risiko | Saldo barang dan perbedaan akses Staff/Admin menjadi fokus. |
| 2 | Tahapan pengujian | Rencana sampai pelaporan | Kebutuhan, kasus, pelaksanaan, temuan dan retest terhubung melalui ID. Pengesahan kelompok masih terbuka. |
| 3 | White Box | Terukur pada 17 file | Dari 28 sampel Xdebug, 706/972 baris dan 284/466 blok dasar tercapai. Jalur guard CSRF juga diuji. |
| 4 | Black Box dan Gray Box | Dijalankan | Input, respons browser dan saldo MariaDB dibandingkan. Dua permintaan dengan awalan ID sama tetap terpisah. |
| 5 | Unit testing | 13/13 lulus | Enam batas stok, tiga pemeriksaan token dan empat variasi peran. |
| 6 | Pengujian integrasi | 12 DB + 14 integrasi lulus | Trigger, pendaftaran admin, ringkasan pending dan transaksi dua sesi berjalan di MariaDB. |
| 7 | Fungsional dan nonfungsional | Kompatibilitas diuji | Tiga mesin browser dan batas lebar 767/768/769 px diperiksa. Kemudahan penggunaan menunggu penilaian pengguna. |
| 8 | Pengujian sistem | E2E dan pemulihan lulus | Empat alur E2E serta restart dan restore diuji pada lingkungan lokal. |
| 9 | User Acceptance Testing | 0/8 hasil pengguna | Skenario Admin dan Staff tersedia. Identitas penguji, pengamatan dan keputusan pengguna masih kosong. |
| 10 | Otomasi | 56/56 per mesin | 25 keyword membentuk 308 langkah. Setiap kasus memiliki catatan aktual. |
| 11 | Regresi | Lulus pada salinan lokal | 80 tes komponen lulus. REG-010 mengulang 30 kasus fungsional dalam putaran tersendiri. |
| 12 | Pengujian API | 9/9 kontrak HTTP lulus | Kontrak login, pengalihan dan metode HTTP diperiksa. Integrasi MariaDB melengkapi pengujian kontrak. |
| 13 | Performance testing | Dikecualikan | Di luar lingkup praktikum ini. |
| 14 | Keamanan defensif | 18/18 pemeriksaan lulus | 17 pemeriksaan HTTP pada fixture dan satu pemeriksaan tampilan DOM. Akses Staff dan tamu juga diuji di aplikasi lokal. |
| 15 | Manajemen bug | 19 catatan aplikasi dan satu kendala pengujian | Register mencantumkan bukti dan batas verifikasi tiap temuan. |
| 16 | Dokumentasi pengujian | Laporan dan bukti tersedia | Rekap Excel, laporan Word, jejak uji dan bahan peninjauan tersedia. Bukti sesi review profesional diterima 8 Desember; jawaban dan persetujuan reviewer serta anggota masih terbuka. |

[Rujukan bukti per pertemuan](../results/2026-12-05-verifikasi/materi-1-16.csv)

Catatan 8 Desember: [laporan performance JMeter terpisah](performance-testing-report.md) telah tersedia di repository. Matriks ini tetap membahas cakupan non-performance.
