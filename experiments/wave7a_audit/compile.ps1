$ErrorActionPreference = 'Continue'
$pkg = 'D:/hajimi/goldbach-work/lean/.lake/packages'
$paths = @(
  'D:/hajimi/goldbach-work/lean/.lake/build/lib/lean',
  "$pkg/mathlib/.lake/build/lib/lean",
  "$pkg/batteries/.lake/build/lib/lean",
  "$pkg/aesop/.lake/build/lib/lean",
  "$pkg/Qq/.lake/build/lib/lean",
  "$pkg/proofwidgets/.lake/build/lib/lean",
  "$pkg/importGraph/.lake/build/lib/lean",
  "$pkg/LeanSearchClient/.lake/build/lib/lean",
  "$pkg/plausible/.lake/build/lib/lean",
  "$pkg/Cli/.lake/build/lib/lean",
  'D:/w7a'
)
foreach ($p in $paths) {
  $win = $p -replace '/', '\'
  if (-not (Test-Path $win)) { Write-Output "MISSING: $p" }
}
$env:LEAN_PATH = ($paths -join ';')
Write-Output "LEAN_PATH=$env:LEAN_PATH"
Set-Location 'D:\w7a'
$sw = [System.Diagnostics.Stopwatch]::StartNew()
& lean -o 'Conjectures\Goldbach\FrontierNoSiegelZero.olean' 'Conjectures\Goldbach\FrontierNoSiegelZero.lean' 2>&1 | Tee-Object -FilePath 'D:\w7a\compile.log'
$code = $LASTEXITCODE
$sw.Stop()
Write-Output "EXITCODE=$code"
Write-Output "WALL_SECONDS=$([math]::Round($sw.Elapsed.TotalSeconds,1))"
