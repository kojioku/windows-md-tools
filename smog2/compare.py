"""Compare SMOG 2's outputs on Windows with Linux's (same patched source, same input).

    python compare.py linux-out windows-out

For each case: smog2 exited 0 on both, and the .top, .gro, .ndx and .contacts files hold the same
records. Comment lines (';', which carry the date, host and paths) are skipped and line endings
normalised; numbers are compared to 1e-6 relative (printf's exponent format may differ between C
libraries), every other token exactly.
"""
import pathlib
import re
import sys

CASES = [l.split("|")[0].strip() for l in open(pathlib.Path(__file__).with_name("smoke_cases.txt"))
         if l.strip() and not l.startswith("#")]
NUM = re.compile(r"^[-+]?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?$")


def records(path):
    out = []
    for line in path.read_text(errors="replace").replace("\r\n", "\n").split("\n"):
        line = line.split(";", 1)[0].strip()
        if line:
            out.append(line.split())
    return out


def same(a, b):
    if a == b:
        return True
    if NUM.match(a) and NUM.match(b):
        x, y = float(a), float(b)
        return abs(x - y) <= 1e-6 * max(abs(x), abs(y), 1e-12)
    return False


def main(lin, win):
    lin, win, ok = pathlib.Path(lin), pathlib.Path(win), True
    for case in CASES:
        rc = [(p / case / "rc.txt").read_text().strip() if (p / case / "rc.txt").exists() else "?" for p in (lin, win)]
        print(f"== {case}: rc linux={rc[0]} windows={rc[1]}")
        if rc != ["0", "0"]:
            ok = False
            continue
        for ext in ("top", "gro", "ndx", "contacts"):
            f = f"{case}.{ext}"
            if not (lin / case / f).exists() or not (win / case / f).exists():
                print(f"   {f}: missing on {'linux' if not (lin / case / f).exists() else 'windows'}")
                ok = False
                continue
            rl, rw = records(lin / case / f), records(win / case / f)
            diff = [i for i, (x, y) in enumerate(zip(rl, rw))
                    if len(x) != len(y) or not all(same(p, q) for p, q in zip(x, y))]
            good = len(rl) == len(rw) and not diff
            print(f"   {f}: {len(rl)} / {len(rw)} records, differing {len(diff)}" + ("" if good else f" (first: {rl[diff[0]] if diff else ''} | {rw[diff[0]] if diff else ''})"))
            ok &= good
    print("RESULT:", "OK" if ok else "NG")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
