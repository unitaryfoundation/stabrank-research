#!/usr/bin/env python3
"""Round 29 route 33: own builders for the S1144 instances and the S1142 glued instances.
Point x = sum_i x_i 2^i.  Real character pieces (-1)^{sigma . Phi} 1_A, coefficient
(1/2^j) sum_{c in C} (-1)^{sigma . c}; residual of 1_{Lambda_2} paired into two-point states."""
from fractions import Fraction as Fr

import numpy as np


def pc(x):
    return bin(x).count("1")


def flat_pts(x0, rows):
    pts = [x0]
    for w in rows:
        pts = pts + [p ^ w for p in pts]
    assert len(set(pts)) == len(pts)
    return pts


def pt_state(n, pv):
    s = np.full(1 << n, -1, dtype=np.int64)
    for x, k in pv:
        s[x] = k % 4
    return s


def char_family(n, A, qs, C):
    """A: list of points; qs: functions x -> {0,1}; C: list of cell tuples. Pieces and coeffs
    whose sum is 1_{x in A : (q_1(x),...,q_j(x)) in C}."""
    j = len(qs)
    st, co = [], []
    for sg in range(1 << j):
        S = sum((-1) ** sum(((sg >> t) & 1) * c[t] for t in range(j)) for c in C)
        if S == 0:
            continue
        st.append(pt_state(n, [(x, 2 * (sum(((sg >> t) & 1) * qs[t](x) for t in range(j)) % 2))
                               for x in A]))
        co.append((Fr(S, 1 << j), Fr(0)))
    return st, co


def residual_pairs(n, st, co, target):
    """complete sum to target with two-point (one-point) states; residual values must be +-1."""
    val = [Fr(0)] * (1 << n)
    for s, (a, b) in zip(st, co):
        assert b == 0
        for x in np.nonzero(s >= 0)[0]:
            val[x] += a * (1 if s[x] == 0 else -1)
    res = [(x, target(x) - val[x]) for x in range(1 << n) if target(x) != val[x]]
    assert all(r in (1, -1) for _, r in res), "residual not +-1"
    st, co = list(st), list(co)
    for i in range(0, len(res), 2):
        st.append(pt_state(n, [(x, 0 if r == 1 else 2) for x, r in res[i:i + 2]]))
        co.append((Fr(1), Fr(0)))
    return st, co, res


def quad_from_Q(Q, c):
    """q(x) = b^T Q b + c mod 2 (Q full m x m 0/1 matrix, as in route 27's JSON records)."""
    m = len(Q)

    def q(x):
        b = [(x >> i) & 1 for i in range(m)]
        return (sum(Q[i][k] * b[i] * b[k] for i in range(m) for k in range(m)) + c) % 2
    return q


def poly(monos, const):
    """q = const + sum of monomials (tuples of coordinates) mod 2."""
    def q(x):
        return (const + sum(all((x >> i) & 1 for i in mo) for mo in monos)) % 2
    return q


def layer2(x):
    return 1 if pc(x) == 2 else 0
