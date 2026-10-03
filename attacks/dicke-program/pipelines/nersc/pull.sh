#!/bin/bash
# Pull the rank-5 records and small data products back to the laptop (research repo).
#   bash nersc/pull.sh
PIPE=$(cd "$(dirname "$0")/.." && pwd)
NERSC=${NERSC:-perlmutter.nersc.gov}
SRC=/global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke
rsync -az -e ssh "$NERSC:$SRC/results/D72_rank5/" "$PIPE/results/D72_rank5/"
rsync -az -e ssh --include 'census5_D72_5_summary.json' --include 'lists5_D72.json' --include 'partition5_D72.json' \
  --include 'rates5_D72.json' --include 'census5_D72_3.json' --include 'census5_D72_4.json' --exclude '*' \
  "$NERSC:$SRC/data/" "$PIPE/data/"
mkdir -p "$PIPE/results/D72_rank5/logs"
rsync -az -e ssh --include '*.out' --include '*.log' --exclude 'census/' --exclude 'measure/' --exclude 'controls/' --exclude 'lists/' --exclude '*/' \
  "$NERSC:/global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/" "$PIPE/results/D72_rank5/logs/"
echo "PULL_DONE $(date -u +%FT%TZ)"
