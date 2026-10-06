#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q regular
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -t 12:00:00
#SBATCH -J sd-d72-batches
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/batches-%x-%j.out
# Rank-5 batches (batch5.py) of the partition on one full node: the batch
# indices of RANGE (lo-hi, inclusive) assigned to this part (PART=i/n) run
# WORKERS at a time; a batch whose record exists is skipped (resume by
# presence; every batch writes its own record and has no wall-clock logic).
# After 11.3 h the loop is stopped and the job resubmits itself while
# batches of its part remain (RESUB up to MAXRESUB). FLAGS are passed to
# batch5.py (caps, overrides).
#
#   sbatch --export=ALL,RANGE=0-999,PART=0/2,FLAGS="--cover-cap 7200" nersc/batches.sbatch
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
: "${RANGE:?}" "${PART:?}"
WORKERS=${WORKERS:-128}; RESUB=${RESUB:-0}; MAXRESUB=${MAXRESUB:-8}; FLAGS=${FLAGS:-}
I=${PART%/*}; NP=${PART#*/}; LO=${RANGE%-*}; HI=${RANGE#*-}
cd $PD
# the slow set (RANK5_DESIGN 9.6, split of 2026-10-05): batches listed in data/batches5_slow.txt are skipped by the
# chain (SKIPFILE, default that file when present) and run by their own job set (ONLYFILE); the chain's
# resubmission limit is capped by the number in data/prod_maxresub when that file exists
SKIPFILE=${SKIPFILE:-$PD/data/batches5_slow.txt}
[ -s "$PD/data/prod_maxresub" ] && { m=$(cat $PD/data/prod_maxresub); [ "$MAXRESUB" -gt "$m" ] && MAXRESUB=$m; }
mkdir -p $LOGS/batches results/D72_rank5
echo "BATCHES_START $(date -u +%FT%TZ) job $SLURM_JOB_ID range $RANGE part $PART resub $RESUB maxresub $MAXRESUB node $(hostname) flags '$FLAGS' only '${ONLYFILE:-}' skip '$SKIPFILE'"
todo() {
  if [ -n "${ONLYFILE:-}" ]; then
    # FORCEALL=1: the listed batches run again although their records exist (the third decision set)
    while read k; do [ $((k % NP)) -eq $I ] || continue; { [ -n "${FORCEALL:-}" ] || [ ! -s results/D72_rank5/batch_$k.json ]; } && echo $k; done < $ONLYFILE
  else
    for k in $(seq $LO $HI); do [ $((k % NP)) -eq $I ] || continue; [ -s results/D72_rank5/batch_$k.json ] || echo $k; done \
      | { if [ -s "$SKIPFILE" ]; then grep -vxFf "$SKIPFILE"; else cat; fi; }
  fi
}
todo > $LOGS/batches/todo_${LO}_${HI}_${I}_${NP}_$SLURM_JOB_ID.txt
echo "BATCHES_TODO $(wc -l < $LOGS/batches/todo_${LO}_${HI}_${I}_${NP}_$SLURM_JOB_ID.txt)"
# 11 h of batches, then at most one hour of housekeeping and the resubmission (part 6's first wave lost its
# resubmission on 2026-10-05: the recount over all indices and a grep over every batch log on CFS outgrew
# the 40 minutes left after an 11.3 h loop)
timeout -k 120 39600 bash -c '
  cat '"$LOGS/batches/todo_${LO}_${HI}_${I}_${NP}_$SLURM_JOB_ID.txt"' | xargs -P '"$WORKERS"' -I{} sh -c '"'"'
    python batch5.py D72 {} '"$FLAGS"' > '"$LOGS"'/batches/batch_{}.log 2>&1; rc=$?; [ $rc -eq 0 ] || echo "batch {} rc=$rc"
  '"'"''
echo "LOOP_EXIT $? $(date -u +%FT%TZ)"
TODO=$LOGS/batches/todo_${LO}_${HI}_${I}_${NP}_$SLURM_JOB_ID.txt
LEFT=$(while read k; do [ -s results/D72_rank5/batch_$k.json ] || echo $k; done < $TODO | wc -l)
echo "BATCHES_LEFT $LEFT of $(wc -l < $TODO) in this job's list"
while read k; do grep -l "DECOMPOSITION FOUND" $LOGS/batches/batch_$k.log 2>/dev/null; done < $TODO | head -3
if [ "$LEFT" -gt 0 ]; then
  if [ "$RESUB" -lt "$MAXRESUB" ]; then
    echo "RESUBMIT range $RANGE part $PART resub $((RESUB + 1))"
    sbatch -J "$SLURM_JOB_NAME" --export=ALL,RANGE="$RANGE",PART="$PART",WORKERS="$WORKERS",FLAGS="$FLAGS",RESUB=$((RESUB + 1)),MAXRESUB="$MAXRESUB",ONLYFILE="${ONLYFILE:-}",SKIPFILE="$SKIPFILE",FORCEALL="${FORCEALL:-}" $PD/nersc/batches.sbatch
  else
    echo "RESUB_LIMIT reached"
  fi
else
  echo "PART_DONE $RANGE $PART $(date -u +%FT%TZ)"
fi
echo "BATCHES_END $(date -u +%FT%TZ)"
