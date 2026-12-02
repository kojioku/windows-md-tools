"""Changes to AmberTools' packmol_memgen for Windows (run inside AmberTools/src/packmol_memgen).

1. A console_scripts entry ``packmol-memgen`` (packmol_memgen/cli.py, the body of the
   ``packmol-memgen`` script as a function): pip installs the script itself without an
   extension on Windows, where it cannot be started; the entry point makes packmol-memgen.exe.
2. The paths of memembed and PPM3's immers are quoted in the shell commands that run them, so
   that a path with a space (a user folder with a space in its name) does not split.
Nothing else changes; the three programs (packmol, memembed, immers) build from their own
sources unchanged.
"""
import pathlib

root = pathlib.Path(".")
script = (root / "packmol-memgen").read_text(encoding="utf-8")
body = script.split("\n", 1)[1]                       # drop the #! line
head, sep, rest = body.partition("print(head, file=sys.stderr)")
assert sep, "packmol-memgen: print(head, ...) not found"
cli = ('"""packmol-memgen as a console_scripts entry (Windows build, windows-md-tools)."""\n'
       + head.rstrip() + "\n\n\ndef main():\n"
       + "\n".join(("    " + l) if l.strip() else l
                   for l in (sep + rest).splitlines())
       + "\n\n\nif __name__ == \"__main__\":\n    main()\n")
(root / "packmol_memgen" / "cli.py").write_text(cli, encoding="utf-8")

setup = (root / "setup.py").read_text(encoding="utf-8")
old = "'pymemembed=packmol_memgen.lib.pymemembed.__main__:main',"
assert setup.count(old) == 1, "setup.py: console_scripts entry not found"
setup = setup.replace(old, old + "\n            'packmol-memgen=packmol_memgen.cli:main',")
(root / "setup.py").write_text(setup, encoding="utf-8")

main = (root / "packmol_memgen" / "main.py").read_text(encoding="utf-8")
n_mem = main.count('f"{self.memembed} ')
main = main.replace('f"{self.memembed} ', 'f"\\"{self.memembed}\\" ')
n_ppm = main.count('subprocess.run(self.ppm3+" < ppm.inp')
main = main.replace('subprocess.run(self.ppm3+" < ppm.inp',
                    'subprocess.run("\\""+self.ppm3+"\\" < ppm.inp')
assert n_mem == 4 and n_ppm == 1, (n_mem, n_ppm)
(root / "packmol_memgen" / "main.py").write_text(main, encoding="utf-8")
print("patched: cli.py + console_scripts entry; quoted memembed (%d) and immers (%d)" % (n_mem, n_ppm))
