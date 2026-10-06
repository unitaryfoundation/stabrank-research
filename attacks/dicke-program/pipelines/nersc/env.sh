# Environment for the rank-5 D(7,2) campaign on Perlmutter (source it).
D=/global/cfs/cdirs/gen0030/vrusso/stabrank-dicke
module load python/3.13-26.8.1
source $D/venv-d72/bin/activate
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
REPO=$D/repo/stabrank
PD=$REPO/research/private_dicke
OUT=$D/out/d72
LOGS=$D/logs/d72
mkdir -p $OUT $LOGS
