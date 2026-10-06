#!/usr/bin/env bash
# Build Lean modules of the private project on Perlmutter. Syncs the local
# working copy first (tools/remote_sync.sh), then runs `lake build` in the
# remote workspace: on the login node with LEAN_NUM_THREADS=4 at nice 19
# under a 20-minute wall limit, and, if that limit is hit, again in the
# shared queue (16 physical cores, 32 GB, default 4 hours) with the job
# output streamed back. Lake is incremental, so the queue job continues
# where the login build stopped. Every build appends a row to LOG.md in the
# remote lean directory.
#
# Usage: tools/remote_build.sh [options] <module...>
#   --login          login node only, never the queue
#   --queue          shared queue directly
#   --time H:MM:SS   queue wall limit (default 4:00:00)
#   --clean          remove the private project's build directory first
#                    (.lake/build of the workspace's scratch copy; Mathlib
#                    and the public library are untouched)
#   --no-sync        do not sync first
# Example: tools/remote_build.sh Dicke.W.Audit
set -euo pipefail
. "$(dirname "$0")/remote_env.sh"
MODE=auto; TIME=4:00:00; CLEAN=0; SYNC=1
MODS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --login) MODE=login ;;
    --queue) MODE=queue ;;
    --time) TIME=$2; shift ;;
    --clean) CLEAN=1 ;;
    --no-sync) SYNC=0 ;;
    -*) echo "remote_build: unknown option $1" >&2; exit 2 ;;
    *) MODS+=("$1") ;;
  esac
  shift
done
[ ${#MODS[@]} -gt 0 ] || { echo "usage: tools/remote_build.sh [options] <module...>" >&2; exit 2; }
for m in "${MODS[@]}"; do
  case "$m" in *[!A-Za-z0-9_.]*) echo "remote_build: bad module name $m" >&2; exit 2 ;; esac
done
[ "$SYNC" -eq 1 ] && "$(dirname "$0")/remote_sync.sh"

# Both legs run this remote script; $1 selects the leg.
run_remote() {
  rssh bash -s -- "$1" "$REMOTE_ROOT" "$REMOTE_LEAN" "$WS" "$CLEAN" "$TIME" "${MODS[@]}" <<'REMOTE'
set -u
LEG=$1; ROOT=$2; LEAN=$3; WS=$4; CLEAN=$5; TIME=$6; shift 6
MODS="$*"
. "$ROOT/env.sh"
# The build runs in the scratch copy of the workspace (see remote_env.sh).
case "$WS" in main) LEAN=$LEAN_SCRATCH/stabrank-research/lean ;; *) LEAN=$LEAN_SCRATCH/ws/$WS/stabrank-research/lean ;; esac
cd "$LEAN" || { echo "remote_build: no scratch copy at $LEAN; run tools/remote_sync.sh" >&2; exit 1; }
mkdir -p "$ROOT/logs" "$ROOT/jobs"
if [ "$LEG" = login ]; then
  [ "$CLEAN" = 1 ] && rm -rf .lake/build
  START=$(date +%s)
  timeout -k 30 1200 env LEAN_NUM_THREADS=4 nice -n 19 lake build --no-cache $MODS 2>&1
  RC=$?
  END=$(date +%s)
  echo "login build of $MODS: exit $RC, $((END - START)) s"
  printf '| %s | login | %s | %s | exit %s | %s s | 0 |\n' "$(date -u +%FT%TZ)" "$WS" "$MODS" "$RC" "$((END - START))" >> "$ROOT/LOG.md"
  exit "$RC"
fi
# Queue leg: 16 physical cores (32 logical CPUs) of a shared CPU node.
JOB="$ROOT/jobs/lean-$WS-$(date +%Y%m%d-%H%M%S).sbatch"
cat > "$JOB" <<SBATCH
#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q shared
#SBATCH -N 1 -n 1 -c 32 --mem=32G
#SBATCH -t $TIME
#SBATCH -J lean-$WS
#SBATCH -o $ROOT/logs/%x-%j.out
. "$ROOT/env.sh"
cd "$LEAN"
[ "$CLEAN" = 1 ] && rm -rf .lake/build
START=\$(date +%s)
LEAN_NUM_THREADS=16 lake build --no-cache $MODS
RC=\$?
END=\$(date +%s)
NH=\$(awk "BEGIN { printf \\"%.3f\\", (\$END - \$START) / 3600 * 32 / 256 }")
echo "queue build of $MODS: exit \$RC, \$((END - START)) s, \$NH node-hours"
printf '| %s | queue %s | %s | %s | exit %s | %s s | %s |\n' "\$(date -u +%FT%TZ)" "\$SLURM_JOB_ID" "$WS" "$MODS" "\$RC" "\$((END - START))" "\$NH" >> "$ROOT/LOG.md"
echo "BUILD_EXIT \$RC"
SBATCH
J=$(sbatch --parsable "$JOB") || exit 1
OUT="$ROOT/logs/lean-$WS-$J.out"
echo "submitted shared-queue job $J for $MODS ($TIME, 16 cores); output $OUT"
trap 'echo "remote_build: detaching, job $J keeps running; output in $OUT"' HUP
OFF=0
while :; do
  if [ -f "$OUT" ]; then
    SIZE=$(stat -c %s "$OUT")
    if [ "$SIZE" -gt "$OFF" ]; then tail -c +$((OFF + 1)) "$OUT"; OFF=$SIZE; fi
  fi
  ST=$(squeue -h -j "$J" -o %T 2>/dev/null || true)
  [ -z "$ST" ] && break
  sleep 20
done
if [ -f "$OUT" ]; then
  SIZE=$(stat -c %s "$OUT")
  [ "$SIZE" -gt "$OFF" ] && tail -c +$((OFF + 1)) "$OUT"
  RC=$(awk '$1 == "BUILD_EXIT" { print $2 }' "$OUT" | tail -1)
fi
if [ -z "${RC:-}" ]; then
  echo "remote_build: job $J ended without a build exit code: $(sacct -j "$J" -X -n -o State,ExitCode 2>/dev/null | tr -s ' ')"
  exit 1
fi
exit "$RC"
REMOTE
}

case "$MODE" in
  login) run_remote login ;;
  queue) run_remote queue ;;
  auto)
    RC=0
    run_remote login || RC=$?
    if [ "$RC" -eq 124 ] || [ "$RC" -eq 137 ]; then
      echo "login build hit the 20-minute limit; continuing in the shared queue"
      run_remote queue
    else
      exit "$RC"
    fi
    ;;
esac
