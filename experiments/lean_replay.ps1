<#
lean_replay.ps1 -- Standard-of-truth check for a core-Lean file (2026-12-19 rules):
  1. compile to .olean in a fresh scratch dir (capped 4 GB / 25%),
  2. print axioms of the named theorems (must be a subset of propext, Classical.choice, Quot.sound),
  3. grep for sorry / admit / axiom declarations,
  4. leanchecker replay of the module (capped).
Usage (cwd = experiments):
  pwsh -NoProfile -File lean_replay.ps1 lean\File.lean thm1,thm2
Dependencies: other modules in experiments\lean imported by File are compiled first if listed in $env:REPLAY_DEPS (comma list of module names).
#>
param([string]$File, [string]$Theorems)
$ErrorActionPreference = "Stop"
$tc = "C:\Users\majdoub\.elan\toolchains\leanprover--lean4---v4.35.0"
$cap = Join-Path $PSScriptRoot "run_capped.ps1"
$mod = [IO.Path]::GetFileNameWithoutExtension($File)
$sp = "C:\Users\majdoub\AppData\Local\Temp\claude\s\860366342770\scratchpad\replay_$mod"
if (Test-Path $sp) { Remove-Item -Recurse -Force $sp }
New-Item -ItemType Directory -Force $sp | Out-Null
$env:LEAN_PATH = "$sp;$tc\lib\lean"
$src = (Resolve-Path $File).Path
$dir = Split-Path $src
# forbidden tokens
$bad = Select-String -Path $src -Pattern '\bsorry\b|\badmit\b|^\s*axiom\s' -CaseSensitive
if ($bad) { "FAIL: forbidden token:"; $bad; exit 2 }
# dependencies
if ($env:REPLAY_DEPS) {
  foreach ($d in $env:REPLAY_DEPS.Split(',')) {
    Copy-Item (Join-Path $dir "$d.lean") "$sp\$d.lean"
    Push-Location $sp
    pwsh -NoProfile -File $cap --mem=4 --cpu=25 --timeout=1200 "$tc\bin\lean.exe" -o "$d.olean" "$d.lean"
    if ($LASTEXITCODE -ne 0) { Pop-Location; "FAIL: dep $d"; exit 3 }
    Pop-Location
  }
}
Copy-Item $src "$sp\$mod.lean"
Push-Location $sp
pwsh -NoProfile -File $cap --mem=4 --cpu=25 --timeout=1200 "$tc\bin\lean.exe" -o "$mod.olean" "$mod.lean"
if ($LASTEXITCODE -ne 0) { Pop-Location; "FAIL: compile"; exit 4 }
# axioms
$ax = "import $mod`n" + (($Theorems.Split(',') | ForEach-Object { "#print axioms $_" }) -join "`n")
Set-Content "$sp\AxCheck.lean" $ax
$axout = & "$tc\bin\lean.exe" "AxCheck.lean" 2>&1 | Out-String
$axout
if ($axout -match 'sorryAx' -or $axout -match 'error') { Pop-Location; "FAIL: axioms"; exit 5 }
foreach ($line in ($axout -split "`n")) {
  if ($line -match "depends on axioms: \[(.*)\]") {
    foreach ($a in $Matches[1].Split(',')) { if (@('propext','Classical.choice','Quot.sound') -notcontains $a.Trim()) { Pop-Location; "FAIL: nonstandard axiom $a"; exit 6 } }
  }
}
pwsh -NoProfile -File $cap --mem=4 --cpu=25 --timeout=1200 "$tc\bin\leanchecker.exe" $mod
if ($LASTEXITCODE -ne 0) { Pop-Location; "FAIL: leanchecker"; exit 7 }
Pop-Location
"REPLAY PASSED: $mod (compile, axioms standard, no sorry, leanchecker)"
