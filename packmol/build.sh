#!/usr/bin/env bash
# Build packmol with MinGW-w64 gfortran. The Makefile's -march=native is replaced: on a CI
# runner it would target that runner's CPU, and the binary could stop on a user's older one.
set -euo pipefail
make FORTRAN=gfortran FLAGS="-O3 -funroll-loops" -j2
P="$(cygpath -u "$PACKMOL_PREFIX")"
mkdir -p "$P/bin"
cp packmol.exe "$P/bin/"
