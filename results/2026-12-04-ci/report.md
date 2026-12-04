# Hasil CI – Database & Integration Testing

Tanggal: 4 Desember 2026 | Kelompok 1 | Cleaning Service System

Sumber: artifact `qa-database-integration-evidence.zip` yang diunduh pengguna dari [QA runtime checks #6](https://github.com/kira155/TestingQA-Kelompok1/actions/runs/47368928072); workflow #5 dan #6 dilaporkan sukses. Pengujian menggunakan database uji MariaDB, bukan database produksi. Perbaikan koneksi CI dilakukan pada commit `ad39456` dengan opsi `--skip-ssl` hanya untuk database loopback pengujian.

| Suite | Executed | PASS | FAIL |
|---|---:|---:|---:|
| Database | 12 | 12 | 0 |
| Integration HTTP | 11 | 11 | 0 |
| Total CI database/integrasi | 23 | 23 | 0 |

## Database
| ID | Skenario | Expected | Actual | Status |
|---|---|---|---|---|
| DB-01 | Stok awal | 10 | 10 | PASS |
| DB-02 | Trigger insert masuk | 15 | 15 | PASS |
| DB-03 | Trigger insert keluar | 12 | 12 | PASS |
| DB-04 | Trigger update qty | 11 | 11 | PASS |
| DB-05 | Trigger update jenis | 19 | 19 | PASS |
| DB-06 | Trigger pindah barang | [15,8] | [15,8] | PASS |
| DB-07 | Trigger delete transaksi | 4 | 4 | PASS |
| DB-08 | Foreign key mencegah hapus barang | true | true | PASS |
| DB-09 | Pencocokan REQ-1 vs REQ-12 (query uji) | 5 | 5 | PASS |
| DB-10 | Saldo ledger vs stok cache | 17 | 17 | PASS |
| DB-11 | Rollback savepoint | 17 | 17 | PASS |
| DB-12 | Rollback akhir (tabel barang kosong) | 0 | 0 | PASS |

## Integration HTTP
| ID | Expected | Actual | Status |
|---|---|---|---|
| INT-01 | Two staff logins redirect to dashboard | True | PASS |
| INT-02 | Staff users page 403 | 403 | PASS |
| INT-03 | Request qty 5 persists | 1 | PASS |
| INT-04 | Stock 13; remaining 2, Partial | [13, ['2', 'Partial']] | PASS |
| INT-05 | Excess receipt rejected; stock 13 | 13 | PASS |
| E2E-001 | Stock 15; remaining 0, Complete | [15, ['0', 'Complete']] | PASS |
| E2E-002 | Stock 7 and one qty 3 history | [7, [3]] | PASS |
| INT-06 | Excess outgoing rejected; stock 7 | 7 | PASS |
| FU-004 | Two parallel HTTP attempts; only one qty 4 persists; stock 1 | [1, [4]] | PASS |
| E2E-003 | Monthly page and HTML .xls export quantities agree; attachment | {'page': [['10', '5', '5', '-', '15'], ['10', '-', '-', '3', '7']], 'export': [['10', '5', '5', '-', '15'], ['10', '-', '-', '3', '7']], 'attachment': 'attachment; filename="Laporan_Desember_2026.xls"'} | PASS |
| E2E-004 | Private dashboard redirects after logout | 302 /cleaning/auth/login.php | PASS |

## Kesimpulan
Seluruh assertion yang dijalankan lulus. Empat pemeriksaan E2E bernama E2E-001–004 lulus dalam runner otomatis; bukan bukti bahwa semua langkah KDT manual atau semua role/browser telah diuji. E2E-003 membandingkan HTML laporan dan ekspor HTML `.xls`, bukan pembukaan workbook Excel native. Dua request paralel hanya membuktikan skenario konkurensi yang diuji. DB-09 menguji query pencocokan langsung, bukan seluruh halaman permintaan.

## Evidence
- [Database console](database-console.txt)
- [Integration console](integration-console.txt)
- [Integration CSV](integration/integration-results.csv)
- [Integration summary](integration/integration-summary.json)
- [Snapshot database dummy](integration/db-snapshot.json)
- [Pemetaan KDT 56 kasus](kdt-ci-traceability.csv)
- [Retest defect terkait](defect-ci-review.md)

Pengujian manual pada browser/staging, pengukuran branch coverage, review profesional dan persetujuan kelompok masih diperlukan. Tidak ada perubahan source aplikasi atau penutupan defect produksi dalam paket evidence ini.
