"""R16: block-grid search with a RESAMPLED kernel dictionary.

For t >= 4 blocks the kernel family f_1(n_1)...f_t(n_t) (-1)^{sum e_jl n_j n_l} 1[parity]
has 18^t 2^{C(t,2)} 3 members (2*10^7 at t=4), too many to hold.  Instead of a single random
sample we redraw the sample every `refresh` seconds and carry the current solution across
(its grid vectors are appended to the new dictionary), so over a long run the search sees an
arbitrarily large part of the family.

usage:
  uv run --with numpy python scripts/r16_grid2.py "5,5,3,2" seconds seed out.npz [cap] [refresh]
"""
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from r16_grid import complete, defect, prune
from r16_mb import mb_kernels


def build(prof, shape, sq, cap, seed, extra):
    """Dictionary (K, D) for one random draw, with `extra` kernels forced in at the front."""
    K, _, _ = mb_kernels(prof, None, cross="all", cap=cap, seed=seed)
    if len(extra):
        K = np.concatenate([np.asarray(extra), K], axis=0)
    D = K * sq[None, :]
    keep = np.flatnonzero(np.linalg.norm(D, axis=1) > 1e-9)
    K, D = K[keep], D[keep]
    D = D / np.linalg.norm(D, axis=1)[:, None]
    return K, D


def main():
    prof = tuple(int(t) for t in sys.argv[1].split(","))
    budget = float(sys.argv[2])
    seed = int(sys.argv[3])
    out = sys.argv[4]
    cap = int(sys.argv[5]) if len(sys.argv) > 5 and sys.argv[5] != "-" else 60000
    refresh = float(sys.argv[6]) if len(sys.argv) > 6 else 90.0
    seedfile = sys.argv[7] if len(sys.argv) > 7 and sys.argv[7] != "-" else None
    m = sum(prof)
    t0 = time.time()
    shape = tuple(b + 1 for b in prof)
    G = int(np.prod(shape))
    idx = np.indices(shape).reshape(len(shape), -1)
    mult = np.ones(G)
    for j, b in enumerate(prof):
        mult = mult * np.array([math.comb(b, int(n)) for n in idx[j]])
    sq = np.sqrt(mult)
    tot = idx.sum(axis=0)
    T = np.array([(tot == k) * sq for k in range(m + 1)], dtype=np.complex128)
    T = T / np.linalg.norm(T, axis=1)[:, None]
    rng = np.random.default_rng(seed)
    draw = 0
    seedK = np.load(seedfile)["K"] if seedfile else []
    K, D = build(prof, shape, sq, cap, seed + draw, seedK)
    print(f"profile {prof} m={m} grid {shape}({G}) atoms {len(D)} target {T.shape[0]} "
          f"cap={cap} refresh={refresh}s ({time.time()-t0:.0f}s)", flush=True)
    if len(seedK):
        S = prune(D, T, list(range(len(seedK))))
    else:
        S = complete(D, T, [], rng, jitter=0.2)
        if S is None:
            print("NOT SPANNED", flush=True)
            return
        S = prune(D, T, S)
    bestK = K[np.array(S)]
    print(f"greedy {len(S)}  log2/m={math.log2(len(S))/m:.5f}", flush=True)
    np.savez(out, sel=np.arange(len(bestK)), K=bestK, prof=np.array(prof))
    cur = list(S)
    it, since, tlast = 0, 0, time.time()
    while time.time() - t0 < budget:
        if time.time() - tlast > refresh:
            draw += 1
            K, D = build(prof, shape, sq, cap, seed + 1000 * draw, bestK)
            cur = list(range(len(bestK)))
            cur = prune(D, T, cur)
            tlast = time.time()
            print(f"  redraw {draw}: atoms {len(D)}, carried {len(cur)} "
                  f"({time.time()-t0:.0f}s)", flush=True)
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
        if len(S) < len(bestK):
            bestK = K[np.array(S)]
            since = 0
            np.savez(out, sel=np.arange(len(bestK)), K=bestK, prof=np.array(prof))
            print(f"  it {it}: BEST {len(bestK)}  log2/m={math.log2(len(bestK))/m:.5f} "
                  f"({time.time()-t0:.0f}s)", flush=True)
        if since > 300:
            cur = list(range(len(bestK)))
            K2, D2 = build(prof, shape, sq, cap, seed + 1000 * draw, bestK)
            K, D = K2, D2
            cur = prune(D, T, list(range(len(bestK))))
            since = 0
    print(f"RESULT profile {prof} m={m}: {len(bestK)}  "
          f"log2/m={math.log2(len(bestK))/m:.5f}  iters={it} draws={draw}", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
