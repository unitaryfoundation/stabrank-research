"""Koszul-flattening lower bounds on border rank for semidirect sums along A.

Pieces share party A (C^d, d = 2^b, indexed by bit strings x) and have
disjoint supports at B and C.  A piece is a subset S of the b qubits: the
qubits in S go to B, the others to C, and the piece is
    sum_x a_x (x) b_{S, x_S} (x) c_{S, x_{S^c}},
i.e. E_AB(2^|S|) (x) E_AC(2^(b-|S|)) with r = 1.  An extra factor r copies
the piece with a shared index k (E_BC(r)).

Usage: koszul.py b r S1 S2 ...   (each S as a string of qubit indices, '-' = empty)
Prints dims and Koszul bounds rank(T_A'^{^p})/C(n-1,p) for random
restrictions A -> A' of dimension n = 2p+1 (p = 1, 2) and the full A (p = 1).
"""
import sys
from itertools import combinations
from math import comb

import numpy as np


def build(b, r, subsets):
    d = 2 ** b
    blocksB, blocksC = [], []
    offB = offC = 0
    for S in subsets:
        nb, nc = 2 ** len(S), 2 ** (b - len(S))
        blocksB.append(offB)
        blocksC.append(offC)
        offB += nb * r
        offC += nc * r
    T = np.zeros((d, offB, offC))
    for S, oB, oC in zip(subsets, blocksB, blocksC):
        Sc = [q for q in range(b) if q not in S]
        for x in range(d):
            bits = [(x >> (b - 1 - q)) & 1 for q in range(b)]
            iB = int("".join(str(bits[q]) for q in S) or "0", 2)
            iC = int("".join(str(bits[q]) for q in Sc) or "0", 2)
            for k in range(r):
                T[x, oB + iB * r + k, oC + iC * r + k] = 1.0
    return T


def koszul(T, p):
    n, m, l = T.shape
    rowsets = list(combinations(range(n), p))
    colsets = list(combinations(range(n), p + 1))
    ridx = {s: i for i, s in enumerate(rowsets)}
    cidx = {s: i for i, s in enumerate(colsets)}
    K = np.zeros((len(colsets) * l, len(rowsets) * m))
    for s in rowsets:
        for k in range(n):
            if k in s:
                continue
            t = tuple(sorted(s + (k,)))
            sign = (-1) ** sum(1 for j in s if j < k)
            ci, ri = cidx[t], ridx[s]
            K[ci * l:(ci + 1) * l, ri * m:(ri + 1) * m] += sign * T[k].T
    rk = np.linalg.matrix_rank(K)
    return rk, comb(n - 1, p)


def main():
    args = [s for s in sys.argv[1:] if not s.startswith("p=")]
    popt = [s[2:] for s in sys.argv[1:] if s.startswith("p=")]
    b, r = int(args[0]), int(args[1])
    subsets = [tuple(int(c) for c in s) if s != "-" else () for s in args[2:]]
    T = build(b, r, subsets)
    d, m, l = T.shape
    print(f"b={b} r={r} pieces={args[2:]} dims A={d} B={m} C={l}")
    rng = np.random.default_rng(1)
    ps = [int(v) for v in (popt[0] if popt else "1,2,3").split(",")]
    for p in ps:
        n = 2 * p + 1
        if n > d:
            continue
        best = 0
        for _ in range(3):
            g = rng.standard_normal((n, d))
            Tp = np.einsum("ia,abc->ibc", g, T)
            rk, den = koszul(Tp, p)
            best = max(best, rk)
        print(f"  p={p} n={n}: rank {best}, bound {best / den:.3f}")
    rk, den = koszul(T, 1)
    print(f"  p=1 full A: rank {rk}, bound {rk / den:.3f}")


if __name__ == "__main__":
    main()
