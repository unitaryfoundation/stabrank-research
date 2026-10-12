#!/usr/bin/env python3
"""Round 30 route 17: check of Example C2(b).  V = F_2^{2m} + wedge^2, Z the standard symplectic
form, zeta(a ^ b) = Z(a,b); pieces A_a = {(x, x^a) : Z(x,a) = 1}, a != 0, inside the affine
hyperplane zeta(w) = 1.  Checks: each A_a is a flat of dimension 2m-1, every point of the union is
on exactly two pieces, the partner of (x, x^a) on A_a is A_{a+x}, the columns are flats, the cover
graph is a ~ b iff Z(a,b) = 1, and (m = 2) its exact maximum cut and beta.  Usage: r30_17_dho.py M"""
import itertools
import sys
from r30_17_lib import is_flat_mask


def main(m):
    d1 = 2 * m
    pairs = list(itertools.combinations(range(d1), 2))
    idx = {p: i for i, p in enumerate(pairs)}

    def wedge(x, a):  # coordinates of x ^ a in the basis e_i ^ e_j (i < j)
        w = 0
        for (i, j), k in idx.items():
            if (((x >> i) & 1) & ((a >> j) & 1)) ^ (((x >> j) & 1) & ((a >> i) & 1)):
                w |= 1 << k
        return w

    def Z(x, a):
        return sum(((x >> (2 * i)) & 1) * ((a >> (2 * i + 1)) & 1) +
                   ((x >> (2 * i + 1)) & 1) * ((a >> (2 * i)) & 1) for i in range(m)) & 1
    zeta_pairs = [idx[(2 * i, 2 * i + 1)] for i in range(m)]  # zeta(e_{2i} ^ e_{2i+1}) = 1

    def pt(x, a):
        w = wedge(x, a)
        assert sum((w >> k) & 1 for k in zeta_pairs) % 2 == Z(x, a)
        return x | (w << d1)
    pieces = {}
    for a in range(1, 1 << d1):
        pieces[a] = sorted(pt(x, a) for x in range(1 << d1) if Z(x, a) == 1)
    cnt = {}
    for a, P in pieces.items():
        S, x0 = set(P), P[0]
        assert len(P) == 1 << (d1 - 1) and all((u ^ v ^ x0) in S for u in P for v in P)
        for p in P:
            cnt.setdefault(p, []).append(a)
    assert all(len(v) == 2 for v in cnt.values())
    assert all(v[0] ^ v[1] == (p & ((1 << d1) - 1)) for p, v in cnt.items())
    cols = {}
    for p in cnt:
        cols.setdefault(p & ((1 << d1) - 1), []).append(p >> d1)
    flat_cols = sum(1 for c in cols.values() if is_flat_mask(sum(1 << w for w in c)))
    K = len(pieces)
    E = [(a, b) for a in pieces for b in pieces if a < b and set(pieces[a]) & set(pieces[b])]
    assert all(Z(a, b) == 1 for a, b in E) and len(E) == sum(
        1 for a in pieces for b in pieces if a < b and Z(a, b) == 1)
    print("m=%d: K=%d pieces of dim %d, |U|=%d, exact 2-cover, partner a+x; columns %d (flat %d);"
          " |E|=%d" % (m, K, d1 - 1, len(cnt), len(cols), flat_cols, len(E)), flush=True)
    if K <= 15:
        keys = sorted(pieces)
        pos = {a: i for i, a in enumerate(keys)}
        best = max(sum(1 for a, b in E if ((c >> pos[a]) & 1) != ((c >> pos[b]) & 1))
                   for c in range(1 << (K - 1)))
        print("   maxcut %d, beta %d, bound |E|/2 + 2^(m-1) K/4 = %.1f" %
              (best, len(E) - best, len(E) / 2 + 2 ** (m - 1) * K / 4), flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]))
