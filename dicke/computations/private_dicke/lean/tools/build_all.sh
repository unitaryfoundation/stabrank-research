#!/bin/sh
# Compile the private modules one at a time, in dependency order, logging the
# exit status and wall time of each to build/build.log. Memory is sampled
# (vm_stat, free pages) before every module.
HERE="$(cd "$(dirname "$0")/.." && pwd)"
LOG="$HERE/build/build.log"
mkdir -p "$HERE/build"
: > "$LOG"
for MOD in "$@"; do
  FREE=$(vm_stat | awk '/Pages free/ {gsub("\\.", "", $3); print $3}')
  echo "before $MOD: free pages $FREE" >> "$LOG"
  "$HERE/tools/compile.sh" "$MOD" >> "$LOG" 2>&1
done
echo "done" >> "$LOG"
