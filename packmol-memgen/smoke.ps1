# Run smoke_cases.txt with the installed packmol-memgen.exe, without MSYS2 on PATH.
param([string]$Out = "smoke-out", [string]$Examples)
$ErrorActionPreference = "Stop"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
New-Item -ItemType Directory -Force $Out | Out-Null
$Out = (Resolve-Path $Out).Path
$fail = 0
foreach ($line in Get-Content "$here\smoke_cases.txt") {
  if ($line -match '^\s*#' -or $line.Trim() -eq "") { continue }
  $name, $argline = $line.Split("|", 2) | ForEach-Object { $_.Trim() }
  $dir = Join-Path $Out $name; New-Item -ItemType Directory -Force $dir | Out-Null
  Push-Location $dir
  if ($argline -like "*3o7qA.pdb*") { Copy-Item (Join-Path $Examples "3o7qA.pdb") . }
  $p = Start-Process -FilePath "packmol-memgen.exe" -ArgumentList $argline -NoNewWindow -Wait -PassThru `
       -RedirectStandardOutput run.log -RedirectStandardError run.err
  Set-Content rc.txt $p.ExitCode
  Pop-Location
  Write-Host "${name}: rc=$($p.ExitCode)"
  if ($p.ExitCode -ne 0) { $fail = 1; Get-Content (Join-Path $dir "run.err") -Tail 30 }
}
exit $fail
