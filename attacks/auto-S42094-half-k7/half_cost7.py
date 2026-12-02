"""c*(7): maximal affine cost of supports of images of |T>^7 (README of this round).

Same quotient reduction and exact zero test as ../auto-S42094-half-cost/half_cost.py,
with masks of 2^k = 128 bits (two uint64 halves), forms q processed in chunks, and the
coordinate-permutation symmetry of the T register:
  d = k: E = I and l = 1^w 0^(k-w), w = 0..k, all q;
  d = k-1: D = ker h, one h per weight 1..k (h = 1^w 0^(k-w)), all l and q;
  d <= k-2: every subspace, all l and q.
Cost: for each distinct zero set, a greedy cover by functionals proves c_g <= (current maximum) at most
points g; at the remaining points an exact search (branch on f with f(w0) = 1) decides.
Usage: half_cost7.py k [cmax]      (numpy; k = 6 reproduces S42095 as a check)
"""
import itertools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "auto-S42094-half-cost"))
from half_cost import rref_subspaces, pivots, wht  # noqa: E402

CHUNK = 1 << 14


def popcounts(x):
    x = np.asarray(x, dtype=np.int64)
    c = np.zeros_like(x)
    while np.any(x):
        c += x & 1
        x = x >> 1
    return c


def zero_masks(k, E, ls, out):
    d = len(E)
    P = pivots(E, k)
    freec = [j for j in range(k) if j not in P]
    U = np.arange(1 << d, dtype=np.int64)
    Eu = np.zeros(1 << d, dtype=np.int64)
    for i in range(d):
        Eu ^= ((U >> i) & 1) * E[i]
    A = 1 << (k - d)
    reps = np.zeros(A, dtype=np.int64)
    for t, j in enumerate(freec):
        reps |= ((np.arange(A) >> t) & 1) << j
    aE = popcounts(reps[:, None] ^ Eu[None, :])
    pairs = list(itertools.combinations(range(d), 2))
    nq = 1 << len(pairs)
    idx = (np.arange(A)[:, None] | (np.arange(1 << d)[None, :] << (k - d))).reshape(-1)
    lo = np.where(idx < 64, np.uint64(1) << (idx % 64).astype(np.uint64), np.uint64(0))
    hi = np.where(idx >= 64, np.uint64(1) << (idx % 64).astype(np.uint64), np.uint64(0))
    pu = [((U >> i) & (U >> j)) & 1 for (i, j) in pairs]
    for l in ls:
        lu = popcounts(U & l)
        for q0 in range(0, nq, CHUNK):
            qm = np.arange(q0, min(nq, q0 + CHUNK), dtype=np.int64)
            Q = np.zeros((len(qm), 1 << d), dtype=np.int64)
            for s, p in enumerate(pu):
                Q ^= ((qm[:, None] >> s) & 1) * p[None, :]
            e = (aE[None, :, :] + 2 * lu[None, None, :] + 4 * Q[:, None, :]) % 8
            ch = np.zeros((4,) + e.shape, dtype=np.int32)
            for r in range(4):
                ch[r] = (e == r).astype(np.int32) - (e == r + 4).astype(np.int32)
            zero = np.all(wht(ch) == 0, axis=0).reshape(len(qm), -1)
            mlo = np.bitwise_or.reduce(np.where(zero, lo[None], np.uint64(0)), axis=1)
            mhi = np.bitwise_or.reduce(np.where(zero, hi[None], np.uint64(0)), axis=1)
            for a, b in set(zip(mlo.tolist(), mhi.tolist())):
                out.add(int(a) | (int(b) << 64))


def tables(k):
    n = 1 << k
    return [sum(1 << w for w in range(n) if bin(w & f).count("1") & 1) for f in range(n)]


def translate(Z, g, n):
    W = 0
    while Z:
        z = (Z & -Z).bit_length() - 1
        W |= 1 << (z ^ g)
        Z &= Z - 1
    return W


def ok(R, c, H, n):
    """Exact: can c functionals f (each with f(w) = 1 on some of R) cover R?"""
    if R == 0:
        return True
    if c == 0:
        return False
    w0 = (R & -R).bit_length() - 1
    for f in range(1, n):
        if H[f] >> w0 & 1 and ok(R & ~H[f], c - 1, H, n):
            return True
    return False


def greedy(R, H, n, c):
    for _ in range(c):
        if R == 0:
            return True
        f = max(range(1, n), key=lambda f: (R & H[f]).bit_count())
        R &= ~H[f]
    return R == 0


def cost_max(Z, k, H, cmax):
    """max over g outside Z of c_g, capped at cmax + 1 (exact)."""
    n = 1 << k
    best, arg = 0, None
    for g in range(n):
        if Z >> g & 1:
            continue
        W = translate(Z, g, n)
        if W == 0:
            c = 0
        else:
            if best >= 1 and (greedy(W, H, n, best) or ok(W, best, H, n)):
                continue  # c_g <= best cannot raise the maximum
            c = best + 1
            while c <= cmax and not (greedy(W, H, n, c) or ok(W, c, H, n)):
                c += 1
        if c > best:
            best, arg = c, g
            if best > cmax:
                break
    return best, arg


def main(k, cmax):
    sets = set()
    n_fun = 0
    for d in range(k + 1):
        if d == k:
            jobs = [(list(1 << i for i in range(k)), [(1 << w) - 1 for w in range(k + 1)])]
        elif d == k - 1:
            jobs = []
            for w in range(1, k + 1):  # D = ker h, h = 1^w 0^(k-w)
                basis = [1 << j for j in range(w, k)] + [1 | (1 << j) for j in range(1, w)]
                jobs.append((basis, list(range(1 << d))))
        else:
            jobs = [(E, list(range(1 << d))) for E in rref_subspaces(k, d)]
        for E, ls in jobs:
            zero_masks(k, E, ls, sets)
            n_fun += len(ls) << (d * (d - 1) // 2)
        print(f"k={k} d={d}: {len(jobs)} subspaces, {len(sets)} distinct zero sets so far",
              flush=True)
    H = tables(k)
    full = (1 << (1 << k)) - 1
    hist, wit = {}, None
    for i, Z in enumerate(sorted(sets)):
        if Z == full:
            continue
        c, g = cost_max(Z, k, H, cmax)
        hist[c] = hist.get(c, 0) + 1
        if wit is None or c > wit[0]:
            wit = (c, g, Z)
        if i % 20000 == 0:
            print(f"  costed {i}: histogram {dict(sorted(hist.items()))}", flush=True)
    c, g, Z = wit
    print(f"k={k}: {n_fun} functions (symmetry-reduced), {len(sets)} distinct quotient zero "
          f"sets, cost histogram {dict(sorted(hist.items()))}, max {c}; witness g={g}, "
          f"Z={[z for z in range(1 << k) if Z >> z & 1]}", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 4)
