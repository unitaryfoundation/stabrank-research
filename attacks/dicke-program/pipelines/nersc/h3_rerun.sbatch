#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q regular
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -t 12:00:00
#SBATCH -J sd-d72-h3rerun
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/h3rerun-%j.out
# Re-run of the 3,330 rank-4 H3 items with the memo-fixed hidden matcher
# (h3_rank4_rerun.py; referee S0328 items F7 and F2): one process per item,
# WORKERS at a time, no cap, resume by record. The twelve (a, a, b) items
# (indices 3318 to 3329) start first since they are the long ones.
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
WORKERS=${WORKERS:-128}
cd $PD
mkdir -p $LOGS/h3rerun results/D72_rank4_h3_rerun
echo "H3RERUN_START $(date -u +%FT%TZ) $(hostname) records $(ls results/D72_rank4_h3_rerun | wc -l)"
{ seq 3318 3329; seq 0 3317; } | while read k; do [ -s results/D72_rank4_h3_rerun/item_$k.json ] || echo $k; done > $LOGS/h3rerun/todo_$SLURM_JOB_ID.txt
echo "H3RERUN_TODO $(wc -l < $LOGS/h3rerun/todo_$SLURM_JOB_ID.txt)"
cat $LOGS/h3rerun/todo_$SLURM_JOB_ID.txt | xargs -P $WORKERS -I{} sh -c 'python h3_rank4_rerun.py {} > '"$LOGS"'/h3rerun/item_{}.log 2>&1; rc=$?; [ $rc -eq 0 ] || echo "item {} rc=$rc"'
echo "H3RERUN_RUNS_DONE $(date -u +%FT%TZ) records $(ls results/D72_rank4_h3_rerun | wc -l)"
grep -l "rank-4 decompositions" $LOGS/h3rerun/item_*.log | xargs grep -h "decompositions" | grep -v " 0 rank-4 decompositions" | head -5
echo "H3RERUN_DONE $(date -u +%FT%TZ)"
