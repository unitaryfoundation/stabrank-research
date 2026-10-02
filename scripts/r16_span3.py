"""R16: ruin-and-recreate / annealed search for a small stabilizer spanning set of Sym_m
over the 2-block dictionary (r16_common.Dict2).

Move: drop k atoms from the current solution (k from 2 up to ~half of it), greedily
re-complete with a jittered subspace criterion, prune.  Accept anything not worse; accept
one-worse with probability p (annealing).  On stagnation, kick from the global best.

usage: uv run --with numpy python scripts/r16_span3.py m seconds seed out.npz [seedfile]
"""
import math
import sys
import time

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from r16_common import Dict2, dicke_onb
from r16_span import complete, prune


def main():
    m = int(sys.argv[1])
    budget = float(sys.argv[2])
    seed = int(sys.argv[3])
    out = sys.argv[4] if len(sys.argv) > 4 else f"/tmp/r16_m{m}_3.npz"
    seedfile = sys.argv[5] if len(sys.argv) > 5 else None
    t0 = time.time()
    D = Dict2(m)
    T = dicke_onb(m)
    print(f"m={m} dict {D.counts} total {D.total}", flush=True)
    rng = np.random.default_rng(seed)
    if seedfile:
        z = np.load(seedfile, allow_pickle=True)
        cur = [tuple(int(t) for t in a) for a in z["ids"]]
        curv = [D.atom(*a) for a in cur]
    else:
        cur, curv = complete(D, T, [], [], rng, jitter=0.2)
    cur, curv = prune(D, T, cur, curv)
    best, bestv = list(cur), list(curv)
    np.savez(out, ids=np.array(best), vecs=np.array(bestv))
    print(f"start {len(cur)}  log2/m={math.log2(len(cur))/m:.5f}", flush=True)
    it, since = 0, 0
    while time.time() - t0 < budget:
        it += 1
        kmax = max(3, min(8, len(cur) // 2))
        if rng.random() < 0.1:
            kmax = max(3, len(cur) // 2)
        k = int(rng.integers(2, kmax + 1))
        k = min(k, len(cur) - 1)
        drop = set(rng.choice(len(cur), size=k, replace=False).tolist())
        keep = [cur[i] for i in range(len(cur)) if i not in drop]
        keepv = [curv[i] for i in range(len(cur)) if i not in drop]
        S, V = complete(D, T, keep, keepv, rng,
                        jitter=0.0 if it % 4 == 0 else float(rng.uniform(0.05, 0.8)),
                        cap=k + 12)
        since += 1
        if S is None:
            continue
        S, V = prune(D, T, S, V)
        if len(S) <= len(cur) or (len(S) == len(cur) + 1 and rng.random() < 0.03):
            cur, curv = S, V
        if len(S) < len(best):
            best, bestv = list(S), list(V)
            since = 0
            np.savez(out, ids=np.array(best), vecs=np.array(bestv))
            print(f"  it {it}: BEST {len(best)}  log2/m={math.log2(len(best))/m:.5f} "
                  f"({time.time()-t0:.0f}s)", flush=True)
        if since > 200:
            cur, curv = list(best), list(bestv)
            since = 0
            print(f"  it {it}: kick back to best {len(best)} ({time.time()-t0:.0f}s)", flush=True)
        if it % 300 == 0:
            print(f"  it {it} cur {len(cur)} best {len(best)} ({time.time()-t0:.0f}s)", flush=True)
    print(f"RESULT m={m} S(m) <= {len(best)}  log2/m={math.log2(len(best))/m:.5f}  iters={it}",
          flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
