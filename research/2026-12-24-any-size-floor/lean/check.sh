#!/bin/bash
# SCRIPT: check.sh   usage: check.sh /path/to/lean   (Lean 4.33.0, core only)
cd "$(dirname "$0")" || exit 1
LEAN=${1:-lean}; B=$(mktemp -d); export LEAN_PATH=$B
for p in "FloorCore controls_floor" "MasterCore controls_master"; do set -- $p
  "$LEAN" -j1 -o $B/$1.olean $1.lean > $B/$1.txt; echo "$1 exit $? (want 0)"
  "$LEAN" -j1 $2/Refuted.lean; echo "$2/Refuted exit $? (want 0)"
  for c in $2/Control*.lean; do "$LEAN" -j1 $c >/dev/null 2>&1; echo "$c exit $? (want 1)"; done
done
grep -nE 'sorry|native_decide|^ *axiom |unsafe' *.lean || echo "no forbidden words"
