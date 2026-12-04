<?php
// Jalankan HANYA pada database uji baru. Semua data uji di-rollback.
if (PHP_SAPI !== 'cli') { http_response_code(403); exit; }
if (!extension_loaded('mysqli')) { fwrite(STDERR,"BLOCKED: mysqli tidak tersedia\n"); exit(2); }
if (getenv('CLEANING_DB_NAME') !== 'cleaning_qa_test') { fwrite(STDERR,"BLOCKED: wajib database cleaning_qa_test\n"); exit(2); }
mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
require __DIR__.'/../../cleaning/config/db.php';
foreach(['barang','transaksi','permintaan','users'] as $t) {
    if ((int)$conn->query("SELECT COUNT(*) AS n FROM `$t`")->fetch_assoc()['n'] !== 0) { fwrite(STDERR,"BLOCKED: tabel $t tidak kosong\n"); exit(2); }
}
$pass=0;$fail=0;
function check($id,$expected,$actual) { global $pass,$fail; $ok=$expected===$actual; $pass+=(int)$ok;$fail+=(int)!$ok; echo "$id | ".($ok?'PASS':'FAIL').' | expected='.json_encode($expected).' | actual='.json_encode($actual).PHP_EOL; }
function stock($id) { global $conn; return (int)$conn->query("SELECT stok_sekarang FROM barang WHERE id_barang=$id")->fetch_assoc()['stok_sekarang']; }
$conn->begin_transaction();
try {
    $conn->query("INSERT INTO barang(nama_barang,kategori,satuan,harga_barang,stok_awal,stok_sekarang) VALUES ('QA dummy A','chemical','pcs',2500,10,10)"); $a=$conn->insert_id;
    $conn->query("INSERT INTO barang(nama_barang,kategori,satuan,harga_barang,stok_awal,stok_sekarang) VALUES ('QA dummy B','peralatan','pcs',2500,4,4)"); $b=$conn->insert_id;
    check('DB-01',10,stock($a));
    $conn->query("INSERT INTO transaksi(id_barang,jenis,qty,harga_satuan,total_harga,tanggal,notes) VALUES ($a,'masuk',5,2500,12500,CURDATE(),'REQ-1')");$in=$conn->insert_id;check('DB-02',15,stock($a));
    $conn->query("INSERT INTO transaksi(id_barang,jenis,qty,harga_satuan,total_harga,tanggal,notes) VALUES ($a,'keluar',3,2500,7500,CURDATE(),'QA')");$out=$conn->insert_id;check('DB-03',12,stock($a));
    $conn->query("UPDATE transaksi SET qty=4 WHERE id_transaksi=$out");check('DB-04',11,stock($a));
    $conn->query("UPDATE transaksi SET jenis='masuk' WHERE id_transaksi=$out");check('DB-05',19,stock($a));
    $conn->query("UPDATE transaksi SET id_barang=$b WHERE id_transaksi=$out");check('DB-06',[15,8],[stock($a),stock($b)]);
    $conn->query("DELETE FROM transaksi WHERE id_transaksi=$out");check('DB-07',4,stock($b));
    $restricted=false;try{$conn->query("DELETE FROM barang WHERE id_barang=$a");}catch(mysqli_sql_exception $e){if($e->getCode()!==1451)throw $e;$restricted=true;}check('DB-08',true,$restricted);
    $conn->query("INSERT INTO transaksi(id_barang,jenis,qty,notes) VALUES ($a,'masuk',2,'REQ-12')");
    $sum=(int)$conn->query("SELECT COALESCE(SUM(qty),0) AS n FROM transaksi WHERE id_barang=$a AND jenis='masuk' AND (notes='REQ-1' OR notes LIKE 'REQ-1 | %')")->fetch_assoc()['n'];check('DB-09',5,$sum);
    $row=$conn->query("SELECT b.stok_awal+COALESCE(SUM(CASE WHEN t.jenis='masuk' THEN t.qty ELSE -t.qty END),0) AS expected,b.stok_sekarang AS cached FROM barang b LEFT JOIN transaksi t ON t.id_barang=b.id_barang WHERE b.id_barang=$a GROUP BY b.id_barang,b.stok_awal,b.stok_sekarang")->fetch_assoc();check('DB-10',(int)$row['expected'],(int)$row['cached']);
    $conn->savepoint('qa_before');$conn->query("INSERT INTO transaksi(id_barang,jenis,qty) VALUES ($a,'keluar',1)");$conn->query('ROLLBACK TO SAVEPOINT qa_before');check('DB-11',17,stock($a));
} catch(Throwable $e) { $fail++; fwrite(STDERR,'ERROR: '.$e->getMessage().PHP_EOL); } finally { $conn->rollback(); }
check('DB-12',0,(int)$conn->query('SELECT COUNT(*) AS n FROM barang')->fetch_assoc()['n']);
echo "TOTAL ".($pass+$fail)." | PASS $pass | FAIL $fail\n";exit($fail?1:0);
