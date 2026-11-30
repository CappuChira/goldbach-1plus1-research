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
  'D:/w7a'
)
$env:LEAN_PATH = ($paths -join ';')
Set-Location 'D:\w7a'
$sw = [System.Diagnostics.Stopwatch]::StartNew()
& lean -o 'AxiomCheck.olean' 'AxiomCheck.lean' 2>&1 | Tee-Object -FilePath 'D:\w7a\axiomcheck.log'
$code = $LASTEXITCODE
$sw.Stop()
Write-Output "EXITCODE=$code"
Write-Output "WALL_SECONDS=$([math]::Round($sw.Elapsed.TotalSeconds,1))"
