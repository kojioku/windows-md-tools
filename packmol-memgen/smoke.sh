#!/usr/bin/env bash
# Run smoke_cases.txt with the packmol-memgen on PATH; one folder per case under $1.
# embed uses MEMEMBED (orientation) through packmol-memgen, and the bundled packmol for every case.
set -uo pipefail
OUT="$(realpath -m "$1")"; HERE="$(cd "$(dirname "$0")" && pwd)"; EX="$2"   # EX: MEMEMBED's examples folder
mkdir -p "$OUT"; rc_all=0
while IFS='|' read -r name args; do
  name="$(echo $name)"; [[ -z "$name" || "$name" == \#* ]] && continue
  mkdir -p "$OUT/$name"; ( cd "$OUT/$name"
    [[ "$args" == *3o7qA.pdb* ]] && cp "$EX/3o7qA.pdb" .
    timeout 1800 packmol-memgen $args > run.log 2>&1; echo $? > rc.txt )
  echo "$name: rc=$(cat "$OUT/$name/rc.txt")"; [[ "$(cat "$OUT/$name/rc.txt")" == 0 ]] || rc_all=1
done < "$HERE/smoke_cases.txt"
exit $rc_all
