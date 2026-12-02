"""Write bin\\smog2.bat and bin\\smog_<tool>.bat for the Windows package (what configure.smog2's
bash wrappers do: set PERL5LIB / SMOG_PATH / perl4smog and run the Perl script), with the bundled
Perl and Java first on PATH. Usage: python make_wrappers.py <package root> <tool> ..."""
import pathlib
import sys

root = pathlib.Path(sys.argv[1])
(root / "bin").mkdir(parents=True, exist_ok=True)
HEAD = (
    "@echo off\r\n"
    "rem SMOG 2 for Windows (windows-md-tools): the bundled Perl and Java, then SMOG 2's Perl script.\r\n"
    "setlocal\r\n"
    "rem the 8.3 short form of the package folder: Perl reads its arguments in the ANSI code page,\r\n"
    "rem where a folder name in another script (Japanese on an English Windows) turns into ?\r\n"
    "for %%I in (\"%~dp0..\") do set \"SMOG_ROOT=%%~sfI\"\r\n"
    "set \"SMOG_PATH=%SMOG_ROOT%\\smog2\"\r\n"
    "set \"PERL5LIB=%SMOG_PATH%\\src\"\r\n"
    "set \"PERLLIB=%SMOG_PATH%\\src\"\r\n"
    "set \"perl4smog=%SMOG_ROOT%\\perl\\perl\\bin\\perl.exe\"\r\n"
    "set \"PATH=%SMOG_ROOT%\\jre\\bin;%SMOG_ROOT%\\perl\\perl\\bin;%SMOG_ROOT%\\perl\\c\\bin;%PATH%\"\r\n")
(root / "bin" / "smog2.bat").write_bytes(
    (HEAD + "\"%perl4smog%\" \"%SMOG_PATH%\\src\\smogv2\" %*\r\nexit /b %ERRORLEVEL%\r\n").encode("ascii"))
for tool in sys.argv[2:]:
    (root / "bin" / ("smog_%s.bat" % tool)).write_bytes(
        (HEAD + "\"%%perl4smog%%\" \"%%SMOG_PATH%%\\src\\tools\\%s\" %%*\r\nexit /b %%ERRORLEVEL%%\r\n" % tool)
        .replace("%%", "%").encode("ascii"))
print("wrote", sorted(p.name for p in (root / "bin").glob("*.bat")))
