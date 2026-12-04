# Review defect setelah CI #6

| Defect | Evidence | Keputusan |
|---|---|---|
| SRC-004 | DB-09; INT-04; E2E-001 | Query pencocokan dan penerimaan normal lulus; perlu uji dua REQ lewat aplikasi. |
| SRC-005 | DB-04–07, DB-10–12 | Trigger schema CI lulus pada perubahan qty/jenis/item dan rollback. Migrasi produksi belum diverifikasi. |
| D-02 / FU-002 | INT-02 | Staff mendapat HTTP 403; retest otomatis lulus. |
| D-04 / FU-004 | FU-004 | Dua pengeluaran paralel: satu tersimpan, stok tidak negatif; retest otomatis lulus. |
| SRC-001–003, 006–008 | Bukti lokal sebelumnya | CI ini tidak membuktikan seluruh reproduksi masing-masing defect. |
| SRC-009–013 | Bukti lokal sebelumnya; E2E-004 mendukung alur logout | Timeout, ID invalid, filter array dan akses ekspor tanpa login belum seluruhnya diuji di CI integrasi. |

Tidak mengubah status bug menjadi CLOSED. Verifikasi manual dan keputusan reviewer masih diperlukan. Lihat [report](report.md).
