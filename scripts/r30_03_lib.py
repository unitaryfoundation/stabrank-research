#!/usr/bin/env python3
"""Round 30 route 03 helpers: symmetric stabilizer rays as weight functions, exact Q(i) algebra.

A weight function is a tuple of length n+1 of Gaussian integers (re, im) in {0} u mu_4.
Exact arithmetic only (GQ from r26_04_amax: Fractions)."""
import os
import sys
from math import comb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import GQ, I4, is_stabilizer, smith_exponents  # noqa: E402,F401


def sym_rays(n):
    """the 18 symmetric rays (round 15 Prop 1) as weight functions on 0..n."""
    out = []
    for c in range(4):
        for d in range(2):
            out.append(tuple(I4[(c * w + 2 * d * comb(w, 2)) % 4] for w in range(n + 1)))
    for par in (0, 1):
        for sg in (0, 1):
            out.append(tuple(I4[(2 * sg * ((w - par) // 2)) % 4] if w % 2 == par else (0, 0)
                             for w in range(n + 1)))
    for lam in range(4):
        out.append(tuple((1, 0) if w == 0 else (I4[lam] if w == n else (0, 0))
                         for w in range(n + 1)))
    out.append(tuple((1, 0) if w == 0 else (0, 0) for w in range(n + 1)))
    out.append(tuple((1, 0) if w == n else (0, 0) for w in range(n + 1)))
    return out


def full_vector(n, F):
    """support list and Z4 phase dict of the symmetric function F on F_2^n (F values in mu_4)."""
    code = {(1, 0): 0, (0, 1): 1, (-1, 0): 2, (0, -1): 3}
    sup, z = [], {}
    for x in range(1 << n):
        v = F[bin(x).count("1")]
        if v != (0, 0):
            sup.append(x)
            z[x] = code[v]
    return sup, z


def is_stab_weightfn(n, F):
    sup, z = full_vector(n, F)
    return bool(sup) and is_stabilizer(sup, z)


def gq(v):
    return GQ(v[0], v[1])


class Echelon:
    """incremental row echelon basis over Q(i); vectors are lists of GQ."""

    def __init__(self):
        self.rows = []  # (pivot, row normalised to 1 at pivot)

    def reduce(self, v):
        v = list(v)
        for p, r in self.rows:
            if not v[p].iszero():
                f = v[p]
                v = [a - f * b for a, b in zip(v, r)]
        return v

    def add(self, v):
        v = self.reduce(v)
        p = next((j for j, e in enumerate(v) if not e.iszero()), None)
        if p is None:
            return False
        iv = v[p].inv()
        v = [e * iv for e in v]
        self.rows = [(q, [a - b[p] * c for a, c in zip(b, v)]) if not b[p].iszero() else (q, b)
                     for q, b in self.rows]
        self.rows.append((p, v))
        return True

    def contains(self, v):
        return all(e.iszero() for e in self.reduce(v))
