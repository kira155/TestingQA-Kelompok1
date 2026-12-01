# Pengujian login dan hak akses - 1 Desember 2026

Hari ini fokus ke pengecekan sesi login, akses Staff/Admin dan logout. Pengujian memakai PHP 8.4.24 dan HTTP lokal. Sesi dummy dibuat lewat CLI, bukan dari login database. Endpoint uji sementara memanggil fungsi middleware asli dan dihapus otomatis setelah test selesai.

| ID | Skenario | Harapan | Aktual | Hasil |
|---|---|---|---|---|
| AUTH-01 | Guest membuka guard login | 302 login | 302 login | PASS |
| AUTH-02 | Guest membuka guard admin | 302 login | 302 login | PASS |
| AUTH-03 | Staff membuka guard login | 200 | 200 | PASS |
| AUTH-04 | Staff membuka guard admin | 403 | 403 | PASS |
| AUTH-05 | Admin membuka guard admin | 200 | 200 | PASS |
| AUTH-06 | Sesi aktif membuka login | 302 dashboard | 302 dashboard | PASS |
| AUTH-07 | Sesi aktif membuka register | 302 dashboard | 302 dashboard | PASS |
| AUTH-08 | Logout lalu akses guard dengan cookie lama | 302 logout, kemudian 302 login | 302 logout, kemudian 302 login | PASS |
| AUTH-09 | Guard alternatif, usia sesi 9 jam | 302 login timeout | 302 login timeout | PASS |
| AUTH-10 | Guard utama, usia sesi 9 jam | 302 login timeout | 200 | FAIL |
| AUTH-11 | Guard utama, ID pengguna 0 | 302 login | 200 | FAIL |

Total 11 skenario: 9 PASS, 2 FAIL. AUTH-10 memakai asumsi batas 8 jam yang tertulis di `includes/auth.php` (perlu konfirmasi kebijakan aplikasi). AUTH-11 menguji konsistensi penolakan ID kosong dengan guard alternatif. Kedua hasil adalah temuan komponen, bukan bukti bypass lewat website publik.

## Catatan lanjutan
- [SRC-009](../../bug-reports/SRC-009.md): cek timeout sesi di middleware utama.
- [SRC-010](../../bug-reports/SRC-010.md): cek validasi ID sesi.
- REG-009 dan E2E-004 mendapat bukti komponen tambahan, tetapi status KDT tidak diubah karena belum ada sesi login nyata dan MySQL.
- Login username/password benar atau salah, registrasi dan akses halaman lengkap masih perlu diuji di XAMPP/hosting dengan akun uji.

Bukti: [console.txt](console.txt). Jalankan ulang dari root repository: `python cleaning/tests/test_auth_session.py`. Exit code 1 saat dua pemeriksaan gagal merupakan hasil yang tercatat, bukan error instalasi. Source aplikasi belum diubah.
