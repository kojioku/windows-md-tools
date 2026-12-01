"""Compare the smoke outputs of the Windows build with the Linux build of the same source.

    python compare.py linux-out windows-out

Required to match: every case exits with a code smoke_cases.txt takes as success, on both; the lipid list (--available_lipids) is the same;
for the deterministic packed systems (bilayer, embed) the number of molecules per residue name
is the same, water within 0.1 % (its count comes from packmol-memgen's own floating-point volume
estimate, already different in packmol.inp before any program built here runs); memembed (MEMEMBED orients the protein; it seeds from
std::random_device) must report "Orientation complete" and keep the protein's atoms. Coordinates
and the closest contact between molecules are reported, not required: packmol is deterministic
for a seed, but a different compiler takes a different path through the optimiser (as with
packmol alone), and the smoke runs stop after 20 loops, before the packing has converged
(the Linux build leaves contacts under 0.1 A there too).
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
            # a lipid line: the name, then its charge (an integer); other output (warnings) differs by OS
            names = [sorted(set(re.findall(r"^\s*([A-Za-z][A-Za-z0-9+-]{1,7})\s+-?\d+\s",
                                           (p / case / "run.log").read_text(errors="replace"), re.M)))
                     for p in (lin, win)]
            same = names[0] == names[1] and len(names[0]) > 50
            print(f"   lipids: linux {len(names[0])}, windows {len(names[1])}, same={same}")
            ok &= same
            continue
        if case == "memembed":
            for p, who in ((lin, "linux"), (win, "windows")):
                log = (p / case / "3o7qAin_memembed.log").read_text(errors="replace")
                prot = sum(1 for a in atoms(p / case / "memembed.pdb") if a[0] not in ("WAT", "Na+", "Cl-", "K+", "PA", "PC", "OL"))
                done = "Orientation complete" in log
                print(f"   {who}: MEMEMBED orientation complete={done}, protein atoms in the result {prot}")
                ok &= done and prot > 0
            continue
        pdb = f"{case}.pdb"
        (al, rl), (aw, rw) = summary(lin / case / pdb), summary(win / case / pdb)
        cc = closest_contact(aw)
        # The water count comes from packmol-memgen's own Python estimate of the volume left by the
        # protein (floating point, before any program built here runs: it is already different in
        # packmol.inp), so a difference of up to 0.1 % of the water is taken; every other residue
        # (lipids, ions, protein) must match.
        others_same = {k: v for k, v in rl.items() if k != "WAT"} == {k: v for k, v in rw.items() if k != "WAT"}
        wat = (rl.get("WAT", 0), rw.get("WAT", 0))
        wat_ok = abs(wat[0] - wat[1]) <= 0.001 * max(wat)
        same = others_same and wat_ok
        if wat[0] != wat[1]:
            print(f"   water: linux {wat[0]} windows {wat[1]} (within 0.1 %: {wat_ok})")
        print(f"   atoms linux {len(al)} windows {len(aw)}; molecules per residue other than water same={others_same}")
        if not others_same:
            print("   linux  ", dict(rl)); print("   windows", dict(rw))
        print(f"   closest contact between molecules: linux {closest_contact(al):.2f} A, windows {cc:.2f} A (reported only)")
        if len(al) == len(aw):
            rms = math.sqrt(sum(math.dist(x[3], y[3]) ** 2 for x, y in zip(al, aw)) / len(al))
            print(f"   coordinate RMS difference (reported only): {rms:.3f} A")
        ok &= same
    print("RESULT:", "OK" if ok else "NG")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
