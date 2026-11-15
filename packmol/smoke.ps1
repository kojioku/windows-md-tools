# Smoke test for the packaged packmol, run from PowerShell with MSYS2 NOT on PATH (as on a
# user's machine): `packmol < mixture.inp` (200 waters + 10 methanols in a 20 A cube, seed
# 1234567, the test of packmol/README.md) must end with "Success!" and write 660 atoms with
# LF inputs; the same with CRLF inputs is run and reported (crlf_result.txt).
# The comparison with the Linux build (packmol/compare.py) is run on the downloaded output.
param([string]$Prefix, [string]$Out = "smoke-out")
$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force -Path $Out | Out-Null
$Out = (Resolve-Path $Out).Path
$env:PATH = "$Prefix\bin;C:\Windows\System32;C:\Windows"
$exe = Join-Path $Prefix "bin\packmol.exe"

function Run-Packmol([string]$Dir, [string]$Eol) {
    # The inputs with the given line ends (git may check them out with CRLF; a caller on
    # Windows writing text files gives CRLF too), stdin from the file itself, as a caller's
    # subprocess(stdin=open(...)) gives it. Piped from PowerShell (Get-Content | packmol.exe)
    # packmol stopped with SIGSEGV while reading the input (run 43672016937).
    New-Item -ItemType Directory -Force -Path $Dir | Out-Null
    foreach ($f in @("water.pdb", "methanol.pdb", "mixture.inp")) {
        $text = [IO.File]::ReadAllText((Join-Path $PSScriptRoot "data\$f")) -replace "`r`n", "`n"
        if ($Eol -eq "crlf") { $text = $text -replace "`n", "`r`n" }
        [IO.File]::WriteAllText((Join-Path $Dir $f), $text)
    }
    $p = Start-Process -FilePath $exe -WorkingDirectory $Dir `
         -RedirectStandardInput (Join-Path $Dir "mixture.inp") `
         -RedirectStandardOutput (Join-Path $Dir "packmol.log") `
         -RedirectStandardError (Join-Path $Dir "packmol.err") -NoNewWindow -Wait -PassThru
    $log = Get-Content (Join-Path $Dir "packmol.log") -Raw
    $pdb = Join-Path $Dir "mixture.pdb"
    $n = if (Test-Path $pdb) { (Select-String -Path $pdb -Pattern '^(ATOM  |HETATM)').Count } else { 0 }
    return @{ rc = $p.ExitCode; ok = ($p.ExitCode -eq 0 -and $log -match 'Success!' -and $n -eq 660); n = $n }
}

$lf = Run-Packmol (Join-Path $Out "lf") "lf"
Write-Host "packmol, LF inputs: exit $($lf.rc), $($lf.n) atoms"
$crlf = Run-Packmol (Join-Path $Out "crlf") "crlf"
"exit $($crlf.rc), $($crlf.n) atoms, ok=$($crlf.ok)" | Set-Content (Join-Path $Out "crlf_result.txt")
Write-Host "packmol, CRLF inputs: exit $($crlf.rc), $($crlf.n) atoms (reported, not required)"
if (-not $lf.ok) { throw "packmol with LF inputs failed (exit $($lf.rc), $($lf.n) atoms)" }
