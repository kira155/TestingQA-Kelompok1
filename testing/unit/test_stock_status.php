<?php
if (PHP_SAPI !== 'cli') { http_response_code(403); exit(2); }
require __DIR__.'/../../cleaning/includes/stock_status.php';
require __DIR__.'/../../cleaning/includes/csrf.php';
$rows=[];
function check($id,$expected,$actual) { global $rows; $rows[]=[$id,$expected,$actual,$expected===$actual?'PASS':'FAIL']; }
foreach ([-1=>'habis',0=>'habis',1=>'menipis',4=>'menipis',5=>'cukup',100=>'cukup'] as $n=>$e) {
    $labels=['habis'=>['label'=>'Habis','class'=>'danger','filter'=>'habis'],'menipis'=>['label'=>'Menipis','class'=>'warning','filter'=>'menipis'],'cukup'=>['label'=>'Cukup','class'=>'success','filter'=>'cukup']];
    check('UNIT-STOCK-'.$n,$labels[$e],statusStok($n));
}
$_SESSION=[];$first=cleaning_csrf_token();check('UNIT-CSRF-01',true,(bool)preg_match('/^[a-f0-9]{64}$/D',$first));check('UNIT-CSRF-02',true,$first===cleaning_csrf_token());$_SESSION=[];$second=cleaning_csrf_token();check('UNIT-CSRF-03',true,$first!==$second);
foreach($rows as $r) { if(str_starts_with($r[0],'UNIT-CSRF')) { $r[1]=(bool)$r[1];$r[2]=(bool)$r[2]; } echo json_encode($r,JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL; }
$n=count(array_filter($rows,fn($r)=>$r[3]==='PASS'));echo "TOTAL ".count($rows)." PASS $n FAIL ".(count($rows)-$n).PHP_EOL;exit($n!==count($rows)?1:0);
