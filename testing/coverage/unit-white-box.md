# White Box: analisis basis path helper status stok
Target: `cleaning/includes/stock_status.php`, fungsi `statusStok`. Dua keputusan: stok <= 0 (D1); jika false, stok <= 4 (D2). Cyclomatic complexity = 2 + 1 = 3. Jalur independen:

| Path | D1 | D2 | Data aktual uji | Output |
|---|---|---|---|---|
| P1 | true | tidak dievaluasi | -1, 0 | Habis |
| P2 | false | true | 1, 4 | Menipis |
| P3 | false | false | 5, 100 | Cukup |

Semua 3 jalur basis dijalankan melalui unit runner (6 input PASS). Untuk **fungsi ini saja**, analisis dari jalur dan return menunjukkan 3/3 return, 4/4 outcome keputusan dan 3/3 jalur basis teruji. Bukan angka coverage Xdebug dan bukan persentase aplikasi. Kondisi D1/D2 masing-masing atomic, true/false teruji. Loop/data flow: existing pending test mencakup jumlah permintaan kosong/lebih dari 60 dan hubungan REQ; stock fixture mencakup data flow awal/masuk/keluar/akhir. Tidak ada klaim exhaustive path/condition/loop coverage seluruh aplikasi. Xdebug untuk file aplikasi yang teramati sudah disiapkan pada workflow QA runtime checks; hasil versi terbaru belum diterima.

## Tambahan 5 Desember — guard CSRF
Target: `cleaning_require_post_csrf()` dalam `cleaning/includes/csrf.php`. D1: metode bukan POST. D2: token bukan string (short circuit). D3: hash token tidak cocok (dievaluasi jika string). Jalur independen dengan keputusan atomik: M = 3 + 1 = 4.

| Jalur | D1 | D2 | D3 | Hasil |
|---|---|---|---|---|
| P1 | true | — | — | 405, exit |
| P2 | false | true | — | 403, exit |
| P3 | false | false | true | 403, exit |
| P4 | false | false | false | lanjut, 200 |

Uji GET, PUT, POST missing, POST array, POST salah, POST benar: 6/6 PASS. [Bukti aktual](../../results/2026-12-05-finalization/csrf-paths.json). Empat jalur basis dan kedua outcome tiap keputusan atomik teruji untuk guard ini saja. Diagram alur:

```mermaid
flowchart TD
 A[Start] --> B{Metode POST?}
 B -- Tidak --> C[405 exit]
 B -- Ya --> D{Token string?}
 D -- Tidak --> E[403 exit]
 D -- Ya --> F{Hash cocok?}
 F -- Tidak --> E
 F -- Ya --> G[Lanjut]
```

Ini analisis basis path dan condition outcome dari source + hasil eksekusi, bukan persentase coverage seluruh aplikasi. Xdebug pada CI terbaru tetap diperlukan. Loop stok menggunakan fixture 6 barang (0 baris saat pencarian kosong, beberapa baris pada filter) dan pemeriksaan batas status; bukan exhaustive loop/path testing. Data flow stok diuji melalui SQLite (awal, masuk, keluar, akhir), MariaDB terbaru belum diverifikasi.
