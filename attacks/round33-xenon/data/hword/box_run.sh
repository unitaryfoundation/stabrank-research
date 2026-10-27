#!/bin/bash
# Launcher for the Brev box: set up a venv and start the long jobs with nohup.
# Usage (on the box): bash ~/hword/box_run.sh
set -e
cd ~/hword
export PATH="$HOME/.local/bin:$PATH"
mkdir -p results logs
if [ ! -d .venv ]; then
  uv venv --python 3.12 .venv >/dev/null 2>&1
  uv pip install --python .venv/bin/python numpy scipy highspy >/dev/null 2>&1
fi
PY=.venv/bin/python
$PY -c "import numpy, scipy, highspy; print('deps ok', numpy.__version__, scipy.__version__)"
# 1. independent brute-force verification of the k=6 +2 search (8 procs)
nohup $PY -u bruteforce_rank2.py --all 8 > logs/bruteforce_k6.log 2>&1 &
# 2. full MILPs (controls / upper-bound search), 6 threads each
nohup $PY -u run_ilp.py 6 14400 6 > logs/ilp_k6.log 2>&1 &
nohup $PY -u run_ilp.py 7 14400 6 > logs/ilp_k7.log 2>&1 &
# 3. substitution MILPs
nohup $PY -u substitution.py ilp 4 7200 4 > logs/subst_j4.log 2>&1 &
nohup $PY -u substitution.py ilp 5 14400 4 > logs/subst_j5.log 2>&1 &
sleep 2
echo "launched:"; pgrep -af "python -u" | grep -v pgrep
