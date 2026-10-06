#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/orbits5-%j.out
# Orbit reduction of the rank-5 item lists (orbits5.py) under the groups in
# SYMGROUPS (G of 05b, order 384; Gp, the twisted group of symmetry5.py, order
# 24,576), on one node, for the routes in ROUTES (the class-B routes R1, R1p,
# R2, R3 and the class-C list "repeated"). Two debug jobs cover the list:
#   sbatch -q debug -t 00:30:00 -J sd-d72b-orbits-R3a --export=ALL,ROUTES=R3,PART=0/2 nersc/orbits5.sbatch
#   sbatch -q debug -t 00:30:00 -J sd-d72b-orbits-R3b --export=ALL,ROUTES=R3,PART=1/2 nersc/orbits5.sbatch
#   sbatch -q debug -t 00:30:00 -J sd-d72b-orbits-rest --export=ALL,ROUTES=R1+R1p+R2+repeated nersc/orbits5.sbatch
# then `python orbits5.py D72 merge --group Gp --write` (and G) unites the files.
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
: "${ROUTES:?}"
ROUTES=$(echo "$ROUTES" | tr "+" ",")      # sbatch --export splits on commas: pass R1+R1p+R2+repeated
SYMGROUPS=${SYMGROUPS:-"Gp G"}
PROCS=${PROCS:-250}
cd $PD
mkdir -p $LOGS/orbits
echo "ORBITS5_START $(date -u +%FT%TZ) $(hostname) groups=$SYMGROUPS procs=$PROCS routes=$ROUTES limit=${LIMIT:-0}"
test -f data/symmetry5_D72.npz || python symmetry5.py --write
for g in $SYMGROUPS; do
  args="D72 count --group $g --procs $PROCS --routes $ROUTES --write"
  [ -n "${LIMIT:-}" ] && args="$args --limit $LIMIT"
  [ -n "${PART:-}" ] && args="$args --part $PART"
  python orbits5.py $args 2>&1 | tee $LOGS/orbits/orbits5_${g}_$(echo $ROUTES | tr , _)${PART:+_part$(echo $PART | tr / o)}_$SLURM_JOB_ID.log
  echo "ORBITS5_GROUP_DONE $g $(date -u +%FT%TZ) rc=${PIPESTATUS[0]}"
done
echo "ORBITS5_DONE $(date -u +%FT%TZ)"
