"""Exact certificate that min_z G_d(z) >= 3/8 for d = 1, 2, 3 (rank-2 normal form).

For g = c0|0^d> + c1|+^d>, <phi|g> = (A, B).(c0, c1) and ||g||^2 = c^* G c with
G = [[1, t], [t, 1]], t = 2^{-d/2}.  If weights w_phi >= 0 with sum 1 satisfy
    sum_phi w_phi M_phi - mu G  >= 0  (PSD),   M_phi = (A,B)^* (A,B),
then max_phi |<phi|g>|^2 >= mu ||g||^2 for every c.  The weights come from an SDP;
they are then rounded to rationals and the 2x2 matrix is checked exactly in sympy
(trace >= 0 and determinant >= 0).

Exact pairs: A = 2^{-k/2} (or 0), B = 2^{-(d+k)/2} conj(s), s a Gaussian integer
(a sum of 2^k values in {+-1, +-i}).

usage: script.py
"""
import itertools
from fractions import Fraction

import cvxpy as cp
import numpy as np
import sympy as sp


def phase_sums(k):
    if k == 0:
        return {(1, 0)}
    Y = list(itertools.product((0, 1), repeat=k))
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    out = set()
    for l in itertools.product((0, 1), repeat=k):
        for c in itertools.product((0, 1), repeat=k):
            for Q in itertools.product((0, 1), repeat=len(pairs)):
                re = im = 0
                for y in Y:
                    e4 = sum(a * b for a, b in zip(l, y)) % 4
                    e2 = (sum(a * b for a, b in zip(c, y))
                          + sum(v * y[i] * y[j] for (i, j), v in zip(pairs, Q))) % 2
                    e = (e4 + 2 * e2) % 4          # value i^e
                    re += (1, 0, -1, 0)[e]
                    im += (0, 1, 0, -1)[e]
                out.add((re, im))
    return out


def exact_pairs(d):
    """List of (k, has0, s) describing A = has0 * 2^{-k/2}, B = 2^{-(d+k)/2} conj(s)."""
    P = []
    for k in range(d + 1):
        for s in phase_sums(k):
            P.append((k, 1, s))
            if k < d:
                P.append((k, 0, s))
    return P


def numeric(p, d):
    k, h, (re, im) = p
    return np.array([h * 2.0 ** (-k / 2), 2.0 ** (-(d + k) / 2) * complex(re, -im)])


def exact(p, d):
    k, h, (re, im) = p
    return sp.Matrix([[h * sp.sqrt(2) ** (-k), sp.sqrt(2) ** (-(d + k)) * (re - sp.I * im)]])


def sign_q2(e):
    """Exact sign of a real element a + b*sqrt(2) of Q(sqrt 2) (a, b rational)."""
    e = sp.expand(e)
    assert sp.im(e) == 0, e
    e = sp.expand(sp.re(e))
    b = e.coeff(sp.sqrt(2))
    a = sp.expand(e - b * sp.sqrt(2))
    assert a.is_Rational and b.is_Rational, (a, b)
    if a >= 0 and b >= 0:
        return 0 if a == 0 and b == 0 else 1
    if a <= 0 and b <= 0:
        return -1
    # opposite signs: compare a^2 with 2 b^2
    return 1 if (a > 0) == (a * a > 2 * b * b) else -1


def main():
    mu = Fraction(3, 8)
    for d in (1, 2, 3):
        P = exact_pairs(d)
        V = [numeric(p, d) for p in P]
        t = 2.0 ** (-d / 2)
        G = np.array([[1, t], [t, 1]])
        w = cp.Variable(len(P), nonneg=True)
        lam = cp.Variable()
        M = sum(w[i] * np.outer(V[i].conj(), V[i]) for i in range(len(P)))
        prob = cp.Problem(cp.Maximize(lam), [cp.sum(w) == 1, M - lam * G >> 0])
        prob.solve()
        # round: keep weights above 1e-6, rationalise, renormalise
        ws = np.array(w.value)
        idx = [i for i in range(len(P)) if ws[i] > 1e-6]
        q = [Fraction(float(ws[i])).limit_denominator(10 ** 6) for i in idx]
        tot = sum(q)
        q = [x / tot for x in q]
        Ms = sp.zeros(2, 2)
        for x, i in zip(q, idx):
            a = exact(P[i], d)
            Ms += sp.Rational(x.numerator, x.denominator) * (a.H * a)
        te = sp.sqrt(2) ** (-d)
        Ge = sp.Matrix([[1, te], [te, 1]])
        R = (Ms - sp.Rational(mu.numerator, mu.denominator) * Ge).applyfunc(sp.expand)
        tr = sp.expand(R.trace())
        det = sp.expand(R[0, 0] * R[1, 1] - R[0, 1] * R[1, 0])
        # positive definite (strict) iff trace > 0 and det > 0, decided exactly in Q(sqrt 2)
        ok = sign_q2(tr) == 1 and sign_q2(det) == 1
        print(f"d={d} sdp_value={prob.value:.10f} support={len(idx)} "
              f"trace={sp.N(tr, 20)} det={sp.N(det, 20)} certified_strict_3/8={ok}", flush=True)


def exact_w4():
    """F(|0^4> - |+^4>) = 3/8 exactly: ||g||^2 = 3/2 and max |<phi|g>|^2 = 9/16.

    <phi|g> = A - B = 2^{-k/2} (h - conj(s)/4), so 16 * 2^k |<phi|g>|^2 = |4h - conj(s)|^2,
    an integer; the claim is max over (k, h, s) of |4h - s|^2 / 2^k = 9 (attained at k = 0).
    """
    best = Fraction(0)
    arg = None
    for (k, h, (re, im)) in exact_pairs(4):
        val = Fraction((4 * h - re) ** 2 + im ** 2, 2 ** k)
        if val > best:
            best, arg = val, (k, h, (re, im))
    print(f"w4: max |4h - s|^2 / 2^k = {best} at {arg}; "
          f"max |<phi|g>|^2 = {best / 16}; F = {best / 16 / Fraction(3, 2)}", flush=True)


if __name__ == "__main__":
    main()
    exact_w4()
