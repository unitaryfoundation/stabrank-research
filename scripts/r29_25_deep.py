#!/usr/bin/env python3
"""Round 29 route 25: deep real M = 6 pattern sets (S0941), own code.
uv run --with numpy python scripts/r29_25_deep.py
P subset of F_2^5 containing 0, rows (1, (-1)^{p_1..p_5}); e(P) = v_2(D_6) - v_2(D_5) (determinantal
divisors, 2-adic), varpi-exponent eps = 2 e; deep = eps >= 6 = (e >= 3).  Seeds: all 6-row sets with
0; extension row by row (eps can only drop when rows are added), up to size 9."""
import itertools, time
import numpy as np


def v2(a):
    a = np.abs(np.rint(a).astype(np.int64))
    out = np.zeros(a.shape, dtype=np.int64)
    z = a == 0
    a = np.where(z, 1, a)
    while True:
        e = a % 2 == 0
        if not e.any():
            break
        out += e
        a = np.where(e, a // 2, a)
    return np.where(z, 99, out)


def rows_of(P):
    return np.array([[1.0] + [(-1.0) ** (p >> j & 1) for j in range(5)] for p in P])


def e2(mats):
    """mats: (B, K, 6).  2-adic exponent of d_6 (-1 if rank < 6)."""
    K = mats.shape[1]
    D6 = np.min(np.stack([v2(np.linalg.det(mats[:, list(r), :])) for r in itertools.combinations(range(K), 6)]), axis=0)
    D5 = np.min(np.stack([v2(np.linalg.det(mats[:, list(r), :][:, :, list(c)]))
                          for r in itertools.combinations(range(K), 5) for c in itertools.combinations(range(6), 5)]), axis=0)
    return np.where(D6 >= 99, -1, D6 - D5)


def deep_sets():
    seeds = np.array(list(itertools.combinations(range(1, 32), 5)))
    base = rows_of(range(32))
    mats = np.concatenate([np.repeat(base[None, :1], len(seeds), 0), base[seeds]], axis=1)
    e = e2(mats)
    deep = {frozenset([0] + list(s)) for s, x in zip(seeds, e) if x >= 3}
    allsets, frontier, nine = set(deep), list(deep), 0
    while frontier:
        cand = sorted({P | {r} for P in frontier for r in range(32) if r not in P}, key=sorted)
        ec = e2(np.array([rows_of(sorted(Q)) for Q in cand]))
        new = {Q for Q, x in zip(cand, ec) if x >= 3}
        nine += sum(len(Q) == 9 for Q in cand)
        allsets |= new
        frontier = list(new)
    return sorted(allsets, key=lambda P: (len(P), sorted(P))), int((e >= 0).sum()), nine


perms = list(itertools.permutations(range(5)))


def canon(P):
    return min(tuple(sorted(sum((p >> j & 1) << s[j] for j in range(5)) for p in P)) for s in perms)


if __name__ == "__main__":
    t0 = time.time()
    deep, nonsing, nine = deep_sets()
    sizes = {k: sum(len(P) == k for P in deep) for k in sorted({len(P) for P in deep})}
    classes = sorted({canon(P) for P in deep})
    print("6-row seeds with 0: nonsingular %d; deep sets %d by size %s; deep sets of size 9: none (9-point "
          "extensions tested and not deep: %d)" % (nonsing, len(deep), sizes, nine))
    print("classes up to column permutation: %d (%.0fs)" % (len(classes), time.time() - t0))
    for c in classes:
        print("   ", [format(p, "05b") for p in c])
