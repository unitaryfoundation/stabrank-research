#!/usr/bin/env python3
"""Round 29 route 27: shared helpers (box-safe; imports only scripts/r26_04_amax.py).

Conventions of r26_04_amax (S0100): a state is an int array of length 2^n, -1 off the
support, k in {0,1,2,3} for the value i^k.  Point x = sum_j x_j 2^j.  Coefficients are
Gaussian rationals (re, im) of Fractions.  Everything here is exact.
"""
import os
import sys
from fractions import Fraction as Fr

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax, smith_exponents, gval  # noqa: E402

I4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def pc(x):
    return bin(x).count("1")


def flat_state(n, x0, rows, phase):
    """support {x0 + sum y_r rows[r]}; phase(y) -> Z4 exponent (y = int over len(rows) bits)."""
    s = np.full(1 << n, -1, dtype=np.int64)
    for y in range(1 << len(rows)):
        x = x0
        for r, w in enumerate(rows):
            if (y >> r) & 1:
                x ^= w
        assert s[x] == -1, "rows not independent"
        s[x] = phase(y) % 4
    return s


def point_state(n, pts_signs):
    """two-point (or one-point) state: list of (point, Z4 exponent); must be a flat."""
    s = np.full(1 << n, -1, dtype=np.int64)
    for x, e in pts_signs:
        s[x] = e % 4
    return s


def evaluate(states, coeffs):
    """exact sum_j c_j s_j as a list of (re, im) Fractions."""
    npts = len(states[0])
    out = [(Fr(0), Fr(0))] * npts
    for s, (a, b) in zip(states, coeffs):
        for x in np.nonzero(s >= 0)[0]:
            u, w = I4[int(s[x])]
            re_, im_ = out[x]
            out[x] = (re_ + a * u - b * w, im_ + a * w + b * u)
    return out


def check(states, coeffs, target):
    """target: function x -> integer value.  Returns number of mismatching points (0 = OK)."""
    val = evaluate(states, coeffs)
    bad = 0
    for x, (re_, im_) in enumerate(val):
        if re_ != target(x) or im_ != 0:
            bad += 1
    return bad


def v2(m):
    return (m & -m).bit_length() - 1


def qval(c):
    a, b = c
    import math
    d = a.denominator * b.denominator // math.gcd(a.denominator, b.denominator)
    return gval((int(a * d), int(b * d))) - 2 * v2(d)


def presented_depth(coeffs):
    return max(0, -min(qval(c) for c in coeffs if c != (0, 0)))


def varpi_pow(e):
    z = (1, 0)
    for _ in range(e):
        z = (z[0] - z[1], z[0] + z[1])
    return z


def emin_in_span(sigma, tvec, emax=16):
    base = sum(smith_exponents(sigma))
    for e in range(emax + 1):
        z = varpi_pow(e)
        col = [(z[0] * t0 - z[1] * t1, z[0] * t1 + z[1] * t0) for (t0, t1) in tvec]
        if sum(smith_exponents(sigma + [col])) == base:
            return e
    return None


def lattice_report(states, target):
    """Sigma(V), exponents, a_max and e_min(V, t) for t = target (integer-valued)."""
    res = sigma_and_amax(states, return_sigma=True)
    atom, sigma, K = res["atom"], res["sigma"], res["K"]
    tvec = [None] * K
    for x in range(len(atom)):
        val = (target(x), 0)
        assert tvec[atom[x]] in (None, val), "target not atom-constant"
        tvec[atom[x]] = val
    res["emin"] = emin_in_span(sigma, tvec)
    del res["sigma"], res["atom"]
    return res
