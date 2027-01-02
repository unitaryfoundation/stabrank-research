"""Bernstein certificate for the restricted face rows in FORTY.md.
Input rows (k,j,h,n) use h=-1,0,1 for the A, full and B populations.
The largest coefficient list has length 201.
"""

from fractions import Fraction as F
from itertools import pairwise
from math import comb


def derivative(f):
    k = len(f) - 1
    return [k * (v - u) for u, v in pairwise(f)]


def elevate(f, n):
    """Coefficients of the same polynomial in the degree n basis."""
    k = len(f) - 1
    if n < k:
        raise ArithmeticError("degree")
    return [
        sum(
            f[j] * comb(k, j) * comb(n - k, i - j)
            for j in range(max(0, i - n + k), min(i, k) + 1)
        )
        / comb(n, i)
        for i in range(n + 1)
    ]


def single(k, j):
    return [F(i == j) for i in range(k + 1)]


def weighted(f):
    """Multiply by the variance z*(1-z)."""
    n = len(f) + 1
    return (
        [F(0)]
        + [x * (i + 1) * (n - i - 1) / (n * (n - 1)) for i, x in enumerate(f)]
        + [F(0)]
    )


def losses(rows, a, M, degree=200):
    """Fractions spent from each of the two negative entropy terms.
    For B rows the input to the bound is affine in u. Test both endpoints.
    """
    d = 1 - a
    totals = [[F(0)] * (degree + 1) for _ in range(3)]

    def charge(index, p, mass):
        q = elevate(weighted(p), degree)
        for i, v in enumerate(q):
            # The factor c/(1-c*hit) lies between 0 and 1/70.
            totals[index][i] += max(F(0), v) * F(mass, 70 * M)

    for k, j, h, n in rows:
        if not h:
            continue
        o = single(k, 1)
        hit = single(k, j if j else 1)
        if h == -1:
            # Hit probability (1-u)B_1(u)+uB_j(u), also valid for j=0
            # with B_j replaced by B_1.
            g = [
                ((k + 1 - i) * x + i * y) / (k + 1)
                for i, (x, y) in enumerate(zip(o + [0], [0] + hit))
            ]
            charge(0, [-d * d * s for s in derivative(derivative(g))], n)
        elif h == 1:
            # For u=0 and u=1, evaluate -A_tt = 2ad*A_uv - a^2*A_vv.
            mixed = derivative([v - u for u, v in zip(o, hit)])
            for l, r in enumerate([o, hit]):
                w = elevate(derivative(derivative(r)), k - 1)
                charge(l + 1, [2 * d * a * s - a * a * t for s, t in zip(mixed, w)], n)
        else:
            raise ArithmeticError("unknown population")
    return [
        max(x) / scale for x, scale in zip(totals, [a * d * d, d * a * a, d * a * a])
    ]
