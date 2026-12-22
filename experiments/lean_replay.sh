#!/usr/bin/env bash
# lean_replay.sh -- Linux port of lean_replay.ps1 (standard of truth):
#   1. compile the module (lake build, capped), 2. #print axioms of the named theorems must be a subset of
#   {propext, Classical.choice, Quot.sound}, 3. no sorry/admit/axiom in the source, 4. leanchecker replay.
# Usage (from experiments/):  ./lean_replay.sh lean/File.lean ns.thm1,ns.thm2
set -euo pipefail
SRC="$1"; THMS="$2"; MOD=$(basename "$SRC" .lean)
HERE=$(cd "$(dirname "$0")" && pwd); CAP="$HERE/run_capped.sh"
if grep -nE '\bsorry\b|\badmit\b|^\s*axiom\s' "$SRC"; then echo "FAIL: sorry/admit/axiom in source"; exit 3; fi
cd "$HERE/lean"
"$CAP" --mem=0 --nodata --rss=16 --cores=16 --timeout=3000 lake build "$MOD" > /dev/null || { echo "FAIL: compile"; exit 4; }
TMP=$(mktemp --suffix=.lean -p "$HERE/lean" axcheck_XXXX)
{ echo "import $MOD"; IFS=',' read -ra T <<< "$THMS"; for t in "${T[@]}"; do echo "#print axioms $t"; done; } > "$TMP"
AX=$("$CAP" --mem=0 --nodata --rss=16 --cores=4 --timeout=1200 lake env lean "$TMP" 2>&1); rm -f "$TMP"
echo "$AX" | grep -v "^\[run_capped\]"
if echo "$AX" | grep -qE 'sorryAx|error'; then echo "FAIL: axioms"; exit 5; fi
N=$(echo "$AX" | grep -cE "depends on axioms|does not depend on any axioms" || true)
[[ "$N" -eq "${#T[@]}" ]] || { echo "FAIL: expected ${#T[@]} axiom lines, got $N"; exit 5; }
if echo "$AX" | grep "depends on axioms" | sed 's/.*\[\(.*\)\]/\1/' | tr ',' '\n' | sed 's/ //g' \
   | grep -vxE 'propext|Classical.choice|Quot.sound' | grep -q .; then echo "FAIL: nonstandard axiom"; exit 6; fi
"$CAP" --mem=0 --nodata --rss=16 --cores=4 --timeout=1200 lake env leanchecker "$MOD" || { echo "FAIL: leanchecker"; exit 7; }
echo "REPLAY PASSED: $MOD (compile, axioms standard, no sorry, leanchecker)"
