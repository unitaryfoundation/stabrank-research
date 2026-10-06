#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -t 00:30:00
#SBATCH -J sd-d72-lists
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/lists-%j.out
# The rank-5 item lists (lists5.py): routes R1 (120 parts), R2 (8), triples (16),
# R1p, repeated in parallel; then R3 and the merge.
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
cd $PD
[ -s data/census5_D72_3.json ] || python census5.py D72 3 --min-depth -1 > $LOGS/census3.log 2>&1
[ -s data/census5_D72_4.json ] || { echo "MISSING data/census5_D72_4.json (push it from the laptop)"; exit 1; }
mkdir -p $LOGS/lists
echo "LISTS_START $(date -u +%FT%TZ) $(hostname)"
for i in $(seq 0 119); do echo "R1 --part $i/120"; done > $LOGS/lists/jobs.txt
for i in $(seq 0 7); do echo "R2 --part $i/8"; done >> $LOGS/lists/jobs.txt
for i in $(seq 0 15); do echo "triples --part $i/16"; done >> $LOGS/lists/jobs.txt
echo "R1p" >> $LOGS/lists/jobs.txt
echo "repeated" >> $LOGS/lists/jobs.txt
cat $LOGS/lists/jobs.txt | xargs -P 128 -L 1 sh -c 'tag=$(echo "$0 $@" | tr " /" "__"); python lists5.py D72 route $0 "$@" > '"$LOGS"'/lists/$tag.log 2>&1 || echo "FAILED $tag"'
echo "ROUTES_DONE $(date -u +%FT%TZ)"
python lists5.py D72 route R3 > $LOGS/lists/R3.log 2>&1; echo "R3 rc=$?"; tail -1 $LOGS/lists/R3.log
python lists5.py D72 merge --write > $LOGS/lists/merge.log 2>&1; echo "merge rc=$?"; tail -2 $LOGS/lists/merge.log
echo "LISTS_DONE $(date -u +%FT%TZ)"
