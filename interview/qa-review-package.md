# Paket review QA profesional

**Status:** Review internal atas artefak tersedia; validasi narasumber belum dilakukan. Tidak mengatasnamakan profesional eksternal.

## Ringkasan yang perlu ditinjau reviewer

| Area | Hasil review internal | Pertanyaan / keputusan yang diperlukan |
|---|---|---|
| Scope & requirement | Login, role, stok, permintaan, masuk/keluar, laporan telah dicakup dalam rancangan. | Apakah prioritas dan expected result sesuai kebutuhan pengguna? |
| KDT | 56 kasus, 308 langkah, 25 keyword; integritas ID dan referensi lulus. | Apakah keyword cukup reusable dan prosedur mudah diulang? |
| Evidence | 88 pemeriksaan lokal lulus; 32 file PHP lulus lint termasuk dua runner database. | Apakah bukti lokal memadai untuk scope lokal? Apakah bukti CI dan cakupan pengujian manual yang tersisa memadai? |
| Integrasi | CI MariaDB dan HTTP: 23/23 PASS, bukti di `results/2026-12-04-ci/`. | Apakah skenario saldo, persistensi, dua sesi dan laporan mencukupi? |
| Defect | 13 SRC; patch lima temuan terbaru lulus lokal, status integrasi belum ditutup. | Konfirmasi severity, acceptance criteria dan residual risk. |
| Risiko tambahan dari inspeksi kode | `permintaan_action.php` membaca harga dengan fallback 0 jika ID tidak ditemukan; tabel `permintaan` tidak memiliki FK pada schema. Belum diuji di DB. | Uji ID barang yang tidak ada dan putuskan aturan validasi; jangan nyatakan bug runtime sebelum bukti. |
| Manual & approval | 7 PARTIAL, 49 NOT RUN pada catatan historis; persetujuan belum ada. | Apakah ada deviasi yang dapat diterima secara eksplisit? |

## Pesan permohonan review (draf, belum dikirim)

Selamat malam, Kak/Pak/Bu. Kami mahasiswa Teknik Informatika Universitas Pamulang sedang menyelesaikan tugas Testing & Quality Assurance untuk aplikasi Cleaning Service System. Apakah berkenan membantu review singkat test plan, skenario KDT, hasil testing lokal dan bug report kami? Kami ingin meminta masukan terkait kesesuaian pengujian dengan praktik QA di industri. Kami hanya akan mencatat jawaban dan identitas yang diizinkan untuk laporan kuliah. Terima kasih.

Lampirkan `docs/test-plan.md`, `test-cases/keyword-test-cases.csv`, `results/2026-12-04-validation/report.md`, dan contoh bug report. Gunakan `qa-interview-questions.md` dan `qa-validation-template.md` untuk pencatatan jawaban asli. Catat persetujuan publikasi bukti, tanpa menyalin data pribadi yang tidak diperlukan.

Update 4 Desember: [laporan teknis terbaru](../results/2026-12-04-hardening/report.md) mencatat 102 lokal PASS, 15 SRC (dua patch baru menunggu CI), 55/56 pemetaan bukti. Status review eksternal tetap pending.
