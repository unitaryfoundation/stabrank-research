#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q shared
#SBATCH -N 1
#SBATCH -n 6
#SBATCH -c 2
#SBATCH --mem=48G
#SBATCH -t 03:00:00
#SBATCH -J sd-d72-h2rerun
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/h2rerun-%j.out
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
cd $PD
echo "H2RERUN_START $(date -u +%FT%TZ)"
for k in 0 1 2 3 4 5; do python h2_rank4_recheck.py $k > $LOGS/h2rerun_$k.log 2>&1 & done
wait
cat $LOGS/h2rerun_*.log
echo "H2RERUN_DONE $(date -u +%FT%TZ)"
