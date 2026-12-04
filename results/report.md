# Pengujian barang keluar

Target commit: 5 Desember 2026. Pengujian persiapan dijalankan 2 Desember 2026 WIB.

## Lingkup

Pengeluaran barang, batas stok, akses hapus transaksi dan rollback. Source action PHP asli dijalankan lewat CLI menggunakan mock mysqli dengan fixture stok 10, harga Rp2.500 dan permintaan 5 unit. Setiap skenario memakai fixture baru.

## Hasil

Total 7, PASS 7, FAIL 0 (komponen lokal).

| Skenario | Hasil |
|---|---|
| `test_5_01_outgoing` | PASS |
| `test_5_02_exact_stock` | PASS |
| `test_5_03_over_stock` | PASS |
| `test_5_04_negative` | PASS |
| `test_5_05_invalid_type` | PASS |
| `test_5_06_staff_delete` | PASS |
| `test_5_07_failed_insert` | PASS |

Bukti: [console.txt](console.txt).

## Catatan

- Saldo dan perubahan data diperiksa pada mock; efek trigger disimulasikan, bukan dieksekusi pada MySQL.
- Uji database asli, concurrency/row lock, validasi tampilan browser dan KDT manual masih NOT RUN untuk sesi ini.
- Tidak ada perubahan source produksi pada paket ini.
- Jalankan ulang: `python cleaning/tests/test_action_flows.py 5`.
