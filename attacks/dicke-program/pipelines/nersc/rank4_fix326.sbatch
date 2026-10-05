#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q regular
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -t 03:00:00
#SBATCH -J sd-d72-rank4fix
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/rank4fix-%j.out
# Batch 326 of the rank-4 re-run again (its class-C item (848, 848, 1285,
# 21746) was undecided: the complex and modular deadness tests disagreed and
# the first exact mode raised; the modular test now decides, H2_SOUNDNESS 11),
# then aggregate.py over results/D72_rerun with three seeded re-runs.
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
cd $PD
export HIDDEN_MATCH_EXACT=1
echo "RANK4FIX_START $(date -u +%FT%TZ) $(hostname)"
python batch.py D72 326 --out-dir results/D72_rerun --force --matcher hidden --bc-matcher hidden --cover-cap 36000 --first-cap 36000 --second-cap 0 --overrides data/overrides_D72_rerun.json > $LOGS/rank4rerun/batch_326_fix.log 2>&1; echo "batch 326 rc=$? $(tail -1 $LOGS/rank4rerun/batch_326_fix.log | cut -c1-300)"
python aggregate.py D72 --results-dir results/D72_rerun --recheck 3 --recheck-seed 20261004 > $LOGS/rank4rerun/aggregate_fix_$SLURM_JOB_ID.log 2>&1; echo "AGGREGATE rc=$? $(tail -1 $LOGS/rank4rerun/aggregate_fix_$SLURM_JOB_ID.log)"
echo "RANK4FIX_DONE $(date -u +%FT%TZ)"
