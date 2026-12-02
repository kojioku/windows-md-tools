# SMOG 2 for Windows

SMOG 2 (structure-based models, GPL-2.0) with what it needs to run on Windows, in one folder:

    smog2-win\
      bin\smog2.bat, bin\smog_<tool>.bat   start SMOG 2 with the bundled Perl and Java
      smog2\                               SMOG 2 (smog-server/SMOG2, the tag in SOURCE.txt), patched
      perl\                                Strawberry Perl, PDL edition (portable)
      jre\                                 a Java runtime made by jlink from Eclipse Temurin 21, with only
                                           the modules SCM.jar uses (SMOG 2's contact map)

Put `smog2-win\bin` on PATH, or call `smog2-win\bin\smog2.bat -i protein.pdb -AA -dname out`.
Nothing is installed elsewhere and the system's Perl / Java are not used.

Both the package folder and the working folder may hold spaces, but their names must be
representable in Windows' ANSI code page (Japanese is fine on a Japanese Windows): SMOG 2's Perl opens
its scripts and resolves file names through that code page. moldeck refuses a package folder outside
it and runs SMOG 2 under MOLDECK_HOME when the working folder is outside it.

Changes to SMOG 2, all in `patch.py` (shipped as `PATCHES_smog2.py`): the Unix commands it runs
through the shell (`which java`, `mv`, `rm`, `date`) are replaced by Perl's own equivalents, and the
path of SCM.jar is quoted. The workflow runs the same patched source on Linux and compares the
outputs (`compare.py`) for the all-atom and C-alpha models of T4 lysozyme (185L).

Left out to keep the zip small (the smoke test and the comparison run on what is left):
Strawberry Perl's compilers, headers and static libraries, the c\bin DLLs that the loaded modules
do not reach (`keep_dlls.py`), and SMOG 2's examples, test suite and container recipes.

Licences: SMOG 2 GPL-2.0 (`licenses/smog2/COPYING`); Strawberry Perl and its modules under their own
terms (`perl\licenses\`); Temurin GPL-2.0 with the Classpath Exception (`licenses/temurin/`).
