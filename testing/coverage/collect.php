<?php
// Optional Xdebug capture, injected only by isolated integration runner.
if (!in_array(PHP_SAPI, ['cli','cli-server'], true)) { http_response_code(403); exit(2); }
$dir = getenv('QA_COVERAGE_DIR');
if (!$dir || !is_dir($dir) || !function_exists('xdebug_start_code_coverage')) {
    throw new RuntimeException('Coverage requested but directory or Xdebug unavailable.');
}
xdebug_set_filter(XDEBUG_FILTER_CODE_COVERAGE, XDEBUG_PATH_INCLUDE, [realpath(__DIR__.'/../../cleaning').DIRECTORY_SEPARATOR]);
xdebug_start_code_coverage(XDEBUG_CC_UNUSED | XDEBUG_CC_DEAD_CODE | XDEBUG_CC_BRANCH_CHECK);
register_shutdown_function(static function () use ($dir) {
    $data = xdebug_get_code_coverage();
    xdebug_stop_code_coverage();
    if (file_put_contents($dir.'/'.bin2hex(random_bytes(12)).'.json', json_encode($data, JSON_THROW_ON_ERROR), LOCK_EX) === false) {
        error_log('QA coverage write failed');
    }
});
