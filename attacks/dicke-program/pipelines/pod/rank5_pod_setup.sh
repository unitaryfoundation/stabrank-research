#!/bin/bash
# Fresh-pod setup for the rank-5 census at D(7,2) (RANK5_DESIGN.md, section 7).
# Run from the laptop, from the private-dicke worktree root:
#
#   bash research/private_dicke/pod/rank5_pod_setup.sh HOST PORT [KEY]
#
# It rsyncs this working tree (without .venv, build, and .git; the commit hash
# goes into GIT_COMMIT for the census records) to root@HOST:/root/stabrank-dicke,
# installs uv, gcc-10, and cmake if missing, builds the extension with
# CC=gcc-10 CXX=g++-10 (the default gcc 9 of the RunPod image lacks C++20
# headers), checks that the census kernel imports, and runs the controls
# (census5.py D72 control, about 4 pod minutes) and the kernel's pytest file.
# Every step prints a marker; the log is /root/logs/rank5_setup.log on the pod.
set -u
HOST=${1:?host}
PORT=${2:?port}
KEY=${3:-$HOME/.ssh/id_ed25519}
SSH="ssh -i $KEY -p $PORT -o StrictHostKeyChecking=accept-new root@$HOST"
SRC=$(cd "$(dirname "$0")/../../.." && pwd)
DEST=/root/stabrank-dicke

cd "$SRC" || exit 1
git rev-parse HEAD > GIT_COMMIT
echo "RANK5_SETUP_START $(date -u +%FT%TZ) from $SRC at $(cat GIT_COMMIT) to root@$HOST:$PORT"
$SSH 'mkdir -p /root/stabrank-dicke /root/logs' || exit 1
rsync -az --delete -e "ssh -i $KEY -p $PORT" \
  --exclude .venv --exclude build --exclude .git --exclude '__pycache__' --exclude '.pytest_cache' \
  --exclude 'research/private_dicke/results/' \
  "$SRC/" "root@$HOST:$DEST/" || exit 1
echo "RANK5_RSYNC_DONE $(date -u +%FT%TZ)"

$SSH 'bash -s' <<'REMOTE' 2>&1 | tee -a /dev/stderr | grep -E '^RANK5_|rc=|version|passed|failed|PASSED|FAILED'
set -u
export PATH=$HOME/.local/bin:$PATH
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /root/stabrank-dicke || exit 1
exec > >(tee -a /root/logs/rank5_setup.log) 2>&1
echo "RANK5_REMOTE_START $(date -u +%FT%TZ) host $(hostname) cpus $(nproc) mem $(free -g | awk '/Mem/{print $2}')G"
command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh
command -v gcc-10 >/dev/null || { apt-get update -qq && apt-get install -y -qq gcc-10 g++-10; }
command -v cmake >/dev/null || uv tool install cmake
command -v rsync >/dev/null || apt-get install -y -qq rsync
echo "toolchain: $(uv --version) | $(gcc-10 --version | head -1) | $(cmake --version | head -1)"
export CC=gcc-10 CXX=g++-10 CMAKE_BUILD_PARALLEL_LEVEL=8
uv sync --extra challenge --extra test --reinstall-package stabrank; echo "uv sync rc=$?"
uv run python -c "from stabrank import stabrank_core as c; print('kernel', c.dicke_census_version())"; echo "import rc=$?"
echo "RANK5_BUILD_DONE $(date -u +%FT%TZ)"
nice -n 19 uv run python -m pytest -q tests/test_dicke_census.py 2>&1 | tail -3; echo "pytest rc=${PIPESTATUS[0]}"
nice -n 19 uv run python research/private_dicke/census5.py D72 control 2>&1 | tail -12; echo "control rc=${PIPESTATUS[0]}"
echo "RANK5_CONTROLS_DONE $(date -u +%FT%TZ)"
REMOTE
echo "RANK5_SETUP_DONE $(date -u +%FT%TZ)"
