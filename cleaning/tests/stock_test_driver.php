<?php
// Driver CLI khusus pengujian lokal. Jangan jalankan melalui web server.
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
if (extension_loaded('mysqli')) { fwrite(STDERR, "Jalankan PHP dengan -n tanpa ekstensi mysqli.\n"); exit(2); }
if (!defined('MYSQLI_ASSOC')) define('MYSQLI_ASSOC', 1);
class mysqli {
    public int $connect_errno = 0;
    public function __construct(...$args) {}
    public function set_charset($charset) { return true; }
    public function prepare($sql) { return new StockTestStatement($sql); }
}
class StockTestStatement {
    private array $params = [];
    private array $rows = [];
    public function __construct(private string $sql) {}
    public function bind_param($types, ...$params) {
        if ($types !== str_repeat('s', count($params))) throw new Exception('Tipe parameter tidak sesuai');
        $this->params = $params;
    }
    public function execute() {
        $p = proc_open([getenv('QA_PYTHON'), getenv('QA_STOCK_SCRIPT'), '--query'],
            [0=>['pipe','r'], 1=>['pipe','w'], 2=>['pipe','w']], $pipes);
        if (!is_resource($p)) throw new Exception('Adapter SQLite gagal dibuka');
        fwrite($pipes[0], json_encode(['sql'=>$this->sql, 'params'=>$this->params], JSON_THROW_ON_ERROR));
        fclose($pipes[0]);
        $out = stream_get_contents($pipes[1]); fclose($pipes[1]);
        $err = stream_get_contents($pipes[2]); fclose($pipes[2]);
        if (proc_close($p) !== 0) throw new Exception($err);
        $this->rows = json_decode($out, true, 512, JSON_THROW_ON_ERROR);
        return true;
    }
    public function get_result() { return $this; }
    public function fetch_all($mode) { return $this->rows; }
    public function close() {}
}
parse_str($argv[1] ?? '', $_GET);
$_SERVER['PHP_SELF'] = '/cleaning/pages/stok.php';
$_SERVER['REQUEST_METHOD'] = 'GET';
session_start();
$_SESSION = ['id_user'=>1, 'username'=>'QA Dummy', 'role'=>'staff'];
require dirname(__DIR__) . '/pages/stok.php';
