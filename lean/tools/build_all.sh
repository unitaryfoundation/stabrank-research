#!/bin/sh
# Build the private modules one at a time, in import order, each through
# `lake build` with two Lean threads at nice 19, so that the machine stays
# responsive. Usage: tools/build_all.sh [module ...]; with no arguments the
# modules of tools/module_order.txt are built. Log: build/build.log.
HERE="$(cd "$(dirname "$0")/.." && pwd)"
export PATH="$HOME/.elan/bin:$PATH"
LOG="$HERE/build/build.log"
mkdir -p "$HERE/build"
: > "$LOG"
if [ "$#" -eq 0 ]; then set -- $(cat "$HERE/tools/module_order.txt"); fi
cd "$HERE"
for MOD in "$@"; do
  START=$(date +%s)
  LEAN_NUM_THREADS=2 nice -n 19 lake build --no-cache "$MOD" >> "$LOG" 2>&1
  STATUS=$?
  END=$(date +%s)
  echo "build $MOD: exit $STATUS, $((END - START)) s" >> "$LOG"
done
echo "done" >> "$LOG"
