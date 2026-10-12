#!/usr/bin/env python3
"""Round 29 route 17: real pattern sets P in F_2^5 (0 in P) with eps(P) >= 6 (S0545).
uv run --with numpy python scripts/r29_17_eps.py
eps(P) = varpi-exponent of tors(R^P / N_P R^6) = 2 * (2-adic exponent) for the +-1 matrix N_P
with rows (1, (-1)^{p_1}, ..., (-1)^{p_5}).  Own vectorised Smith form over Z/2^12 (minimal-
valuation pivots); self-tested against the determinantal-divisor routine of r29_17_v4.py."""
import itertools, os, random, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_17_v4 import smith_v2  # noqa: E402

L = 12
MOD = 1 << L
V2T = np.array([L] + [((x & -x).bit_length() - 1) for x in range(1, MOD)], dtype=np.int64)
ROW = np.array([[1] + [1 - 2 * (p >> j & 1) for j in range(5)] for p in range(32)], dtype=np.int64)


def eps2(A):
    """A: (B,K,C) integer matrices; returns the largest 2-adic invariant-factor exponent (L if rank < C)."""
    A = A % MOD
    Bn, K, C = A.shape
    ar = np.arange(Bn)
    out = np.zeros(Bn, dtype=np.int64)
    for t in range(C):
        flat = V2T[A[:, t:, t:]].reshape(Bn, -1)
        idx = flat.argmin(axis=1)
        vmin = flat[ar, idx]
        ri, ci = idx // (C - t) + t, idx % (C - t) + t
        out = np.maximum(out, vmin)
        tmp = A[ar, t, :].copy(); A[ar, t, :] = A[ar, ri, :]; A[ar, ri, :] = tmp
        tmp = A[ar, :, t].copy(); A[ar, :, t] = A[ar, :, ci]; A[ar, :, ci] = tmp
        u = A[ar, t, t] >> np.minimum(vmin, L - 1)
        x = u.copy()
        for _ in range(4):
            x = (x * (2 - u * x)) % MOD
        f = ((A[:, t + 1:, t] >> vmin[:, None]) * x[:, None]) % MOD
        A[:, t + 1:, :] = (A[:, t + 1:, :] - f[:, :, None] * A[:, t, None, :]) % MOD
        A[:, t, t + 1:] = 0
    return out


def deep_sets():
    """all P (tuples, 0 first) with rank 6 and eps(P) >= 6, |P| <= 8; plus the 9-point check."""
    deep = []
    for k in (6, 7, 8):
        combos = np.array(list(itertools.combinations(range(1, 32), k - 1)), dtype=np.int64)
        P = np.hstack([np.zeros((len(combos), 1), dtype=np.int64), combos])
        for c0 in range(0, len(P), 200000):
            ch = P[c0:c0 + 200000]
            e = eps2(ROW[ch])
            deep += [tuple(p) for p in ch[(e >= 3) & (e < L)]]
    ext = {tuple(sorted(p + (y,))) for p in deep if len(p) == 8 for y in range(32) if y not in p}
    ext = np.array(sorted(ext), dtype=np.int64)
    n9 = int(((eps2(ROW[ext]) >= 3) & (eps2(ROW[ext]) < L)).sum()) if len(ext) else 0
    return deep, len(ext), n9


if __name__ == "__main__":
    t0 = time.time()
    rng, bad = random.Random(5), 0
    for _ in range(300):
        k = rng.choice((6, 7, 8))
        P = [0] + rng.sample(range(1, 32), k - 1)
        e = eps2(ROW[np.array([P])])[0]
        if e < L:
            bad += int(e != max(smith_v2(ROW[P].tolist())))
    print("self-test vs determinantal divisors, 300 random P: mismatches", bad, "(%.0fs)" % (time.time() - t0))
    deep, n_ext, n9 = deep_sets()
    sizes = {k: sum(len(p) == k for p in deep) for k in (6, 7, 8)}
    print("deep sets (eps >= 6, 0 in P):", len(deep), "by size", sizes, "(%.0fs)" % (time.time() - t0))
    print("9-point extensions of deep 8-sets:", n_ext, "deep among them:", n9)
    perms = list(itertools.permutations(range(5)))
    mp = lambda p, s: sum((p >> j & 1) << s[j] for j in range(5))
    canon = {min(tuple(sorted(mp(p, s) for p in P)) for s in perms) for P in deep}
    print("classes up to permutation of the 5 coordinates:", len(canon))
    tr = {tuple(sorted(p ^ y for p in P)) for P in deep for y in range(32)}
    ds = set(deep)
    print("translation closure (all 32 translates):", len(tr),
          "; translates containing 0 all in the deep list:", all(T in ds for T in tr if T[0] == 0))
