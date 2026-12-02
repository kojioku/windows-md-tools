# Third-party notices

The zips built by this repository contain programs by other authors, under their own licences.
Each zip carries the licence texts under `licenses/`.

| Program | Upstream | Licence | Changes made here |
|---|---|---|---|
| DSSP 3.0.0 (`mkdssp`) | https://github.com/cmbi/hssp (tag 3.0.0) | the licence files in the upstream tree (`COPYING`, `LICENSE_1_0.txt`) | none (built as released) |
| packmol 21.2.1 (`packmol.exe`) | https://github.com/m3g/packmol (tag v21.2.1) | MIT (`LICENSE`) | none (built as released; compiler flags without `-march=native`) |
| GENESIS 2.1.5 analysis tools (`remd_convert.exe`) | https://github.com/genesis-release-r-ccs/genesis (tag v2.1.5) | GNU LGPL v3 (`COPYING`, `COPYING.LESSER`) | none (built as released, without MPI) |
| OpenBLAS (`libopenblas.dll`, LAPACK for GENESIS) | https://github.com/msys2/MINGW-packages | BSD-3-Clause | none |
| PLUMED (`plumed.exe`, `libplumedKernel`) | https://github.com/plumed/plumed2 | GNU LGPL v3 (`COPYING.LESSER`) | one fix to a `configure` check for MinGW (`plumed/patch.sh`); PLUMED's own source unchanged |
| dlfcn-win32 (`dlopen` for the PLUMED kernel, linked in) | https://github.com/dlfcn-win32/dlfcn-win32 | MIT | none |
| GROMACS 2025.5 (`gmx.exe`, shown as `2025.5-moldeck`) | https://ftp.gromacs.org/gromacs/ (release tarball, SHA-256 in `SOURCE_SHA256.txt`) | GNU LGPL v2.1 (`COPYING` in the source) | the PLUMED interface enabled on Windows through dlfcn-win32: one change to `cmake/gmxManagePlumed.cmake` (`gromacs/patch.sh`, shipped as `PATCHES_gromacs.sh`); GROMACS's C++ source unchanged |
| FFTW 3 (`fftw3f.dll`, CPU FFTs of GROMACS) | https://www.fftw.org/ (vcpkg port) | GNU GPL v2 or later | none |
| CUDA runtime (`cufft64_*.dll`, linked from GROMACS) | NVIDIA CUDA Toolkit | NVIDIA CUDA EULA, redistributable files (Attachment A) | none |
| Microsoft Visual C++ runtime (`vcruntime140*.dll`, `msvcp140*.dll`, `vcomp140.dll`) | Visual Studio 2022 | Microsoft redistributable | none |
| packmol-memgen 2026.3.25 (`packmol_memgen` wheel, `packmol-memgen.exe`) | AmberTools 26 rc7, `AmberTools/src/packmol_memgen` (https://ambermd.org/downloads/ambertools26_rc7.tar.bz2, SHA-256 in `SOURCE.txt`) | GNU GPL v2 (`LICENSE`) | a `console_scripts` entry for `packmol-memgen` and quoted program paths in two shell commands (`packmol-memgen/patch.py`, shipped as `PATCHES_packmol_memgen.py`) |
| packmol (the copy inside packmol-memgen) | as above, `packmol_memgen/lib/packmol` | MIT (`LICENSE`) | none (compiler flags without `-march=native`) |
| MEMEMBED v1.13 (`memembed.exe`, inside packmol-memgen) | as above, `packmol_memgen/lib/memembed` | GNU GPL v2 (`LICENSE`: "the Version 2 GNU General Public License") | none (built from its five sources directly, without AmberTools' config.h) |
| PPM3 (`immers.exe`, inside packmol-memgen) | as above, `packmol_memgen/lib/ppm3` | GNU GPL v3 (`license.txt`) | none |
| SMOG 2 (`smog2\`, started by `bin\smog2.bat`) | https://github.com/smog-server/SMOG2 (tag in `SOURCE.txt`) | GNU GPL v2 (`COPYING`) | the Unix commands it runs through the shell (`which java`, `mv`, `rm`, `date`) replaced by Perl's own, the paths in the java command that runs SCM.jar quoted (`smog2/patch.py`, shipped as `PATCHES_smog2.py`) |
| Strawberry Perl, PDL edition (`perl\`, for SMOG 2) | https://github.com/StrawberryPerl/Perl-Dist-Strawberry (release in `DOWNLOADS_SHA256.txt`) | Perl's Artistic License or GPL, and the licences of the bundled modules and libraries (`perl\licenses\`) | none (XML::Validator::Schema added with cpanm) |
| Eclipse Temurin 21 JRE (`jre\`, for SMOG 2's SCM.jar) | https://adoptium.net/ | GNU GPL v2 with the Classpath Exception (`jre\legal\`, copied to `licenses/temurin/`) | none |
| MinGW-w64 / GCC runtime DLLs | https://github.com/msys2/MINGW-packages | per package, listed in `licenses/mingw/DLLS.txt` | none |

Source for every program is available from the upstream URL at the tag recorded in the zip
(`SOURCE-COMMIT.txt`); the build scripts are in this repository.
