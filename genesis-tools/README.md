# GENESIS analysis tools for Windows (remd_convert)

`bin/remd_convert.exe` with the MinGW-w64 runtime DLLs it needs. No installation: put `bin/`
on PATH or call the program by its full path.

    remd_convert control.inp

`remd_convert` reorders the trajectories and energy logs of a REMD / gREST run from replica
order to parameter order (or back). Built from https://github.com/genesis-release-r-ccs/genesis
(tag v2.1.5 by default; the commit is in `SOURCE-COMMIT.txt`) with gfortran, without MPI and
without the MD engines atdyn / spdyn, unmodified.

Unofficial build, no warranty. Licences: `licenses/` and `NOTICE.md`.

Smoke test: GENESIS's own regression test `tests/regression_test/test_analysis/test_remd_convert/APP`
(4 replicas of an APP REMD run shipped in the GENESIS source). The energy log of parameter 3
must equal the test's reference `param3.log.ref`.
