<?php
if (PHP_SAPI !== 'cli') { http_response_code(403); exit; }
require __DIR__ . '/../../cleaning/middleware/auth.php';
$cases = [
    ['Tanpa peran', [], false],
    ['Staff', ['role' => 'staff'], false],
    ['Admin', ['role' => 'admin'], true],
    ['Peran di luar daftar', ['role' => 'tamu'], false],
];
$fail = 0;
foreach ($cases as $index => [$label, $session, $expected]) {
    $_SESSION = $session;
    $actual = isAdmin();
    $status = $expected === $actual ? 'PASS' : 'FAIL';
    echo json_encode(['ID' => 'ROLE-' . ($index + 1), 'Kasus' => $label,
        'Expected' => $expected, 'Actual' => $actual, 'Status' => $status], JSON_THROW_ON_ERROR) . PHP_EOL;
    if ($status === 'FAIL') { ++$fail; }
}
exit($fail > 0 ? 1 : 0);
