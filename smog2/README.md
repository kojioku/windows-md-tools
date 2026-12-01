# SMOG 2 for Windows

SMOG 2 (structure-based models, GPL-2.0) with what it needs to run on Windows, in one folder:

    smog2-win\
      bin\smog2.bat, bin\smog_<tool>.bat   start SMOG 2 with the bundled Perl and Java
      smog2\                               SMOG 2 (smog-server/SMOG2, the tag in SOURCE.txt), patched
      perl\                                Strawberry Perl, PDL edition (portable)
      jre\                                 Eclipse Temurin 21 JRE (SMOG 2's contact map, SCM.jar)

Put `smog2-win\bin` on PATH, or call `smog2-win\bin\smog2.bat -i protein.pdb -AA -dname out`.
Nothing is installed elsewhere and the system's Perl / Java are not used.

Changes to SMOG 2, all in `patch.py` (shipped as `PATCHES_smog2.py`): the Unix commands it runs
through the shell (`which java`, `mv`, `rm`, `date`) are replaced by Perl's own equivalents, and the
path of SCM.jar is quoted. The workflow runs the same patched source on Linux and compares the
outputs (`compare.py`) for the all-atom and C-alpha models of T4 lysozyme (185L).

Licences: SMOG 2 GPL-2.0 (`licenses/smog2/COPYING`); Strawberry Perl and its modules under their own
terms (`perl\licenses\`); Temurin GPL-2.0 with the Classpath Exception (`licenses/temurin/`).
