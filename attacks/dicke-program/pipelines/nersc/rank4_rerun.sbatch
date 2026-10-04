#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q regular
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -t 09:00:00
#SBATCH -J sd-d72-rank4rerun
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/rank4rerun-%j.out
# Full re-run of the rank-4 exclusion at D(7,2) (batch.py over the partition
# data/partition_D72.json built from the kernel census, H2_SOUNDNESS.md
# section 11): the 429 batches, WORKERS at a time, records in
# results/D72_rerun/, resume by record, the pod's caps (cover 3600 s, first
# 60 s, second 120 s) and the overrides of data/overrides_D72_rerun.json (the
# twelve (a,a,b) H3 items with the hidden matcher alone under a long cap, and
# the pod's batch 369/370 entries). Then aggregate.py with three seeded re-runs.
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
WORKERS=${WORKERS:-160}
cd $PD
mkdir -p $LOGS/rank4rerun results/D72_rerun
echo "RANK4RERUN_START $(date -u +%FT%TZ) $(hostname) partition $(python -c "import json; print(json.load(open('data/partition_D72.json'))['sha256'][:16])") records $(ls results/D72_rerun | wc -l)"
seq 0 428 | while read k; do [ -s results/D72_rerun/batch_$k.json ] || echo $k; done > $LOGS/rank4rerun/todo_$SLURM_JOB_ID.txt
echo "RANK4RERUN_TODO $(wc -l < $LOGS/rank4rerun/todo_$SLURM_JOB_ID.txt)"
cat $LOGS/rank4rerun/todo_$SLURM_JOB_ID.txt | xargs -P $WORKERS -I{} sh -c 'python batch.py D72 {} --out-dir results/D72_rerun --cover-cap 3600 --first-cap 60 --second-cap 120 --overrides data/overrides_D72_rerun.json > '"$LOGS"'/rank4rerun/batch_{}.log 2>&1; rc=$?; [ $rc -eq 0 ] || echo "batch {} rc=$rc"'
echo "RANK4RERUN_BATCHES_DONE $(date -u +%FT%TZ) records $(ls results/D72_rerun | wc -l)"
grep -l "DECOMPOSITION FOUND" $LOGS/rank4rerun/batch_*.log 2>/dev/null | head -3
python aggregate.py D72 --results-dir results/D72_rerun --recheck 3 --recheck-seed 20261004 > $LOGS/rank4rerun/aggregate_$SLURM_JOB_ID.log 2>&1; echo "AGGREGATE rc=$? $(tail -1 $LOGS/rank4rerun/aggregate_$SLURM_JOB_ID.log)"
echo "RANK4RERUN_DONE $(date -u +%FT%TZ)"
