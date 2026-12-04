# Retest dan perbaikan bug

Target commit: 6 Desember 2026. Pengerjaan dan pengujian persiapan: 2 Desember 2026 WIB.

## Perbaikan

| Bug | Perubahan | Retest lokal |
|---|---|---|
| SRC-009 | Middleware utama memeriksa usia sesi lebih dari 8 jam jika login_time tersedia | PASS AUTH-10 |
| SRC-010 | Middleware utama menolak ID bukan integer positif | PASS AUTH-11 dan AUTH-12 |
| SRC-011 | Filter nama, kategori dan status non-string dikosongkan | PASS ST-R16 sampai ST-R18 |

## Regression test

| Kelompok | PASS | FAIL |
|---|---:|---:|
| Session dan hak akses (HTTP lokal) | 12 | 0 |
| Stok (PHP + SQLite) | 18 | 0 |
| Action permintaan dan transaksi (PHP + mock mysqli) | 22 | 0 |
| Pemeriksaan statis source | 7 | 0 |
| Pemeriksaan statis patch defect | 5 | 0 |
| Total | 64 | 0 |

Lint PHP: 30 file tanpa error sintaks (termasuk dua driver tes).
Bukti: [console.txt](console.txt).

## Catatan tindak lanjut

- Batas 8 jam mengikuti guard alternatif; kebijakan ini masih perlu persetujuan tim. Sesi tanpa login_time tetap mengikuti perilaku lama untuk kompatibilitas.
- Perbaikan SRC-009 dan SRC-010 hanya mencakup middleware utama; guard lain dan login dengan akun nyata belum divalidasi menyeluruh.
- Filter non-string diabaikan agar halaman tetap berjalan.
- Efek saldo pada mock bukan bukti trigger MySQL; row lock, concurrency, browser, hosting dan KDT manual belum diuji pada sesi ini.
- Status ketiga bug: perbaikan lokal, menunggu retest integrasi. Temuan lain tidak otomatis ditutup.
- Jangan deploy patch ini tanpa review dan uji staging.
