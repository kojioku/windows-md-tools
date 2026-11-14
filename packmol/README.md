# packmol for Windows

`bin/packmol.exe` with the MinGW-w64 runtime DLLs it needs. No installation: put `bin/` on PATH
or call the program by its full path.

    packmol < input.inp

Built from https://github.com/m3g/packmol (tag v21.2.1 by default, the version conda-forge
gives on Linux; the commit is in `SOURCE-COMMIT.txt`) with gfortran, unmodified. The
Makefile's `-march=native` is replaced by `-O3 -funroll-loops`, so the binary runs on any
x86-64 CPU rather than only on CPUs like the build machine's.

Unofficial build, no warranty. Licences: `licenses/` and `NOTICE.md`.

Smoke test (`data/mixture.inp`): 200 waters and 10 methanols in a 20 A cube, tolerance 2.0 A,
seed 1234567. `compare.py` checks an output (660 atoms, closest contact between molecules at
least 2.0 A, inside the cube) and, given a second file, reports the largest coordinate
difference. `data/mixture_linux_21.2.1.pdb` is the output of packmol 21.2.1 (conda-forge,
Linux) for the same input: closest contact 2.148 A.
