#!/bin/bash
export PATH=$HOME/.local/bin:$PATH
cd ~/work/stabrank
export PYTHONPATH=../attacks/round11-fibre-sa
D=../attacks/round11-fibre-sa/n7; L=$D/remote4.log
run() { echo "=== $(date -u +%H:%M) sweep $* [FAMILY=$FAMILY POOL=$POOL TAG=$TAG]" >> $L; uv run python $D/sweep.py "$@" 2>/dev/null >> $L; }
# diverse rank-6 decompositions of T^6 through the pair slices (A = phi x T^4, p=4, k=2)
run 6 pair ZZIIII 1 4 2 6000 449 8 200000
run 6 pair XXIIII -1 4 2 6000 449 8 200000
uv run python - >> $L 2>&1 <<'PY'
import numpy as np, glob
fs=glob.glob('../attacks/round11-fibre-sa/n7/HITS_T6_pair_*_p4k2.npy'); P=np.concatenate([np.load(f) for f in fs]) if fs else np.zeros((0,6,64))
np.save('../attacks/round11-fibre-sa/n7/POOL_T6_r6.npy',P); print("T^6 pool:",P.shape,fs)
PY
N=$(uv run python -c "import numpy as np;print(len(np.load('$D/POOL_T6_r6.npy')))" 2>/dev/null)
if [ "${N:-0}" -ge 1 ]; then
  POOL=$D/POOL_T6_r6.npy TAG=_pool run 8 pair ZZIIIIII 1 6 5 $((4*N)) 200 6 250000     # rank 11 from the diverse pool
fi
# T^7 rank 8
run 7 pair ZZIIIII 1 7 1 4000 400 6 300000
run 7 pair ZZIIIII 1 6 2 6000 600 6 300000
run 7 pair XXIIIII -1 6 2 4000 400 6 300000
echo "=== $(date -u +%H:%M) QUEUE4 DONE" >> $L
