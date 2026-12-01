"""Leave in Strawberry Perl's c\\bin only the DLLs that perl.exe and the XS modules SMOG 2 loads
reach through their PE import tables (followed transitively).

    python keep_dlls.py <perl root> <loaded.txt>

loaded.txt: the XS DLLs perl had loaded after `use PDL; use XML::LibXML; ...`
(@DynaLoader::dl_shared_objects), one per line. The smoke test that follows runs SMOG 2 on what is
left, so a DLL still needed would fail it. Prints what was kept and the size left out.
"""
import pathlib
import sys

import pefile

root = pathlib.Path(sys.argv[1])
cbin = root / "c" / "bin"
pbin = root / "perl" / "bin"
starts = [p for p in pbin.glob("*.exe")] + [p for p in pbin.glob("*.dll")]
starts += [pathlib.Path(l.strip()) for l in open(sys.argv[2], encoding="utf-8", errors="replace") if l.strip()]
local = {p.name.lower(): p for d in (cbin, pbin) for p in d.glob("*.dll")}

keep, todo = set(), [p for p in starts if p.exists()]
while todo:
    f = todo.pop()
    try:
        pe = pefile.PE(str(f), fast_load=True)
        pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"]])
        names = [e.dll.decode(errors="replace").lower() for e in getattr(pe, "DIRECTORY_ENTRY_IMPORT", [])]
    except pefile.PEFormatError:
        continue
    for n in names:
        if n in local and n not in keep:
            keep.add(n)
            todo.append(local[n])

dropped = 0
for p in cbin.glob("*.dll"):
    if p.name.lower() not in keep:
        dropped += p.stat().st_size
        p.unlink()
print("c\\bin DLLs kept (%d): %s" % (len([k for k in keep if (cbin / k).exists()]),
                                     ", ".join(sorted(k for k in keep if (cbin / k).exists()))))
print("left out %.0f MB of c\\bin DLLs" % (dropped / 1e6))
