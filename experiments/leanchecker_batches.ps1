<#
leanchecker_batches.ps1 -- replay every module of a built Lake project through the Lean kernel with `leanchecker`
(the environment-hacking detector that ships with the toolchain), in small batches, logging per batch.
Run it INSIDE run_capped so the whole tree is capped, e.g. (from the project dir):
  pwsh -NoProfile -File run_capped.ps1 --mem=4 --cpu=25 --timeout=14400 pwsh -NoProfile -File leanchecker_batches.ps1 LAKE MODLIST LOG [BATCH]
MODLIST: one module name per line. Non-fresh mode: each module's own constants are replayed into the environment
built from its imports (Mathlib itself is not re-checked).
#>
$Lake = $args[0]; $ModList = $args[1]; $Log = $args[2]; $Batch = 4
if ($args.Count -ge 4) { $Batch = [int]$args[3] }
$mods = @(Get-Content $ModList | Where-Object { $_.Trim() -ne "" })
"start $(Get-Date -Format s) modules=$($mods.Count) batch=$Batch" | Out-File $Log -Encoding utf8
$fail = 0
for ($i = 0; $i -lt $mods.Count; $i += $Batch) {
  $chunk = @($mods[$i..([Math]::Min($i + $Batch, $mods.Count) - 1)])
  $out = & $Lake env leanchecker @chunk 2>&1 | Out-String
  $code = $LASTEXITCODE
  $tag = if ($code -eq 0) { 'OK' } else { $fail++; 'FAIL' }
  "$tag [$i] exit=$code $(Get-Date -Format s) :: $($chunk -join ' ')" | Out-File $Log -Append -Encoding utf8
  if ($code -ne 0) { $out | Out-File $Log -Append -Encoding utf8 }
}
"done $(Get-Date -Format s) failures=$fail" | Out-File $Log -Append -Encoding utf8
