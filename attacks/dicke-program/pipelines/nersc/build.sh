#!/bin/bash
# Build the stabrank extension (census kernel) into venv-d72 on a Perlmutter
# login node and run the kernel tests. Run through nersc/sync.sh --build or
# directly: bash .../nersc/build.sh. Log: logs/d72/build.log.
set -u
D=/global/cfs/cdirs/gen0030/vrusso/stabrank-dicke
module load python/3.13-26.8.1
source $D/venv-d72/bin/activate
cd $D/repo/stabrank || exit 1
exec > >(tee -a $D/logs/d72/build.log) 2>&1
echo "BUILD_START $(date -u +%FT%TZ) $(hostname) $(cat GIT_COMMIT | tr '\n' ' ')"
export CC=gcc CXX=g++ CMAKE_BUILD_PARALLEL_LEVEL=16 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
pip install --no-build-isolation -q -e . 2>&1 | tail -5; echo "pip rc=${PIPESTATUS[0]}"
python -c "from stabrank import stabrank_core as c; print('kernel', c.dicke_census_version())"; echo "import rc=$?"
python -m pytest -q tests/test_dicke_census.py 2>&1 | tail -3; echo "pytest rc=${PIPESTATUS[0]}"
echo "BUILD_DONE $(date -u +%FT%TZ)"
