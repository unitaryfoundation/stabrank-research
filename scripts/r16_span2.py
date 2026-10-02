"""R16: stronger search for a small stabilizer spanning set of Sym_m over the 2-block
dictionary (r16_common.Dict2).  Plateau-accepting drop-k local search with jittered
greedy completion, periodic cold restarts, and a global best.

usage: uv run --with numpy python scripts/r16_span2.py m seconds seed out.npz [seedfile]
"""
import math
import sys
import time

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from r16_common import Dict2, dicke_onb
from r16_span import complete, defect, prune


def main():
    m = int(sys.argv[1])
    budget = float(sys.argv[2])
    seed = int(sys.argv[3])
    out = sys.argv[4] if len(sys.argv) > 4 else f"/tmp/r16_m{m}_2.npz"
    seedfile = sys.argv[5] if len(sys.argv) > 5 else None
    t0 = time.time()
    D = Dict2(m)
    T = dicke_onb(m)
    print(f"m={m} dict {D.counts} total {D.total}", flush=True)
    rng = np.random.default_rng(seed)
    best = bestv = None
    cur = curv = None
    if seedfile:
        z = np.load(seedfile, allow_pickle=True)
        cur = [tuple(int(t) for t in a) for a in z["ids"]]
        curv = [D.atom(*a) for a in cur]
        cur, curv = prune(D, T, cur, curv)
        best, bestv = list(cur), list(curv)
        print(f"seed: {len(best)}", flush=True)
    it = 0
    since = 0
    while time.time() - t0 < budget:
        it += 1
        if cur is None or since > 400:
            S, V = complete(D, T, [], [], rng, jitter=rng.uniform(0.0, 0.5))
            if S is None:
                continue
            S, V = prune(D, T, S, V)
            cur, curv = S, V
            since = 0
            print(f"  it {it}: cold restart -> {len(cur)} ({time.time()-t0:.0f}s)", flush=True)
        else:
            k = int(rng.integers(2, 9))
            k = min(k, len(cur) - 1)
            drop = set(rng.choice(len(cur), size=k, replace=False).tolist())
            keep = [cur[i] for i in range(len(cur)) if i not in drop]
            keepv = [curv[i] for i in range(len(cur)) if i not in drop]
            S, V = complete(D, T, keep, keepv, rng,
                            jitter=0.0 if it % 4 == 0 else rng.uniform(0.1, 0.6),
                            cap=k + 10)
            if S is None:
                since += 1
                continue
            S, V = prune(D, T, S, V)
            if len(S) < len(cur) or (len(S) == len(cur) and rng.random() < 0.85):
                cur, curv = S, V
            since += 1
        if best is None or len(cur) < len(best):
            best, bestv = list(cur), list(curv)
            since = 0
            np.savez(out, ids=np.array(best), vecs=np.array(bestv))
            print(f"  it {it}: BEST {len(best)}  log2/m={math.log2(len(best))/m:.5f} "
                  f"({time.time()-t0:.0f}s)", flush=True)
        if it % 200 == 0:
            print(f"  it {it} cur {len(cur)} best {len(best)} ({time.time()-t0:.0f}s)", flush=True)
    print(f"RESULT m={m} S(m) <= {len(best)}  log2/m={math.log2(len(best))/m:.5f}  iters={it}",
          flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
