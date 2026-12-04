# Pengujian permintaan barang

Target commit: 3 Desember 2026. Pengujian persiapan dijalankan 2 Desember 2026 WIB.

## Lingkup

Tambah permintaan, validasi jumlah, hapus permintaan, CSRF dan metode HTTP. Source action PHP asli dijalankan lewat CLI menggunakan mock mysqli dengan fixture stok 10, harga Rp2.500 dan permintaan 5 unit. Setiap skenario memakai fixture baru.

## Hasil

Total 8, PASS 8, FAIL 0 (komponen lokal).

| Skenario | Hasil |
|---|---|
| `test_3_01_create` | PASS |
| `test_3_02_zero_qty` | PASS |
| `test_3_03_missing_item` | PASS |
| `test_3_04_delete_unused` | PASS |
| `test_3_05_delete_received` | PASS |
| `test_3_06_invalid_csrf` | PASS |
| `test_3_07_unknown_action` | PASS |
| `test_3_08_get_denied` | PASS |

Bukti: [console.txt](console.txt).

## Catatan

- Saldo dan perubahan data diperiksa pada mock; efek trigger disimulasikan, bukan dieksekusi pada MySQL.
- Uji database asli, concurrency/row lock, validasi tampilan browser dan KDT manual masih NOT RUN untuk sesi ini.
- Tidak ada perubahan source produksi pada paket ini.
- Jalankan ulang: `python cleaning/tests/test_action_flows.py 3`.
