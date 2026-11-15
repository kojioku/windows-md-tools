#!/usr/bin/env bash
# Build GENESIS's analysis tools that moldeck needs (remd_convert) with MinGW-w64 gfortran,
# without MPI and without atdyn / spdyn (the MD engines are not needed for the converter, and
# J-OCTA ships a Windows atdyn). Runs from the GENESIS source tree.
set -euo pipefail
[ -x configure ] || ./bootstrap
./configure --disable-mpi --disable-openmp FC=gfortran CC=gcc \
    LAPACK_LIBS="-lopenblas" > ../configure.log 2>&1 || { tail -40 ../configure.log; exit 1; }
# configure picks -march=native, which targets the CI runner's CPU: replace it, as for packmol
find src -name Makefile -exec sed -i 's/-march=native//g' {} +
make -C src/lib -j2
make -C src/analysis/libana -j2
make -C src/analysis/converter/remd_convert -j2
P="$(cygpath -u "$GENESIS_PREFIX")"
mkdir -p "$P/bin"
cp src/analysis/converter/remd_convert/remd_convert.exe "$P/bin/"
