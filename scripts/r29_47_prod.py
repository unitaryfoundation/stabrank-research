#!/usr/bin/env python3
"""Round 29 route 47: product lifts with k = 2 ancillas of two-strand chain vectors.
A product lift is t~ = sum_y |y> t_y with t_y 0/1 vectors of V such that for every piece l the
column (x_l(t_y))_y is 0 or proportional to a stabilizer state on 2 qubits; then chi(t~) <= M and
Phi_phi t~ = c = sum_y phi(y) t_y.  Lossless iff chi(c) = M, excluded when the edge DP bound < M.
Enumerates ordered 4-tuples (t_00, t_01, t_10, t_11) (0 allowed) pairwise compatible (nonzero
entries of every column differ by mu_4), column supports of size != 3, Clifford sign at size 4;
for every 2-qubit phi of r29_47_phis with > 2 value classes reports (depth, DP) of c.
Usage: python scripts/r29_47_prod.py m L seed [show]
"""
import sys, os, random, itertools
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r29_03_halving as h03
import r29_47_vals as V

PHIS = {"1111": (0, 0, 0, 0), "111-1": (0, 0, 0, 2), "11ii": (0, 0, 1, 1), "11i-i": (0, 0, 1, 3)}
CODE = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}


def zero_one(ch):
    cs = V.cells(ch)
    M = len(ch["states"])
    w, P = V.exact_relation(cs["sig"], M)
    N, den = V.left_inverse(P, w, M)
    sat = [[F] + [x for hn in lv for x in hn] for F, lv in cs["strands"]]
    allat = sat[0] + sat[1] + [cs["nu"]]
    vecs = []
    for bits in itertools.product((0, 1), repeat=len(allat)):
        if sum(w[a] * b for a, b in zip(allat, bits)) == 0:
            cv = [0] * cs["K"]
            for a, b in zip(allat, bits):
                cv[a] = b
            vecs.append(cv)
    X = [tuple(Fr(int(v), den) for v in N @ np.array(cv, dtype=np.int64)) for cv in vecs]
    return cs, N, den, sat, vecs, X


def ratio_ok(a, b):
    """a, b rational (real) coordinates: both nonzero must have a/b = +-1 (real mu_4)."""
    return a == 0 or b == 0 or abs(a) == abs(b)


def column_ok(col):
    nz = [j for j in range(4) if col[j] != 0]
    if len(nz) == 3:
        return False
    if len(nz) == 4:
        return col[0] * col[3] == col[1] * col[2] or col[0] * col[3] == -col[1] * col[2]
    return True


def main(m, L, seed, show):
    rng = random.Random(seed)
    ch = None
    while ch is None:
        ch = h03.build(m, L, rng, False)
    cs, N, den, sat, vecs, X = zero_one(ch)
    M = len(ch["states"])
    nv = len(vecs)
    comp = [[all(ratio_ok(X[i][l], X[j][l]) for l in range(M)) for j in range(nv)] for i in range(nv)]
    print("m=%d L=%d seed=%d M=%d 0/1 vectors (incl. 0)=%d compatible pairs=%d" %
          (m, L, seed, M, nv, sum(map(sum, comp))), flush=True)
    hist = {p: {} for p in PHIS}
    cands = {p: [] for p in PHIS}
    ntup = 0
    for i0 in range(nv):
        for i1 in range(nv):
            if not comp[i0][i1]:
                continue
            for i2 in range(nv):
                if not (comp[i0][i2] and comp[i1][i2]):
                    continue
                for i3 in range(nv):
                    if not (comp[i0][i3] and comp[i1][i3] and comp[i2][i3]):
                        continue
                    tup = (i0, i1, i2, i3)
                    if not all(column_ok([X[i][l] for i in tup]) for l in range(M)):
                        continue
                    ntup += 1
                    for p, codes in PHIS.items():
                        cv = [(sum(CODE[c][0] * vecs[i][a] for c, i in zip(codes, tup)),
                               sum(CODE[c][1] * vecs[i][a] for c, i in zip(codes, tup)))
                              for a in range(cs["K"])]
                        if all(z == (0, 0) for z in cv):
                            continue
                        e = V.depth(N, den, cv)
                        sv = [tuple((cv[sat[a][1 + 2 * j]], cv[sat[a][2 + 2 * j]]) for j in range(L))
                              for a in (0, 1)]
                        ub = V.total_cost((cv[sat[0][0]], cv[sat[1][0]]), cv[cs["nu"]], sv)
                        hist[p][(e, ub)] = hist[p].get((e, ub), 0) + 1
                        if ub >= M:
                            cands[p].append((e, ub, tup))
    print("product 4-tuples:", ntup, flush=True)
    for p in PHIS:
        print(" phi=%s (depth,DP):count %s" % (p, dict(sorted(hist[p].items()))), flush=True)
        print("   DP>=M: %d, max depth among them %s" % (len(cands[p]), max((c[0] for c in cands[p]), default=None)))
        for c in sorted(cands[p], reverse=True)[:show]:
            print("   cand", c, flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    main(int(a[0]), int(a[1]), int(a[2]), int(a[3]) if len(a) > 3 else 3)
