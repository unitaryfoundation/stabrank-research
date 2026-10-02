#!/bin/bash
# Chain for the five-cover census of the D(4,2) base slice on a pod
# (RANK5_DESIGN.md, section 7). Runs on the pod after rank5_pod_setup.sh:
#
#   ssh -i KEY -p PORT root@HOST 'setsid nohup bash /root/stabrank-dicke/research/private_dicke/pod/rank5_census_chain.sh \
#       > /root/logs/rank5_chain.log 2>&1 < /dev/null & disown'
#
# Work units come from `census5.py D72 ranges` (pivot ranges of about
# TARGET_S seconds at the pod's measured rate; the early pivots are split into
# partner chunks so that no unit exceeds the target), run WORKERS at a time
# through xargs, one process per unit, each writing
# data/census5_D72_5_<lo>_<hi>[_p<a>_<b>].json and a log under /root/logs.
# Afterwards `census5.py D72 merge` checks that the units tile the 355 pivots
# (and every split pivot's partners) exactly once, sums the depth histograms,
# and writes data/census5_D72_5_merged.json with the content hash of the
# survivor list; then a seeded recheck re-runs RECHECK units and compares
# their content hashes. Markers (anchored, grep ^MARKER): C5_START,
# C5_RANGES_DONE, C5_CENSUS_DONE, C5_MERGE_EXIT, C5_RECHECK_EXIT, C5_CHAIN_DONE.
set -u
export PATH=$HOME/.local/bin:$PATH
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
ROOT=${ROOT:-/root/stabrank-dicke}
WORKERS=${WORKERS:-14}
TARGET_S=${TARGET_S:-3600}
NS_PER_STEP=${NS_PER_STEP:-}        # pod rate from `census5.py D72 bench`; empty = measure on pivots 300..305 first
RECHECK=${RECHECK:-3}
RECHECK_SEED=${RECHECK_SEED:-20261001}
LOGS=/root/logs
RUN="nice -n 19 uv run --extra challenge --extra test python research/private_dicke/census5.py"
cd "$ROOT" || exit 1
mkdir -p $LOGS
echo "C5_START $(date -u +%FT%TZ) host $(hostname) workers $WORKERS target ${TARGET_S}s"

if [ -z "$NS_PER_STEP" ]; then
  $RUN D72 bench --pivots 300 306 > $LOGS/rank5_bench.log 2>&1
  NS_PER_STEP=$(grep -o '[0-9.]* ns per step; full census' $LOGS/rank5_bench.log | awk '{print $1}')
  echo "measured rate ${NS_PER_STEP} ns per step"
fi
$RUN D72 ranges --target-s $TARGET_S --ns-per-step "$NS_PER_STEP" > $LOGS/rank5_ranges.txt 2> $LOGS/rank5_ranges.log
echo "C5_RANGES_DONE $(date -u +%FT%TZ) units $(wc -l < $LOGS/rank5_ranges.txt)"
tail -3 $LOGS/rank5_ranges.log

# one process per unit; a unit line is "lo hi" or "lo hi pa pb" (partner chunk of a single pivot)
cat $LOGS/rank5_ranges.txt | xargs -P $WORKERS -L 1 sh -c '
  set -- $0 "$@"
  if [ $# -ge 4 ]; then tag="$1_$2_p$3_$4"; args="--pivots $1 $2 --partners $3 $4"; else tag="$1_$2"; args="--pivots $1 $2"; fi
  '"$RUN"' D72 5 --min-depth 2 $args > '"$LOGS"'/census5_$tag.log 2>&1 || echo "unit $tag rc=$?"'
echo "C5_CENSUS_DONE $(date -u +%FT%TZ) files $(ls research/private_dicke/data/census5_D72_5_*.json 2>/dev/null | wc -l)"

$RUN D72 merge > $LOGS/rank5_merge.log 2>&1; M=$?
echo "C5_MERGE_EXIT $M $(date -u +%FT%TZ)"
tail -4 $LOGS/rank5_merge.log
$RUN D72 recheck --recheck $RECHECK --recheck-seed $RECHECK_SEED > $LOGS/rank5_recheck.log 2>&1; R=$?
echo "C5_RECHECK_EXIT $R $(date -u +%FT%TZ)"
tail -4 $LOGS/rank5_recheck.log
echo "C5_CHAIN_DONE $(date -u +%FT%TZ)"
