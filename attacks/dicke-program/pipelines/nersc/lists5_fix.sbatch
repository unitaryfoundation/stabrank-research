#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -t 00:30:00
#SBATCH -J sd-d72-lists2
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/lists2-%j.out
# The routes that failed in the first lists job (triples: wrong functional width; R1': dependent basis),
# then R3 and the merge; R2 and repeated re-run only if their parts are absent.
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
cd $PD
mkdir -p $LOGS/lists
echo "LISTS2_START $(date -u +%FT%TZ) $(hostname)"
{ for i in $(seq 0 31); do echo "triples --part $i/32"; done; echo "R1p";
  [ -s data/lists5_parts/repeated.json ] || echo "repeated";
  for i in $(seq 0 7); do [ -s data/lists5_parts/R2_${i}_8.json ] || echo "R2 --part $i/8"; done; } > $LOGS/lists/jobs2.txt
rm -f data/lists5_parts/triples_*.json
cat $LOGS/lists/jobs2.txt | xargs -P 64 -L 1 sh -c 'tag=$(echo "$0 $@" | tr " /" "__"); python lists5.py D72 route $0 "$@" > '"$LOGS"'/lists/$tag.log 2>&1 || echo "FAILED $tag"'
echo "ROUTES2_DONE $(date -u +%FT%TZ)"
python lists5.py D72 route R3 > $LOGS/lists/R3.log 2>&1; echo "R3 rc=$?"; tail -1 $LOGS/lists/R3.log
python lists5.py D72 merge --write > $LOGS/lists/merge.log 2>&1; echo "merge rc=$?"; tail -2 $LOGS/lists/merge.log
echo "LISTS2_DONE $(date -u +%FT%TZ)"
