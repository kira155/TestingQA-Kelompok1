# Automated Keyword-Driven Testing
Runner membaca 56 kasus dan 308 langkah dari CSV asli; 21 kasus DOM memiliki adapter khusus yang menjalankan keyword per langkah, termasuk composite CekBatasStok. Nilai bahasa alami dipetakan eksplisit per kasus. Kasus unsupported tetap NOT RUN. PHP render dengan fixture terisolasi, Chromium offline (CDN diblokir). Tidak melakukan transaksi asli, bukan pengganti seluruh prosedur manual.

```bash
python -m pip install playwright
python -m playwright install chromium
python testing/kdt/run_browser_keywords.py --out results/kdt-run
```

Bukti: [hasil kasus](../../results/2026-12-05-nonperformance/kdt/cases.csv), [hasil langkah](../../results/2026-12-05-nonperformance/kdt/steps.csv). 21 PASS, 35 NOT RUN; 81/308 langkah lulus. CI baru menyediakan Chromium/Firefox/WebKit. Historical manual tetap 7 PARTIAL, 49 NOT RUN; hasil automated tidak ditulis ke kolom manual. Perlu persetujuan dosen bila otomatis menggantikan manual.
