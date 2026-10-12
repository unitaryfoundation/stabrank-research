#!/usr/bin/env python3
"""Round 30 route 22: thin real cells.  P subset F_2^r (points), S subset F_2^r (characters, 0 in S),
N_P = ((-1)^{s.p}).  eps(P) = varpi-exponent of (W_P cap R^P)/N_P R^S  (= 2 * 2-adic).
Holed span V = span{chi_s 1_A} + span{delta_x : x notin P} on A = F_2^r (multiplicity |S|+1,
V^cell = V).  a_max(V) = varpi-exponent of (W_P cap R^P)/Gamma_P, Gamma_P spanned by restrictions
to P of real stabilizer states g with g|_P in W_P (complex states add nothing for real V).
usage: r30_22_pat.py r M extra trials seed [thr]"""
import sys
import random
import itertools
import numpy as np
from r30_22_lib import smith2, span_basis, quad_eval_space


def charmat(P, S):
    return [[1 - 2 * (bin(s & p).count("1") & 1) for s in S] for p in P]


def eps(P, S):
    v = smith2(charmat(P, S))
    return (2 * max(v) if v else 0), len(v)


def perp_basis(N):
    """integer basis of {phi : phi^T N = 0} via sympy-free rational nullspace (small sizes)."""
    from fractions import Fraction
    A = [[Fraction(x) for x in row] for row in zip(*N)]  # M x |P|
    m, n = len(A), len(A[0])
    piv, r = [], 0
    for c in range(n):
        k = next((i for i in range(r, m) if A[i][c] != 0), None)
        if k is None:
            continue
        A[r], A[k] = A[k], A[r]
        A[r] = [x / A[r][c] for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                A[i] = [a - A[i][c] * b for a, b in zip(A[i], A[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(n) if c not in piv]
    out = []
    for f in free:
        v = [Fraction(0)] * n
        v[f] = Fraction(1)
        for i, c in enumerate(piv):
            v[c] = -A[i][f]
        den = 1
        for x in v:
            den = den * x.denominator // np.gcd(den, x.denominator)
        out.append([int(x * den) for x in v])
    return out


def gamma_gens(P, N):
    """restrictions to P of real stabilizer states lying in W_P (one per +-ray)."""
    Phi = np.array(perp_basis(N), dtype=np.int64).reshape(-1, len(P))
    idx = {p: k for k, p in enumerate(P)}
    gens = []
    n = len(P)
    for mask in range(1, 1 << n):
        Q = [P[k] for k in range(n) if mask >> k & 1]
        fb, basis, q0 = quad_eval_space(Q)
        # aff(Q) cap P must equal Q
        if any(((p ^ q0) and _inspan(basis, p ^ q0)) or p == q0 for p in P if p not in Q):
            continue
        d = len(fb)
        B = np.array([[(f >> k) & 1 for k in range(len(Q))] for f in fb], dtype=np.int64)
        combos = np.array(list(itertools.product((0, 1), repeat=d)), dtype=np.int64)
        bits = (combos @ B) % 2  # all realisable sign exponents on Q
        U = np.zeros((len(bits), n), dtype=np.int64)
        cols = [idx[q] for q in Q]
        U[:, cols] = 1 - 2 * bits
        if Phi.size:
            ok = np.all((U @ Phi.T) == 0, axis=1)
            U = U[ok]
        U = U[U[:, cols[0]] == 1]  # one per +-ray
        gens.extend(U.tolist())
    return gens


def _inspan(basis, v):
    for b in basis:
        v = min(v, v ^ b)
    return v == 0
