"""Compare the smoke outputs of the Windows build with the Linux build of the same source.

    python compare.py linux-out windows-out

Required to match: every case exits with a code smoke_cases.txt takes as success, on both; the lipid list (--available_lipids) is the same;
for each packed system (bilayer, embed) the atom count and the number of molecules per residue
name are the same, and no two atoms of different molecules come closer than 1.0 A. Coordinates
are reported, not required to match: packmol and MEMEMBED are deterministic for a seed, but a
different compiler can take a different path through the optimiser (as with packmol alone).
"""
import math
import pathlib
import re
import sys
from collections import Counter

CASES = {l.split("|")[0].strip(): l.split("|")[1].strip().split(",")
         for l in open(pathlib.Path(__file__).with_name("smoke_cases.txt"))
         if l.strip() and not l.startswith("#")}


def atoms(path):
    out = []
    for line in open(path, errors="replace"):
        if line.startswith(("ATOM  ", "HETATM")):
            out.append((line[17:21].strip(), line[21], int(line[22:26]),
                        (float(line[30:38]), float(line[38:46]), float(line[46:54]))))
    return out


def summary(path):
    a = atoms(path)
    mols = Counter((rn, ch, rs) for rn, ch, rs, _ in a)
    per_res = Counter(rn for rn, ch, rs in mols)
    return a, per_res


def closest_contact(a, cell=3.0):
    grid = {}
    for i, (rn, ch, rs, (x, y, z)) in enumerate(a):
        grid.setdefault((int(x // cell), int(y // cell), int(z // cell)), []).append(i)
    best = float("inf")
    for (gx, gy, gz), idx in grid.items():
        near = [j for dx in (-1, 0, 1) for dy in (-1, 0, 1) for dz in (-1, 0, 1)
                for j in grid.get((gx + dx, gy + dy, gz + dz), [])]
        for i in idx:
            for j in near:
                if j <= i or a[i][:3] == a[j][:3]:
                    continue
                d = math.dist(a[i][3], a[j][3])
                if d < best:
                    best = d
    return best


def main(lin, win):
    lin, win, ok = pathlib.Path(lin), pathlib.Path(win), True
    for case in CASES:
        rc = [(p / case / "rc.txt").read_text().strip() if (p / case / "rc.txt").exists() else "?" for p in (lin, win)]
        print(f"== {case}: rc linux={rc[0]} windows={rc[1]}")
        if not all(r in CASES[case] for r in rc):
            ok = False
            continue
        if case == "lipids":
            names = [sorted(set(re.findall(r"^\s*([A-Z][A-Z0-9]{2,5})\s", (p / case / "run.log").read_text(errors="replace"), re.M)))
                     for p in (lin, win)]
            same = names[0] == names[1] and len(names[0]) > 50
            print(f"   lipids: linux {len(names[0])}, windows {len(names[1])}, same={same}")
            ok &= same
            continue
        pdb = f"{case}.pdb"
        (al, rl), (aw, rw) = summary(lin / case / pdb), summary(win / case / pdb)
        cc = closest_contact(aw)
        same = len(al) == len(aw) and rl == rw
        print(f"   atoms linux {len(al)} windows {len(aw)}; molecules per residue same={rl == rw}")
        if rl != rw:
            print("   linux  ", dict(rl)); print("   windows", dict(rw))
        print(f"   windows closest contact between molecules: {cc:.2f} A")
        if len(al) == len(aw):
            rms = math.sqrt(sum(math.dist(x[3], y[3]) ** 2 for x, y in zip(al, aw)) / len(al))
            print(f"   coordinate RMS difference (reported only): {rms:.3f} A")
        ok &= same and cc >= 1.0
    print("RESULT:", "OK" if ok else "NG")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
