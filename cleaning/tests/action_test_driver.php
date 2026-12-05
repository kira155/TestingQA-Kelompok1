<?php
// Driver CLI untuk action PHP asli. Database palsu di memori, bukan MySQL.
if (PHP_SAPI !== 'cli' || extension_loaded('mysqli')) exit(2);
class mysqli {
    public $connect_errno=0, $error='', $state, $snapshot, $events=[];
    function __construct(...$args) { $this->state=$GLOBALS['fixture']; }
    function set_charset($x) { return true; }
    function begin_transaction() { $this->snapshot=$this->state; $this->events[]='begin'; }
    function commit() { $this->events[]='commit'; }
    function rollback() { $this->state=$this->snapshot; $this->events[]='rollback'; }
    function prepare($sql) { return new QAStatement($this,$sql); }
    function query($sql) { $s=$this->prepare($sql); $s->execute(); return $s; }
}
class QAStatement {
    private $p=[], $rows=[];
    function __construct(private mysqli $db,private string $sql) {}
    function bind_param($types,...$p) { if(strlen($types)!==count($p)) throw new Exception('bind count'); $this->p=$p; }
    function get_result(){return $this;}
    function fetch_assoc(){return array_shift($this->rows);}
    function close(){}
    function execute(){
        $s=&$this->db->state; $p=$this->p; $q=preg_replace('/\s+/',' ',trim($this->sql));
        $this->db->events[]=$q;
<<<<<<< HEAD
        if ($q === 'SELECT harga_barang FROM barang WHERE id_barang = ?') {
            $this->rows=isset($s['barang'][$p[0]])?[$s['barang'][$p[0]]]:[];
        } elseif (preg_match('/^SELECT harga_barang FROM barang WHERE id_barang = (-?\d+)$/',$q,$m)) {
=======
        if (preg_match('/^SELECT harga_barang FROM barang WHERE id_barang = (-?\d+)$/',$q,$m)) {
>>>>>>> 6177fd940adc44e116fe747c92a944656bbaf2c0
            $this->rows=isset($s['barang'][$m[1]])?[$s['barang'][$m[1]]]:[];
        } elseif(str_starts_with($q,'SELECT harga_barang, stok_sekarang FROM barang')) {
            $this->rows=isset($s['barang'][$p[0]])?[$s['barang'][$p[0]]]:[];
        } elseif(str_starts_with($q,'SELECT p.id_barang, p.qty AS diminta')) {
            $r=$s['permintaan'][$p[0]]??null;
            $this->rows=$r?[['id_barang'=>$r['id_barang'],'diminta'=>$r['qty'],'harga_barang'=>$s['barang'][$r['id_barang']]['harga_barang']]]:[];
        } elseif(str_starts_with($q,'SELECT COALESCE(SUM(qty)') || str_starts_with($q,'SELECT COUNT(*) AS n')) {
            $sum=0; $count=0; $isSum=str_contains($q,'SUM(qty)');
            foreach($s['transaksi'] as $t) {
                $ref=$p[$isSum?1:0]; $pattern=$p[$isSum?2:1];
                if ($t['jenis']==='masuk' && (!$isSum||$t['id_barang']==$p[0]) && ($t['notes']===$ref || str_starts_with($t['notes'],substr($pattern,0,-1)))) {$sum+=$t['qty'];$count++;}
            }
            $this->rows=[$isSum?['total'=>$sum]:['n'=>$count]];
        } elseif(str_starts_with($q,'INSERT INTO permintaan')) {
            if (!isset($s['barang'][$p[0]])) { $this->db->error='foreign key'; return false; }
            $s['permintaan'][]=array_combine(['id_barang','id_user','qty','estimasi_harga','estimasi_total','tanggal','keterangan'],$p);
        } elseif(str_starts_with($q,'INSERT INTO transaksi')) {
            if(!empty($s['fail_insert'])) throw new Exception('Simulasi insert gagal');
            if(str_contains($q,"'masuk'")) array_splice($p,2,0,['masuk']);
            $r=array_combine(['id_barang','id_user','jenis','qty','harga_satuan','total_harga','tanggal','notes'],$p);
            $s['transaksi'][]=$r;
            // Simulasi efek trigger saldo; tidak menguji trigger MySQL asli.
            $s['barang'][$r['id_barang']]['stok_sekarang']+=($r['jenis']==='masuk'?1:-1)*$r['qty'];
        } elseif(str_starts_with($q,'DELETE FROM permintaan')) { unset($s['permintaan'][$p[0]]); }
        elseif(preg_match('/^SELECT id_barang FROM transaksi WHERE id_transaksi = (\d+)$/',$q,$m)) { $this->rows=isset($s['transaksi'][$m[1]])?[$s['transaksi'][$m[1]]]:[]; }
        elseif(preg_match('/^DELETE FROM transaksi WHERE id_transaksi = (\d+)$/',$q,$m)) {
            $r=$s['transaksi'][$m[1]]; $s['barang'][$r['id_barang']]['stok_sekarang']-=($r['jenis']==='masuk'?1:-1)*$r['qty']; unset($s['transaksi'][$m[1]]);
        } else throw new Exception('Query belum didukung: '.$q);
        return true;
    }
}
$input=json_decode(stream_get_contents(STDIN),true,512,JSON_THROW_ON_ERROR);
$fixture=$input['state'];
session_start(); $_SESSION=['id_user'=>1,'role'=>$input['role']??'staff','login_time'=>time(),'cleaning_csrf'=>'qa-token']; session_write_close();
$_SERVER['REQUEST_METHOD']=$input['method']??'POST'; $_POST=$input['post'];
register_shutdown_function(function(){global $conn; echo "\nQA_RESULT=".json_encode(['flash'=>$_SESSION['flash']??null,'state'=>$conn->state??null,'events'=>$conn->events??[],'http'=>http_response_code()],JSON_THROW_ON_ERROR)."\n";});
$target=$input['target']; if(!in_array($target,['permintaan','transaksi'],true)) exit(2);
require dirname(__DIR__).'/actions/'.$target.'_action.php';
