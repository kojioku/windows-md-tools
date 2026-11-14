# Smoke test for the packaged packmol, run from PowerShell with MSYS2 NOT on PATH (as on a
# user's machine): `packmol < mixture.inp` (200 waters + 10 methanols in a 20 A cube, seed
# 1234567, the test of packmol/README.md) must end with "Success!" and write 660 atoms.
# The comparison with the Linux build (packmol/compare.py) is run on the downloaded output.
param([string]$Prefix, [string]$Out = "smoke-out")
$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force -Path $Out | Out-Null
$env:PATH = "$Prefix\bin;C:\Windows\System32;C:\Windows"
$exe = Join-Path $Prefix "bin\packmol.exe"
Copy-Item (Join-Path $PSScriptRoot "data\water.pdb"), (Join-Path $PSScriptRoot "data\methanol.pdb"),
          (Join-Path $PSScriptRoot "data\mixture.inp") $Out
Push-Location $Out
try {
    Get-Content mixture.inp -Raw | & $exe > packmol.log 2>&1
    $rc = $LASTEXITCODE
} finally { Pop-Location }
$log = Get-Content "$Out\packmol.log" -Raw
if ($rc -ne 0) { throw "packmol exited with $rc" }
if ($log -notmatch 'Success!') { throw "no 'Success!' in the log" }
$n = (Select-String -Path "$Out\mixture.pdb" -Pattern '^(ATOM  |HETATM)').Count
Write-Host "packmol: Success!, $n atoms"
if ($n -ne 660) { throw "expected 660 atoms, got $n" }
