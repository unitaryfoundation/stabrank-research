"""R16: sweep the block-grid search over several block profiles in one process.

usage:
  uv run --with numpy python scripts/r16_gridsweep.py seconds_each seed outdir "5,5,1" "4,4,3" ...
"""
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from r16_grid import complete, defect, prune
from r16_mb import mb_kernels

CAP = 60000


def run(prof, budget, seed, outdir):
    m = sum(prof)
    t0 = time.time()
    K, kd, shape = mb_kernels(prof, None, cross="all", cap=CAP, seed=seed)
    G = int(np.prod(shape))
    idx = np.indices(shape).reshape(len(shape), -1)
    mult = np.ones(G)
    for j, b in enumerate(prof):
        mult = mult * np.array([math.comb(b, int(n)) for n in idx[j]])
    sq = np.sqrt(mult)
    D = K * sq[None, :]
    keep = np.flatnonzero(np.linalg.norm(D, axis=1) > 1e-9)
    K, D = K[keep], D[keep]
    D = D / np.linalg.norm(D, axis=1)[:, None]
    tot = idx.sum(axis=0)
    T = np.array([(tot == k) * sq for k in range(m + 1)], dtype=np.complex128)
    T = T / np.linalg.norm(T, axis=1)[:, None]
    print(f"--- profile {prof} m={m} grid {shape}({G}) atoms {len(D)} target {T.shape[0]} "
          f"({time.time()-t0:.0f}s)", flush=True)
    rng = np.random.default_rng(seed)
    S = complete(D, T, [], rng, jitter=0.2)
    if S is None:
        print(f"    profile {prof}: NOT SPANNED by this dictionary", flush=True)
        return None
    S = prune(D, T, S)
    best, cur = list(S), list(S)
    print(f"    greedy {len(best)}  log2/m={math.log2(len(best))/m:.5f}", flush=True)
    it, since = 0, 0
    while time.time() - t0 < budget:
        it += 1
        kmax = max(3, min(max(10, len(cur) // 6), len(cur) // 2))
        if rng.random() < 0.1:
            kmax = max(3, len(cur) // 2)
        k = min(int(rng.integers(2, kmax + 1)), len(cur) - 1)
        drop = set(rng.choice(len(cur), size=k, replace=False).tolist())
        S = complete(D, T, [cur[i] for i in range(len(cur)) if i not in drop], rng,
                     jitter=0.0 if it % 4 == 0 else float(rng.uniform(0.05, 0.8)), cap=k + 14)
        since += 1
        if S is None:
            continue
        S = prune(D, T, S)
        if len(S) <= len(cur) or (len(S) == len(cur) + 1 and rng.random() < 0.03):
            cur = S
        if len(S) < len(best):
            best, since = list(S), 0
            print(f"    it {it}: BEST {len(best)}  log2/m={math.log2(len(best))/m:.5f} "
                  f"({time.time()-t0:.0f}s)", flush=True)
        if since > 300:
            cur, since = list(best), 0
    name = os.path.join(outdir, "r16_g" + "-".join(str(b) for b in prof) + ".npz")
    np.savez(name, sel=np.arange(len(best)), K=K[np.array(best)], prof=np.array(prof))
    print(f"RESULT profile {prof} m={m}: {len(best)}  log2/m={math.log2(len(best))/m:.5f}  "
          f"-> {name}", flush=True)
    return len(best)


def main():
    budget = float(sys.argv[1])
    seed = int(sys.argv[2])
    outdir = sys.argv[3]
    profs = [tuple(int(t) for t in a.split(",")) for a in sys.argv[4:]]
    table = {}
    for p in profs:
        r = run(p, budget, seed, outdir)
        if r is not None:
            m = sum(p)
            table.setdefault(m, []).append((r, p))
    print("SUMMARY", flush=True)
    for m in sorted(table):
        r, p = min(table[m])
        print(f"  m={m}: best {r} (profile {p})  log2/m={math.log2(r)/m:.5f}", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
