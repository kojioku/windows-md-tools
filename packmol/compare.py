"""Compare a packmol output with another (e.g. the Windows build with Linux's).

    python compare.py mixture.pdb [reference.pdb]

For each file: atom count, molecules per residue name, the closest contact between atoms of
different molecules (must be >= the tolerance, 2.0 A in mixture.inp, up to packmol's
reported violation) and the bounding box (must stay inside the 0-20 A cube, up to 0.1 A: packmol allows a small violation of
"inside cube"; Linux 21.2.1 puts an atom 0.056 A outside). Packmol is
deterministic for a given seed, but a different compiler or flags can take a different path
through the optimiser, so coordinates are compared only when both files are given, and
reported rather than required to match.
"""
import math
import sys
from collections import Counter


def read(path):
    atoms = []
    for line in open(path):
        if line.startswith(("ATOM  ", "HETATM")):
            atoms.append((line[17:20].strip(), int(line[22:26]),
                          (float(line[30:38]), float(line[38:46]), float(line[46:54]))))
    return atoms


def summary(path):
    atoms = read(path)
    mols = {}
    for rn, rs, xyz in atoms:
        mols.setdefault((rn, rs), []).append(xyz)
    keys = list(mols)
    closest = float("inf")
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            for a in mols[keys[i]]:
                for b in mols[keys[j]]:
                    d = math.dist(a, b)
                    if d < closest:
                        closest = d
    coords = [xyz for _, _, xyz in atoms]
    lo = [min(c[k] for c in coords) for k in range(3)]
    hi = [max(c[k] for c in coords) for k in range(3)]
    return {"atoms": len(atoms), "molecules": dict(Counter(k[0] for k in keys)),
            "closest_A": round(closest, 3), "box_lo": [round(v, 3) for v in lo],
            "box_hi": [round(v, 3) for v in hi]}, atoms


def main():
    s, a = summary(sys.argv[1])
    print(sys.argv[1], s)
    ok = s["atoms"] == 660 and s["molecules"] == {"HOH": 200, "MOH": 10} and s["closest_A"] >= 1.99 \
        and min(s["box_lo"]) >= -0.1 and max(s["box_hi"]) <= 20.1
    if len(sys.argv) > 2:
        r, b = summary(sys.argv[2])
        print(sys.argv[2], r)
        dmax = max(math.dist(x[2], y[2]) for x, y in zip(a, b))
        print("largest coordinate difference to the reference: {:.4f} A".format(dmax))
    print("COMPARE OK" if ok else "COMPARE NG")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
