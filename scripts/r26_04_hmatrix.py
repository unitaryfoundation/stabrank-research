#!/usr/bin/env python3
"""Round 26 route 04: largest elementary-divisor exponent h(M) over nonsingular M x M matrices
with entries in mu_4 (resp. +-1), normalised first row and column = 1 (row/column unit scaling
does not change elementary divisors).  This is the matrix-theoretic ceiling for single-flat
families (S0420): a_max(V) <= v(d_M(N')) for every nonsingular M x M row-submatrix N'.
Usage: python3 scripts/r26_04_hmatrix.py
"""
import sys, os, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import smith_exponents, I4


def run(M, alphabet, label):
    cnt = Counter()
    best = None
    free = (M - 1) * (M - 1)
    for entries in itertools.product(alphabet, repeat=free):
        rows = [[0] * M] + [[0] + list(entries[(r) * (M - 1):(r + 1) * (M - 1)]) for r in range(M - 1)]
        cols = [[I4[rows[i][j]] for i in range(M)] for j in range(M)]
        ex = smith_exponents(cols)
        if len(ex) < M:
            continue
        cnt[tuple(ex)] += 1
        if best is None or ex[-1] > best[0][-1]:
            best = (ex, rows)
    print(label, "M=%d" % M, "max exponent", best[0][-1], "example rows (powers of i):", best[1])
    for k, v in sorted(cnt.items(), key=lambda kv: kv[0][-1]):
        print("   ", k, v)


run(4, (0, 2), "real")
run(5, (0, 2), "real")
run(4, (0, 1, 2, 3), "mu4")
