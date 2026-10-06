#!/bin/bash
# Login node: submit the rank-5 batches of the partition over NODES node jobs.
#   bash nersc/launch_batches.sh LO-HI NODES "FLAGS"
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
RANGE=${1:?lo-hi}; NODES=${2:-1}; FLAGS=${3:-}
cd $PD
for i in $(seq 0 $((NODES - 1))); do
  sbatch --export=ALL,RANGE=$RANGE,PART=$i/$NODES,FLAGS="$FLAGS" $PD/nersc/batches.sbatch
done
squeue -u vrusso -o "%.12i %.20j %.8T %.10M %.6D %R" | grep -v fl-
