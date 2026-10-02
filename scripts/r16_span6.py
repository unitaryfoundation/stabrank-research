"""R16: annealed search over the COMBINED dictionary (all bipartitions with the r16_common
kernels, plus multi-block atoms on a sampled family of partitions, r16_mb).

usage:
  uv run --with numpy python scripts/r16_span6.py m spec seconds seed out.npz nparts fidx [cross] [cap] [seed.npz]
     spec   : target spec as in r16_span5 ('all', 'even', 'odd', 'zx:e,s', 'k1,k2,..')
     nparts : number of sampled partitions per multi-block size profile (0 = 2-block only)
     fidx   : 'all' or 'full' (only the 8 full-support symmetric block states) or
              'fe' (full + even + odd + delta_0 + delta_1), to keep the kernel count sane
"""
import math
import sys
import time

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from r16_common import Dict2
from r16_mb import Combined, DictMB
from r16_span import complete, prune
from r16_span5 import target

FULL = list(range(10, 18))
FE = [0, 1, 6, 7, 8, 9] + FULL
FIDX = {
    "all": None,
    "full": {3: FULL, 4: FULL, 5: FULL},
    "fe": {3: FE, 4: FULL, 5: FULL},
}


def profiles_for(m):
    """Multi-block size profiles worth sampling: 3 and 4 blocks, balanced-ish."""
    out = []
    for t in (3, 4):
        if m < 2 * t:
            continue
        base = m // t
        rem = m - base * t
        p = tuple(sorted([base + 1] * rem + [base] * (t - rem), reverse=True))
        if min(p) >= 2:
            out.append(p)
        # one skewed profile too
        if t == 3 and m >= 7:
            q = (m - 4, 2, 2) if m - 4 >= 2 else None
            if q and min(q) >= 2 and q not in out:
                out.append(q)
    return out


def main():
    m = int(sys.argv[1])
    spec = sys.argv[2]
    budget = float(sys.argv[3])
    seed = int(sys.argv[4])
    out = sys.argv[5]
    nparts = int(sys.argv[6])
    fkey = sys.argv[7]
    cross = sys.argv[8] if len(sys.argv) > 8 else "uniform"
    cap = int(sys.argv[9]) if len(sys.argv) > 9 and sys.argv[9] != "-" else None
    seedfile = sys.argv[10] if len(sys.argv) > 10 else None
    t0 = time.time()
    D2 = Dict2(m)
    if nparts > 0:
        profs = profiles_for(m)
        DM = DictMB(m, profs, nparts, seed=seed, fidx=FIDX[fkey], cross=cross, cap=cap)
        D = Combined(D2, DM)
        print(f"m={m} 2-block {D2.total} + multiblock {DM.counts} = {D.total} atoms "
              f"({time.time()-t0:.0f}s)", flush=True)
    else:
        D = D2
        print(f"m={m} 2-block only, {D2.total} atoms", flush=True)
    T = target(m, spec)
    print(f"spec={spec} target dim {T.shape[0]}", flush=True)
    rng = np.random.default_rng(seed)
    if seedfile:
        z = np.load(seedfile, allow_pickle=True)
        curv = [np.asarray(v, dtype=np.complex128) for v in z["vecs"]]
        cur = [(-1, -1, -1)] * len(curv)
    else:
        cur, curv = complete(D, T, [], [], rng, jitter=0.2)
    cur, curv = prune(D, T, cur, curv)
    best, bestv = list(cur), list(curv)
    np.savez(out, ids=np.array([[0, 0, 0]] * len(best)), vecs=np.array(bestv))
    print(f"start {len(cur)}", flush=True)
    it, since = 0, 0
    while time.time() - t0 < budget:
        it += 1
        kmax = max(3, min(8, len(cur) // 2))
        if rng.random() < 0.1:
            kmax = max(3, len(cur) // 2)
        k = min(int(rng.integers(2, kmax + 1)), len(cur) - 1)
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
            np.savez(out, ids=np.array([[0, 0, 0]] * len(best)), vecs=np.array(bestv))
            print(f"  it {it}: BEST {len(best)}  log2/m={math.log2(len(best))/m:.5f} "
                  f"({time.time()-t0:.0f}s)", flush=True)
        if since > 200:
            cur, curv = list(best), list(bestv)
            since = 0
        if it % 200 == 0:
            print(f"  it {it} cur {len(cur)} best {len(best)} ({time.time()-t0:.0f}s)", flush=True)
    print(f"RESULT m={m} spec={spec}: {len(best)} states", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
