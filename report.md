# Pengujian barang masuk

Target commit: 4 Desember 2026. Pengujian persiapan dijalankan 2 Desember 2026 WIB.

## Lingkup

Penerimaan langsung, penerimaan sebagian, batas sisa permintaan dan rollback. Source action PHP asli dijalankan lewat CLI menggunakan mock mysqli dengan fixture stok 10, harga Rp2.500 dan permintaan 5 unit. Setiap skenario memakai fixture baru.

## Hasil

Total 7, PASS 7, FAIL 0 (komponen lokal).

| Skenario | Hasil |
|---|---|
| `test_4_01_incoming` | PASS |
| `test_4_02_zero` | PASS |
| `test_4_03_missing_item` | PASS |
| `test_4_04_partial_receipt` | PASS |
| `test_4_05_over_receipt` | PASS |
| `test_4_06_exact_remainder` | PASS |
| `test_4_07_failed_insert` | PASS |

Bukti: [console.txt](console.txt).

## Catatan

- Saldo dan perubahan data diperiksa pada mock; efek trigger disimulasikan, bukan dieksekusi pada MySQL.
- Uji database asli, concurrency/row lock, validasi tampilan browser dan KDT manual masih NOT RUN untuk sesi ini.
- Tidak ada perubahan source produksi pada paket ini.
- Jalankan ulang: `python cleaning/tests/test_action_flows.py 4`.
