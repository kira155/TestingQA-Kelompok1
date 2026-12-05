# Automated Keyword-Driven Testing

Untuk hasil versi terbaru, lihat [verifikasi lokal](../../results/2026-12-05-verifikasi/report.md).
Runner membaca 56 kasus dan 308 langkah dari CSV asli; 21 kasus DOM memiliki adapter khusus yang menjalankan keyword per langkah, termasuk composite CekBatasStok. Nilai bahasa alami dipetakan eksplisit per kasus. Kasus unsupported tetap NOT RUN. PHP render dengan fixture terisolasi, Chromium offline (CDN diblokir). Tidak melakukan transaksi asli, bukan pengganti seluruh prosedur manual.

```bash
python -m pip install playwright
python -m playwright install chromium
python testing/kdt/run_browser_keywords.py --out results/kdt-run
```

Bukti: [hasil kasus](../../results/2026-12-05-nonperformance/kdt/cases.csv), [hasil langkah](../../results/2026-12-05-nonperformance/kdt/steps.csv). 21 PASS, 35 NOT RUN; 81/308 langkah lulus. CI baru menyediakan Chromium/Firefox/WebKit. Historical manual tetap 7 PARTIAL, 49 NOT RUN; hasil automated tidak ditulis ke kolom manual. Perlu persetujuan dosen bila otomatis menggantikan manual.

## Retest lanjutan 5 Desember
- `run_stock_keywords.py --out ...`: 7 kasus / 48 langkah PASS (Chromium, PHP + SQLite, form/link diintersep dan query aktual dijalankan).
- `run_http_keywords.py --out ...`: 6 kasus / 29 langkah PASS (PHP HTTP lokal dengan dummy user; bukti respons teks, bukan screenshot browser).
- `run_layout_keywords.py --out ...`: 4 PASS, 4 PARTIAL; 41/49 langkah PASS (Chromium offline; navigasi nyata/visual/usability tetap perlu review).
- `merge_keyword_results.py --out ... suite1 suite2 ...`: gabungkan hasil tanpa mengubah status manual. [Rekap gabungan](../../results/2026-12-05-finalization/combined/summary.json).
