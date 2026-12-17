"""First-derivative check of the five-leaf mask.
Uses the same layout and trial tilt function as stars.py. The row
polynomials are reconstructed from their individual outcomes.
"""

from fractions import Fraction as Q
from itertools import product
from math import comb

from flint import arb as A
from flint import ctx
from stars import G, R, counts, rat, require, trial

ctx.prec = 144
q = A(2) ** (-A(38685) / 100000)
c = 1 - q * A(2) ** (A(367514723) / 10**9)
M = 10**9


def weights(V, U):
    blocks = []
    for j, n in G:
        z = [A(0) for _ in range(7)]
        for t, *u in product(range(2), repeat=6):
            hits = sum(h != t for h in u)
            if j and 1 - sum(u) + (j - 1) * t == 0:
                hits += 1
            z[t + sum(u)] += V**t * U ** sum(u) * q**hits
        blocks.append((n, z))
    return blocks


def box(x, pars, B, der):
    V, U = pars
    y = 1 - x
    if der:
        val = (y / x).log() - V.log() - 5 * U.log()
    else:
        val = -x * (x.log() + V.log() + 5 * U.log()) - y * y.log()
    f = [x**j * y ** (6 - j) for j in range(7)]
    D = [f[j] * (j / x - (6 - j) / y) for j in range(7)] if der else []
    for n, z in B:
        a = sum(r * s for r, s in zip(f, z))
        if der:
            val += n * sum(r * s for r, s in zip(D, z)) / (M * a)
        else:
            val += n * a.log() / M
    for k, j, n in R:
        terms = ((1, k),) if j == 0 else ((1, k + 1), (j + 1, k + 1))
        den = A(1)
        grad = A(0)
        for i, d in terms:
            coeff = k if i == 1 else comb(k, j)
            t = coeff * x**i * y ** (d - i)
            den -= c * t
            if der:
                grad += c * t * ((d - i) / y - i / x)
        if der:
            val += n * grad / (M * den)
        else:
            val += n * den.log() / M
    return val


def split(lo, hi, d=0):
    mid = (lo + hi) / 2
    r = rat((hi - lo) / 2)
    x = rat(mid)
    if r * 7 < x * (1 - x):
        pars = trial(float(mid))
        require(min(pars) > 0, "tilt")
        B = weights(*pars)
        g = box(x, pars, B, False)
        grad = box(x + A(0, r.upper()), pars, B, True)
        if g + r * abs(grad) < -rat(hi) / 10**7:
            return 1
    require(d < 47, "depth")
    return split(lo, mid, d + 1) + split(mid, hi, d + 1)


if __name__ == "__main__":
    counts()
    print("64 assignments per type, depth at most 48")
    print("verified intervals", split(Q(1, 10**6), Q(999, 1000)))
