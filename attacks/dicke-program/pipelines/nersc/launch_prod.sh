#!/bin/bash
# Login node: production launch of the rank-5 exclusion at D(7,2) over the
# orbit-reduced lists (RANK5_DESIGN.md 9.6). Requires the complete census
# summary. Builds the partition, then submits NODES self-resubmitting 12 h
# node jobs (nersc/batches.sbatch) named sd-d72-prod-<i>.
#   bash nersc/launch_prod.sh NODES        (MAXRESUB, default 5: at most NODES x (MAXRESUB + 1) x 12 node-hours)
set -e
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
NODES=${1:?nodes}
cd $PD
export LISTS5_FILE=lists5_D72_orbits_Gp.json
python census5.py D72 summary | tail -2
python partition5.py D72 --lists $LISTS5_FILE --target-s 3600 | tail -2
B=$(python -c "import json; print(json.load(open('data/partition5_D72.json'))['batches'])")
echo "partition: $B batches"
FLAGS="--cover-cap 14400 --first-cap 600 --second-cap 600 --config-cap 3600"
for i in $(seq 0 $((NODES - 1))); do
  sbatch -J sd-d72-prod-$i --export=ALL,RANGE=0-$((B - 1)),PART=$i/$NODES,WORKERS=192,FLAGS="$FLAGS",LISTS5_FILE=$LISTS5_FILE,MAXRESUB=${MAXRESUB:-5} $PD/nersc/batches.sbatch
done
squeue -u vrusso -o "%.12i %.20j %.8T %.10M %.6D %R" | grep prod
