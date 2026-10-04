#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -t 00:30:00
#SBATCH -J sd-d72-prod-launch
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/prod_launch-%j.out
# Census summary, partition over the orbit-reduced lists, and the submission of the production node jobs.
bash /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/launch_prod.sh ${NODES:-8}
echo "PROD_LAUNCH_DONE $(date -u +%FT%TZ) rc=$?"
