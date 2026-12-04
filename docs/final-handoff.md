# Checklist penyelesaian dan upload

Tanggal persiapan: 4 Desember 2026. Paket ini menggantikan snapshot repository (6), bukan bukti bahwa commit di GitHub telah dilakukan. Gunakan file asli, bukan ZIP di dalam repository.

| Pekerjaan | Status | File/bukti |
|---|---|---|
| Folder tanggal 3/5 salah | Selesai | results/2026-12-03 dan 2026-12-05 |
| Script 3/4/5 digabung | Selesai | cleaning/tests/test_action_flows.py |
| Patch SRC-009–011 | Selesai lokal | cleaning/middleware/auth.php; cleaning/pages/stok.php |
| Guard tambahan SRC-012–013 | Selesai lokal | bug-reports/SRC-012.md; SRC-013.md |
| Retest dan bukti TC-002 | Selesai lokal/offline | results/2026-12-04-final |
| Pemetaan 56 kasus (46 terkait bukti lokal, 10 belum) | Selesai dokumentasi | results/2026-12-04-final/kdt-traceability.csv |
| DB test script / CI | Siap, belum dijalankan dengan MariaDB | testing/mysql; .github/workflows/qa-runtime.yml |
| Manual KDT dan E2E aktual | Belum selesai | test-cases/keyword-test-cases.csv; docs/test-procedures.md |
| Coverage cabang terukur | Belum diukur | docs/white-box-manual-review.md |
| Wawancara dan validasi QA | Belum dilakukan | interview/qa-interview-questions.md; qa-validation-template.md |
| Kontribusi anggota, persetujuan dan release | Menunggu anggota | docs/pembagian-tugas.md |

Upload: gunakan Git lokal, ekstrak ZIP ke folder sementara, kemudian sinkronkan isi ke working tree repository (jangan timpa .git). Hapus file kosong `results/2026-12-03`, `results/2026-12-05`, folder `results/2026-12-05 `, serta dua script uji yang salah di `cleaning/actions/` sebelum menyalin. Periksa git status dan diff. Commit dengan pesan `Rapikan repository dan lengkapi regression testing`. Jangan backdate commit. Paket ini berisi seluruh perubahan, jadi tidak perlu menimpa dengan ZIP tanggal 5/6 lama. Tidak deploy fixture/test ke server produksi.

Setelah push, cek Actions > QA runtime checks. Jika job database gagal, simpan log dan perbaiki dahulu; belum boleh menyatakan lulus. Untuk staging, ikuti testing/mysql/README.md dan test procedures. Isi bukti aktual, jangan menyalin status otomatis sebagai hasil manual.
