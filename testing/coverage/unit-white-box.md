# White Box: analisis basis path helper status stok
Target: `cleaning/includes/stock_status.php`, fungsi `statusStok`. Dua keputusan: stok <= 0 (D1); jika false, stok <= 4 (D2). Cyclomatic complexity = 2 + 1 = 3. Jalur independen:

| Path | D1 | D2 | Data aktual uji | Output |
|---|---|---|---|---|
| P1 | true | tidak dievaluasi | -1, 0 | Habis |
| P2 | false | true | 1, 4 | Menipis |
| P3 | false | false | 5, 100 | Cukup |

Semua 3 jalur basis dijalankan melalui unit runner (6 input PASS). Untuk **fungsi ini saja**, analisis dari jalur dan return menunjukkan 3/3 return, 4/4 outcome keputusan dan 3/3 jalur basis teruji. Bukan angka coverage Xdebug dan bukan persentase aplikasi. Kondisi D1/D2 masing-masing atomic, true/false teruji. Loop/data flow: existing pending test mencakup jumlah permintaan kosong/lebih dari 60 dan hubungan REQ; stock fixture mencakup data flow awal/masuk/keluar/akhir. Tidak ada klaim exhaustive path/condition/loop coverage seluruh aplikasi. Xdebug untuk file aplikasi yang teramati sudah disiapkan pada workflow QA runtime checks; hasil versi terbaru belum diterima.
