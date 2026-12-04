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
 } elseif ($mode==='pending-seed') {
    // Hanya dipanggil setelah skenario integrasi utama, di DB sementara.
    $user=(int)$conn->query("SELECT id_user FROM users WHERE username='qa_staff_a'")->fetch_assoc()['id_user'];
    $item=(int)$conn->query("SELECT id_barang FROM barang WHERE nama_barang='QA Out'")->fetch_assoc()['id_barang'];
    $conn->begin_transaction();
    try {
        $ids=[];
        for ($i=0;$i<65;$i++) {
            $qty=$i===0?5:2;
            $conn->query("INSERT INTO permintaan(id_barang,id_user,qty,estimasi_harga,estimasi_total,tanggal,keterangan) VALUES ($item,$user,$qty,2000,".($qty*2000).",CURDATE(),'QA pending fixture')");
            $ids[]=$conn->insert_id;
        }
        foreach ([$ids[0],$ids[64]] as $id) {
            $conn->query("INSERT INTO transaksi(id_barang,id_user,jenis,qty,harga_satuan,total_harga,tanggal,notes) VALUES ($item,$user,'masuk',2,2000,4000,CURDATE(),'REQ-$id | QA fixture')");
        }
        $conn->commit();
    } catch (Throwable $e) { $conn->rollback(); throw $e; }
} elseif ($mode==='admin-check') {
    $st=$conn->prepare("SELECT role,password FROM users WHERE username=?");
    $username=getenv('CLEANING_ADMIN_USER'); $st->bind_param('s',$username); $st->execute(); $row=$st->get_result()->fetch_assoc();
    echo json_encode(['role'=>$row['role']??null,'hash_ok'=>$row && $row['password']!==getenv('CLEANING_ADMIN_PASSWORD') && password_verify(getenv('CLEANING_ADMIN_PASSWORD'),$row['password'])],JSON_THROW_ON_ERROR).PHP_EOL;
    exit;
} elseif ($mode!=='snapshot') { exit(2); }
$data=[];
foreach (['barang','transaksi','permintaan'] as $t) $data[$t]=$conn->query("SELECT * FROM `$t` ORDER BY 1")->fetch_all(MYSQLI_ASSOC);
$data['users']=$conn->query('SELECT id_user,username,role FROM users ORDER BY id_user')->fetch_all(MYSQLI_ASSOC);
echo json_encode($data,JSON_THROW_ON_ERROR).PHP_EOL;
