<?php
// Pure stock classification; shared with the unit runner.
function statusStok(int $stok): array {
    if ($stok <= 0) return ['label' => 'Habis', 'class' => 'danger', 'filter' => 'habis'];
    if ($stok <= 4) return ['label' => 'Menipis', 'class' => 'warning', 'filter' => 'menipis'];
    return ['label' => 'Cukup', 'class' => 'success', 'filter' => 'cukup'];
}
