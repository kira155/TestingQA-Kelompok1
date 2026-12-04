<?php
// Test only. Never use production. Empty database required before seed.
if (PHP_SAPI !== 'cli') { http_response_code(403); exit(2); }
if (!extension_loaded('mysqli') || getenv('CLEANING_DB_NAME') !== 'cleaning_qa_test' || !in_array(getenv('CLEANING_DB_HOST') ?: 'localhost', ['127.0.0.1','localhost','::1'], true)) {
    fwrite(STDERR, "BLOCKED: mysqli, local host and cleaning_qa_test required\n"); exit(2);
}
mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
require __DIR__.'/../../cleaning/config/db.php';
$mode=$argv[1]??'';
if ($mode==='seed') {
    foreach (['barang','transaksi','permintaan','users'] as $t) {
        if ((int)$conn->query("SELECT COUNT(*) AS n FROM `$t`")->fetch_assoc()['n'] !== 0) { fwrite(STDERR,"BLOCKED: nonempty $t\n"); exit(2); }
    }
    $pw=getenv('QA_FIXTURE_PASSWORD'); if (!$pw || strlen($pw)<12) exit(2);
    $hash=password_hash($pw,PASSWORD_DEFAULT);
    $conn->begin_transaction();
    try {
        $st=$conn->prepare("INSERT INTO users(username,password,role) VALUES (?,?,'staff')");
        foreach (['qa_staff_a','qa_staff_b'] as $u) { $st->bind_param('ss',$u,$hash); $st->execute(); }
        $st->close();
        $conn->query("INSERT INTO barang(nama_barang,kategori,satuan,harga_barang,stok_awal,stok_sekarang) VALUES ('QA Request','chemical','pcs',1000,10,10),('QA Out','peralatan','pcs',2000,10,10),('QA Race','chemical','pcs',1000,5,5)");
        $conn->commit();
    } catch (Throwable $e) { $conn->rollback(); throw $e; }
} elseif ($mode!=='snapshot') { exit(2); }
$data=[];
foreach (['barang','transaksi','permintaan'] as $t) $data[$t]=$conn->query("SELECT * FROM `$t` ORDER BY 1")->fetch_all(MYSQLI_ASSOC);
$data['users']=$conn->query('SELECT id_user,username,role FROM users ORDER BY id_user')->fetch_all(MYSQLI_ASSOC);
echo json_encode($data,JSON_THROW_ON_ERROR).PHP_EOL;
