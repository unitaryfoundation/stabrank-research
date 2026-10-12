#!/usr/bin/env python3
"""Round 29 route 30: exact 0/1 enumeration and e^min(V,t) (lattice form, S0101).
zero_one(states): every atom-constant 0/1 pattern (2^K' of them) tested for membership in V
exactly over Q(i); returns piece coordinates.  dvr_basis(gens): R-basis of the R-module generated
by gens (atom coordinates), R = Z[i]_(varpi), by elimination with minimal-valuation pivots (all
row operations invertible over R).  emin(basis, t) = max(0, -min_r v(c_r)), t = sum c_r p_r."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import GQ, atoms_of, I4, pick_pivot_rows, gq_inverse
from r29_30_lib import gv


def zero_one(states):
    atom, sig = atoms_of(states)
    K, M = len(sig), len(states)
    NZ = [[GQ(*I4[s[l]]) if s[l] >= 0 else GQ(0) for l in range(M)] for s in sig]
    ua = [a for a in range(K) if any(e >= 0 for e in sig[a])]
    piv = pick_pivot_rows(NZ)
    assert len(piv) == M, "pieces dependent"
    Pinv = gq_inverse([NZ[i] for i in piv])
    sols = []
    for bits in range(1, 1 << len(ua)):
        tv = [GQ(0)] * K
        for j, a in enumerate(ua):
            if bits >> j & 1:
                tv[a] = GQ(1)
        c = [sum((Pinv[l][j] * tv[piv[j]] for j in range(M)), GQ(0)) for l in range(M)]
        if all((sum((NZ[a][l] * c[l] for l in range(M)), GQ(0)) - tv[a]).iszero() for a in range(K)):
            sols.append((tv, c))
    return atom, sig, sols


def dvr_basis(gens):
    rows = [list(g) for g in gens]
    K = len(rows[0])
    basis = []
    for j in range(K):
        cand = [r for r in rows if not r[j].iszero()]
        if not cand:
            continue
        p = min(cand, key=lambda r: gv(r[j]))
        ip = p[j].inv()
        new = []
        for r in rows:
            if r is p:
                continue
            if not r[j].iszero():
                f = r[j] * ip
                assert gv(f) >= 0
                r = [a - f * b for a, b in zip(r, p)]
            if any(not e.iszero() for e in r):
                new.append(r)
        rows = new
        basis.append((j, p))
    return basis


def coords(basis, t):
    t = list(t)
    cs = []
    for j, p in basis:
        c = t[j] * p[j].inv()
        cs.append(c)
        t = [a - c * b for a, b in zip(t, p)]
    assert all(e.iszero() for e in t), "t not in the span of the generators"
    return cs


def emin(basis, t):
    return max(0, -min(gv(c) for c in coords(basis, t)))


def sigma_gq(sigma):
    return [[GQ(*e) for e in col] for col in sigma]
