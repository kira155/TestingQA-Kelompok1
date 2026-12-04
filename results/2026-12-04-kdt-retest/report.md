# Retest KDT – 4 Desember 2026

Status: review bukti dan pengujian otomatis/komponen, bukan eksekusi manual seluruh KDT.

| Jenis | PASS | FAIL | Sumber |
|---|---:|---:|---|
| Komponen | 68 | 0 | components.txt |
| DOM browser offline | 11 | 0 | browser.txt |
| HTTP login fixture | 9 | 0 | http.txt |
| DOM tambahan | 8 | 0 | gap.txt |
| MariaDB CI #6 | 12 | 0 | ../2026-12-04-ci/database-console.txt |
| Integrasi CI #6 | 11 | 0 | ../2026-12-04-ci/integration/integration-results.csv |
| Total | 119 | 0 | 96 pemeriksaan lokal, 23 bukti CI terdahulu |

CI asli: https://github.com/kira155/TestingQA-Kelompok1/actions/runs/47368928072. CI tidak dijalankan ulang pada sesi ini. Pengujian PHP dan Chromium lokal menggunakan fixture, aset eksternal diblokir. Tidak ada perubahan source produksi. Pada percobaan awal runner tambahan, dua pemeriksaan JS gagal karena halaman reuse mempertahankan deklarasi JS. Runner diperbaiki dengan membuat page baru setiap render; 8/8 lulus pada rerun. Bukan bug aplikasi yang terkonfirmasi.

## Pemetaan KDT

54/56 ID memiliki pemetaan bukti terkait (46 lama + 8 tambahan), bukan 54 test case manual PASS. File `kdt-evidence-review.csv` mencatat hubungan serta batasan bukti. Pemetaan lama dipertahankan sebagai referensi terkait, bukan verifikasi semua langkah; beberapa referensi menguji perilaku serupa dengan fixture berbeda. Status manual tetap 7 PARTIAL, 49 NOT RUN.

Dua ID tanpa pemetaan: REG-008 (setup admin CLI dan validasi database), FU-009 (perbandingan pending antara halaman dan database). Keduanya memerlukan pengujian pada database uji asli. Pemeriksaan lain juga masih dapat membutuhkan verifikasi UI, klik, data, atau penilaian manusia. Tidak menyatakan persetujuan QA atau kelulusan seluruh aplikasi.

Jalankan ulang tambahan: `python testing/local-component/kdt_gap_retest.py results/kdt-rerun` (PHP tanpa mysqli, Python Playwright, Chromium). Jangan jalankan fixture di produksi.
