"""r30_08_rho2.py -- F2 flat rank rho_2(t mod 2) <= K tests for symmetric targets, n <= 6.

rho_2(f) = least number of affine-flat indicators summing to f over F2 (S0342).  Functions on
F_2^n are 2^n-bit masks (n <= 6: uint64).  All affine flats are enumerated (direction spaces
by RREF bases, all cosets).  Tests: K = 1 (f a flat), K = 2 (f + A in flats), K = 3 (for every
A1: f + A1 + flats meets flats, vectorised), K = 4 at n <= 5 (meet in the middle on pair sums).
By S0346(1) (valid for integral targets, S1429), rho_2 > chi forces e_min >= 2.
Usage: python scripts/r30_08_rho2.py N KMAX S1;S2;...   (S as j1,j2,..; 'all' = every S)
"""
import sys, itertools
import numpy as np


def flats(n):
    N = 1 << n
    out = set()
    for k in range(n + 1):
        for basis in itertools.combinations(range(1, N), k):
            span = [0]
            for b in basis:
                span = span + [s ^ b for s in span]
            if len(set(span)) != (1 << k):
                continue
            for a in range(N):
                m = 0
                for s in span:
                    m |= 1 << (a ^ s)
                out.add(m)
        # (combinations over all k-subsets is wasteful but n <= 6, k small: see below)
    return np.array(sorted(out), dtype=np.uint64)


def flats_fast(n):
    from r29_41_stab import subspaces
    N = 1 << n
    out = set()
    for k in range(n + 1):
        for rows, piv in subspaces(n, k):
            span = [0]
            for b in rows:
                span = span + [s ^ b for s in span]
            for a in range(N):
                m = 0
                for s in span:
                    m |= 1 << (a ^ s)
                out.add(m)
    return np.array(sorted(out), dtype=np.uint64)


def rho2_le(f, F, K):
    """True iff f is a sum of <= K flats (F sorted uint64 array)."""
    f = np.uint64(f)
    if f == 0:
        return True
    if K >= 1 and np.isin(f, F):
        return True
    if K >= 2 and np.isin(f ^ F, F).any():
        return True
    if K >= 3:
        for A in F:
            if np.isin(f ^ A ^ F, F).any():
                return True
    if K >= 4:
        P = np.unique((F[:, None] ^ F[None, :]).ravel())
        if np.isin(f ^ P, P).any():
            return True
    if K >= 5:
        raise ValueError("K <= 4 only")
    return False


if __name__ == "__main__":
    import os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    n, K = int(sys.argv[1]), int(sys.argv[2])
    F = flats_fast(n)
    print("n=%d flats=%d" % (n, len(F)), flush=True)
    pc = [bin(x).count("1") for x in range(1 << n)]
    sets = [frozenset(int(j) for j in s.split(",")) for s in sys.argv[3].split(";")]
    for S in sets:
        f = sum(1 << x for x in range(1 << n) if pc[x] in S)
        r = next((k for k in range(K + 1) if rho2_le(f, F, k)), None)
        print("n=%d S={%s} rho_2 %s" % (n, ",".join(map(str, sorted(S))),
              "= %d" % r if r is not None else "> %d" % K), flush=True)
