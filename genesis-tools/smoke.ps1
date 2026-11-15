# Smoke test for the packaged remd_convert, run from PowerShell with MSYS2 NOT on PATH:
# GENESIS's own regression test test_remd_convert/APP (4 replicas of the APP REMD run shipped
# in the GENESIS source, converted by parameter). The energy log of parameter 3 must equal
# the test's reference (param3.log.ref, from the GENESIS developers' Linux runs).
param([string]$Prefix, [string]$Src, [string]$Out = "smoke-out")
$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force -Path $Out | Out-Null
$env:PATH = "$Prefix\bin;C:\Windows\System32;C:\Windows"
$exe = Join-Path $Prefix "bin\remd_convert.exe"
$test = Join-Path $Src "tests\regression_test\test_analysis\test_remd_convert\APP"
Push-Location $test
try {
    & $exe inp > remd_convert.log 2>&1
    $rc = $LASTEXITCODE
} finally { Pop-Location }
foreach ($pat in @("remd_convert.log", "param*.log", "param*.dcd")) {
    Copy-Item -Path (Join-Path $test $pat) -Destination $Out -ErrorAction SilentlyContinue
}
if ($rc -ne 0) { throw "remd_convert exited with ${rc}: $(Get-Content (Join-Path $test 'remd_convert.log') -Raw)" }
$got = Get-Content (Join-Path $test "param3.log")
$ref = Get-Content (Join-Path $test "param3.log.ref")
$diff = Compare-Object $got $ref
if ($diff) { $diff | Out-String | Write-Host; throw "param3.log differs from param3.log.ref" }
Write-Host "remd_convert: param3.log equals param3.log.ref ($($got.Count) lines)"
