#!/usr/bin/env python3
"""Round 29 route 33 (referee of route 27): own exact helpers.

State convention of r26_04_amax: int array of length 2^n, -1 off the support, k = exponent of i.
Sigma(V) by the atom-flat enumerator r29_02_rays.sigma_amax_rays (NOT the 5^M routine route 27
used), exponents by r26_04_amax.smith_exponents, and e_min(V,t) by brute force over ALL stabilizer
bases B inside Sigma(V) (definition S0100: e_min = min_B max(0, -min v(c_s))), no Nakayama test.
"""
import itertools
import os
import sys
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import GQ, gval, pick_pivot_rows, gq_inverse, smith_exponents  # noqa: E402
from r29_02_rays import sigma_amax_rays  # noqa: E402

UNIT = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def exact_sum(states, coeffs):
    """sum_j c_j s_j at every point, c_j = (re, im) Fractions; returns list of (re, im)."""
    out = [(Fr(0), Fr(0))] * len(states[0])
    for s, (a, b) in zip(states, coeffs):
        for x, k in enumerate(s):
            if k >= 0:
                u, w = UNIT[int(k)]
                re_, im_ = out[x]
                out[x] = (re_ + a * u - b * w, im_ + a * w + b * u)
    return out


def mismatches(states, coeffs, target):
    return sum(1 for x, (re_, im_) in enumerate(exact_sum(states, coeffs))
               if re_ != target(x) or im_ != 0)


def val_q(c):
    """varpi-adic valuation of a Gaussian rational (re, im) of Fractions (v(2) = 2)."""
    a, b = Fr(c[0]), Fr(c[1])
    if a == 0 and b == 0:
        return 10 ** 9
    d = a.denominator * b.denominator
    v2d = (d & -d).bit_length() - 1
    return gval((int(a * d), int(b * d))) - 2 * v2d


def emin_bruteforce(sigma, tvec, M):
    """min over M-subsets B of Sigma that are bases of e(B, t); sigma, tvec in atom coordinates."""
    best, nbases = None, 0
    for B in itertools.combinations(range(len(sigma)), M):
        rows = [[GQ(*sigma[j][a]) for j in B] for a in range(len(tvec))]
        piv = pick_pivot_rows(rows)
        if len(piv) < M:
            continue
        nbases += 1
        inv = gq_inverse([rows[a] for a in piv])
        c = [sum((inv[i][l] * GQ(*tvec[piv[l]]) for l in range(M)), GQ(0)) for i in range(M)]
        for a in range(len(tvec)):     # t must equal sum_j c_j sigma_j on every atom
            r = sum((rows[a][i] * c[i] for i in range(M)), GQ(0))
            assert r.re == tvec[a][0] and r.im == tvec[a][1], "t not in span of B"
        e = max(0, -min(val_q((ci.re, ci.im)) for ci in c))
        best = e if best is None else min(best, e)
    return best, nbases


def report(states, target, brute=True):
    res = sigma_amax_rays(states, return_sigma=True)
    sigma, atom, K, M = res["sigma"], res["atom"], res["K"], res["M"]
    tvec = [None] * K
    for x in range(len(atom)):
        v = (target(x), 0)
        assert tvec[atom[x]] in (None, v), "target not atom-constant"
        tvec[atom[x]] = v
    tvec = [(0, 0) if v is None else v for v in tvec]
    out = dict(M=M, K=K, nsigma=res["nsigma"], exps=res["exps"], exps_B=res["exps_B"])
    if brute:
        out["emin"], out["nbases"] = emin_bruteforce(sigma, tvec, M)
    return out
