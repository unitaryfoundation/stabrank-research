#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -t 00:30:00
#SBATCH -J sd-d72-lists3
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/lists3-%j.out
# R2 part 5 (dependent 3-cover fixed), R3 in 120 parts over the triples, the merge.
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
cd $PD
echo "LISTS3_START $(date -u +%FT%TZ) $(hostname)"
rm -f data/lists5_parts/R3*.json
{ echo "R2 --part 5/8"; for i in $(seq 0 119); do echo "R3 --part $i/120"; done; } > $LOGS/lists/jobs3.txt
cat $LOGS/lists/jobs3.txt | xargs -P 121 -L 1 sh -c 'tag=$(echo "$0 $@" | tr " /" "__"); python lists5.py D72 route $0 "$@" > '"$LOGS"'/lists/$tag.log 2>&1 || echo "FAILED $tag"'
echo "ROUTES3_DONE $(date -u +%FT%TZ)"
python lists5.py D72 merge --write > $LOGS/lists/merge.log 2>&1; echo "merge rc=$?"; tail -2 $LOGS/lists/merge.log
echo "LISTS3_DONE $(date -u +%FT%TZ)"
