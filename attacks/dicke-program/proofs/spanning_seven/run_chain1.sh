#!/bin/zsh
cd /Users/vincent.russo/Projects/genesis/stabrank-research/attacks/dicke-program/proofs/spanning_seven
PY() { nice -n 19 uv run --with numpy --with sympy python -u "$@"; }
echo "### control [5] r=3"; PY codesearch.py 5 --r=3 --cases=codes
echo "### control [3] r=2"; PY codesearch.py 3 --r=2 --cases=codes
echo "### dictionary sizes"; PY - <<'PYEOF'
import sys; sys.path.insert(0, "../spanning_search")
from block_atoms import dictionary
import time
for prof in [[5,1,1],[4,3],[4,2,1],[3,3,1],[3,2,2],[4,1,1,1],[3,2,1,1],[2,2,2,1],[3,1,1,1,1],[2,2,1,1,1],[5,4],[5,3,1],[4,4,1],[3,3,3],[5,2,2],[4,3,2]]:
    t0 = time.time(); C, T, rows = dictionary(prof, complex_phases=True); print(prof, "states", C.shape[1], "grid rows", len(rows), "%.1fs" % (time.time()-t0), flush=True)
PYEOF
echo "### (5,2) r=5 full"; PY codesearch.py 5 2 --r=5
echo "### chain1 done"
