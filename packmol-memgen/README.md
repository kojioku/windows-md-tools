# packmol-memgen for Windows

AmberTools 26 rc7's packmol-memgen (2026.3.25) as a Windows wheel, with its three programs built
for Windows inside it: packmol (the copy it bundles), MEMEMBED (`memembed.exe`, orientation in the
membrane) and PPM3 (`immers.exe`). MinGW-w64 runtime DLLs sit next to each program.

    pip install --no-deps packmol_memgen-2026.3.25-py3-none-win_amd64.whl
    pip install numba gemmi pdb2pqr pandas scipy matplotlib      # its Python dependencies
    packmol-memgen --available_lipids

Python 3.8-3.12 (the package's own limit). Built by `.github/workflows/packmol-memgen.yml`, which
also builds the same source on Linux and compares the two on `smoke_cases.txt` (`compare.py`).

Changes to the upstream source, all in `patch.py` (shipped as `PATCHES_packmol_memgen.py`):

- a `console_scripts` entry, so that pip makes `packmol-memgen.exe` (the upstream script has no
  extension and cannot be started on Windows);
- the paths of `memembed` and `immers` quoted in the two shell commands that run them (a path
  with a space would split).

Licences: packmol-memgen GPL-2.0, MEMEMBED GPL-2.0, PPM3 GPL-3.0, packmol MIT, MinGW DLLs as in
`licenses/mingw/DLLS.txt`; the same texts and NOTICE.md are inside the wheel too
(`packmol_memgen/licenses_windows/`), since the wheel is what reaches an environment. Source: the
AmberTools tarball named in `SOURCE.txt`.
