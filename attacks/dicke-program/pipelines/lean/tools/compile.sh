#!/bin/sh
# Compile one private module against the built LeanProofs library.
#
#   tools/compile.sh Dicke/DickeShared
#
# Takes LEAN_PATH from `lake env` in lean_proofs/ (whose .lake holds the built
# library and mathlib), appends research/private_dicke/lean/build so that the
# private modules can import one another, runs `lean` from this directory, and
# writes the .olean and .ilean under build/. LEAN_NUM_THREADS=2, nice 19, one
# module at a time.
set -e
export PATH="$HOME/.elan/bin:$PATH"
HERE="$(cd "$(dirname "$0")/.." && pwd)"
ROOT="$(cd "$HERE/../../.." && pwd)"
MOD="$1"
mkdir -p "$HERE/build/$(dirname "$MOD")"
cd "$ROOT/lean_proofs"
LP="$(lake env printenv LEAN_PATH)"
cd "$HERE"
START=$(date +%s)
set +e
LEAN_PATH="$LP:$HERE/build" LEAN_NUM_THREADS=2 nice -n 19 lean \
  -o "$HERE/build/$MOD.olean" -i "$HERE/build/$MOD.ilean" "$HERE/$MOD.lean"
STATUS=$?
END=$(date +%s)
echo "compile $MOD: exit $STATUS, $((END - START)) s"
exit $STATUS
