# Form konfirmasi final — Kelompok 1

Isi hanya hasil yang benar-benar disetujui oleh pihak terkait. Form ini dapat dikirim kepada masing-masing pihak; tidak perlu mengulang pengujian otomatis yang sudah terdokumentasi kecuali terdapat perubahan versi atau dosen meminta pengujian manual.

## 1. Narasumber QA
Nama yang diberikan kelompok: Heri Setiawan. Bukti sesi daring: [dokumentasi](../interview/qa-interview-evidence-2026-12-08.md). Durasi video 28:03,72; tanggal sesi belum dikonfirmasi.

- Tanggal wawancara:
- Jabatan / perusahaan (jika diizinkan):
- Masukan tentang test plan, test case dan KDT:
- Masukan tentang bukti, defect dan laporan:
- Saran prioritas perbaikan:
- Keputusan review (setuju / revisi / ditolak):
- Izin publikasi cuplikan (ya / tidak / batasan):
- Nama, tanggal dan konfirmasi asli (tautan pesan/dokumen):

## 2. UAT Admin / Staff
Buka [skenario UAT](../testing/uat/uat-cases.csv) dengan database uji terpisah. [Pemetaan bukti teknis](../results/2026-12-08-final/uat-technical-readiness.csv) memudahkan persiapan tetapi tidak menggantikan pengamatan pengguna.

- Versi aplikasi / lingkungan:
- Nama dan peran pengguna:
- ID kasus yang dijalankan (UAT-01–08 sesuai peran):
- Actual result, status, bukti per ID:
- Kendala dan saran penggunaan:
- Keputusan (diterima / revisi / ditolak), tanggal dan konfirmasi pengguna:

## 3. Persetujuan penggunaan KDT otomatis jika manual diwajibkan
- Apakah bukti 56/56 kasus otomatis per browser dapat digunakan untuk memenuhi penilaian tugas? Ya / Tidak / Perlu tambahan:
- Ketentuan tambahan dosen:
- Nama, tanggal dan bukti keputusan:

Jika tidak disetujui, jalankan [pencatat KDT manual](manual-kdt-runbook.md). Status 7 PARTIAL dan 49 NOT RUN tidak diubah sampai ada hasil asli.

## 4. Review empat anggota
| Anggota | Keputusan | Tanggal | Catatan dan bukti konfirmasi |
|---|---|---|---|
| Abdul Kholik | Belum dikonfirmasi | | |
| Ahmad Reza | Belum dikonfirmasi | | |
| Akbar Rusmanto | Belum dikonfirmasi | | |
| Adjie Febrianto | Belum dikonfirmasi | | |

## 5. CI akhir
Buka [Actions](https://github.com/kira155/TestingQA-Kelompok1/actions), periksa Integrity, Runtime dan Non-performance untuk SHA yang sama. Catat run URL, SHA, status setiap job, dan unduh artifact. Jangan menganggap run lama sebagai hasil patch terbaru.

| Workflow | Run URL / SHA | Status aktual |
|---|---|---|
| Repository Integrity | | Belum dikonfirmasi |
| Runtime | | Belum dikonfirmasi |
| Non-performance | | Belum dikonfirmasi |

## 6. Keputusan akhir
Status saat ini: dokumentasi teknis siap review; acceptance belum dikonfirmasi. Setelah form diisi dengan bukti, perbarui [final approval](final-approval.md), README, CSV UAT dan register defect sesuai keputusan aktual.

## Pesan konfirmasi singkat (draf, belum dikirim)

**Narasumber:** Pak Heri, terima kasih sudah meluangkan waktu untuk review aplikasi Cleaning Service dan dokumentasi testing kelompok kami. Mohon konfirmasi jabatan yang boleh dicantumkan, masukan utama Bapak terhadap pengujian kami, apakah ada revisi, serta izin menggunakan cuplikan sesi untuk laporan tugas kuliah.

**Anggota kelompok:** Teman-teman, mohon review laporan final dan bukti testing di repository. Balas setuju atau revisi, beserta catatan jika ada. Persetujuan dicatat sesuai balasan masing-masing.

**Dosen:** Pak/Bu, izin konfirmasi apakah eksekusi KDT otomatis 56/56 kasus pada tiga browser dapat memenuhi tugas KDT, atau masih diperlukan eksekusi manual terpisah?
