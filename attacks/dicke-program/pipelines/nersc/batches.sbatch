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
mkdir -p $LOGS/batches results/D72_rank5
echo "BATCHES_START $(date -u +%FT%TZ) job $SLURM_JOB_ID range $RANGE part $PART resub $RESUB node $(hostname) flags '$FLAGS'"
todo() { for k in $(seq $LO $HI); do [ $((k % NP)) -eq $I ] || continue; [ -s results/D72_rank5/batch_$k.json ] || echo $k; done; }
todo > $LOGS/batches/todo_${LO}_${HI}_${I}_${NP}_$SLURM_JOB_ID.txt
echo "BATCHES_TODO $(wc -l < $LOGS/batches/todo_${LO}_${HI}_${I}_${NP}_$SLURM_JOB_ID.txt)"
timeout -k 120 40800 bash -c '
  cat '"$LOGS/batches/todo_${LO}_${HI}_${I}_${NP}_$SLURM_JOB_ID.txt"' | xargs -P '"$WORKERS"' -I{} sh -c '"'"'
    python batch5.py D72 {} '"$FLAGS"' > '"$LOGS"'/batches/batch_{}.log 2>&1; rc=$?; [ $rc -eq 0 ] || echo "batch {} rc=$rc"
  '"'"''
echo "LOOP_EXIT $? $(date -u +%FT%TZ)"
LEFT=$(todo | wc -l)
echo "BATCHES_LEFT $LEFT records $(ls results/D72_rank5/batch_*.json 2>/dev/null | wc -l)"
grep -l "DECOMPOSITION FOUND" $LOGS/batches/batch_*.log 2>/dev/null | head -3
if [ "$LEFT" -gt 0 ]; then
  if [ "$RESUB" -lt "$MAXRESUB" ]; then
    echo "RESUBMIT range $RANGE part $PART resub $((RESUB + 1))"
    sbatch -J "$SLURM_JOB_NAME" --export=ALL,RANGE="$RANGE",PART="$PART",WORKERS="$WORKERS",FLAGS="$FLAGS",RESUB=$((RESUB + 1)),MAXRESUB="$MAXRESUB" $PD/nersc/batches.sbatch
  else
    echo "RESUB_LIMIT reached"
  fi
else
  echo "PART_DONE $RANGE $PART $(date -u +%FT%TZ)"
fi
echo "BATCHES_END $(date -u +%FT%TZ)"
