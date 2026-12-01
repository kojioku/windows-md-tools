#!/usr/bin/env bash
# Run smoke_cases.txt with the packmol-memgen on PATH; one folder per case under $1.
# embed uses MEMEMBED (orientation) through packmol-memgen, and the bundled packmol for every case.
set -uo pipefail
OUT="$(realpath -m "$1")"; HERE="$(cd "$(dirname "$0")" && pwd)"; EX="$(realpath "$2")"   # EX: MEMEMBED's examples
mkdir -p "$OUT"; rc_all=0
while IFS='|' read -r name okrc args; do
  name="$(echo $name)"; [[ -z "$name" || "$name" == \#* ]] && continue
  okrc="$(echo $okrc)"
  mkdir -p "$OUT/$name"; ( cd "$OUT/$name"
    [[ "$args" == *3o7qA.pdb* ]] && cp "$EX/3o7qA.pdb" .
    timeout 1800 packmol-memgen $args > run.log 2>&1; echo $? > rc.txt )
  rc="$(cat "$OUT/$name/rc.txt")"; echo "$name: rc=$rc (taken as success: $okrc)"
  [[ ",$okrc," == *",$rc,"* ]] || { rc_all=1; tail -15 "$OUT/$name/run.log"; }
done < "$HERE/smoke_cases.txt"
exit $rc_all
