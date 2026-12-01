#!/usr/bin/env bash
# Build packmol-memgen's three programs from their own sources, unchanged, into the package's lib/
# (where packmol_memgen looks for them first). Runs in AmberTools/src/packmol_memgen, on Linux
# (gcc/gfortran) and in MSYS2 UCRT64 (MinGW-w64): no -march=native, so the binary does not stop
# on an older CPU than the runner's. Without OpenMP (MSYS2's gcc 16 has no libgomp to link; the Linux build matches).
set -euo pipefail
L=packmol_memgen/lib
EXE=""; case "$(uname -s)" in MINGW*|MSYS*) EXE=.exe ;; esac

# packmol (Fortran), packmol_memgen's bundled copy; -j1: its Makefile does not order the modules (strlength.o needs input.mod)
( cd $L/packmol && make FORTRAN=gfortran FLAGS="-O3 -ffast-math -funroll-loops" -j1 >/dev/null )
test -f "$L/packmol/packmol$EXE"

# MEMEMBED (C++): its Makefile includes AmberTools' config.h, so the five sources directly
mkdir -p $L/memembed/bin
g++ -O3 -std=c++11 -ffast-math -fvisibility=hidden -I$L/memembed/src \
    $L/memembed/src/pdb.cpp $L/memembed/src/ga.cpp $L/memembed/src/direct.cpp \
    $L/memembed/src/grid.cpp $L/memembed/src/main.cpp -o "$L/memembed/bin/memembed$EXE" -lpthread

# PPM3 (Fortran): immers, the objects of its Makefile
( cd $L/ppm3 && gfortran -O -o "immers$EXE" opm.f min.f rmsd.f solva.f readpdb.f read_small.f \
    watface.f tilting.f locate.f profile.f hbcor.f deftm.f orient.f find_segm.f )
ls -la "$L/packmol/packmol$EXE" "$L/memembed/bin/memembed$EXE" "$L/ppm3/immers$EXE"
