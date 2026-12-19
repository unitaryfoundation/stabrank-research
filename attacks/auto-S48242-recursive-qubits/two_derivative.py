"""Independent calculation of the polynomials using the counts and trial
tilt from two_switches.py. Uses the mean value theorem and explicit
assignments instead of Taylor polynomials.
"""

from fractions import Fraction as Q
from itertools import product
from math import comb

from flint import arb as A
from flint import ctx
from two_switches import R, counts, rat, require, trial

ctx.prec = 137
M = 10**9
q = A(2) ** (-A(38678) / 10**5)
c = 1 - A(2) ** ((A(367514723) - 386780000) / M)
phi = A(6600) / M


def weights():
    polys = [[A(0) for _ in range(6)] for _ in range(2)]
    for t, *u in product(range(2), repeat=6):
        pairs = sum(1 - t - z == 0 for z in u)
        extra = int(1 - sum(u) + 3 * t == 0)
        polys[t][sum(u)] += phi * q**pairs + (1 - phi) * q ** (pairs + extra)
    return polys


def box(x, V, w, der):
    y = 1 - x
    if der:
        val = (y / x).log() - 5 * V.log()
    else:
        val = -x * x.log() - y * y.log() - 5 * x * V.log()
    for t, a in [(0, y), (1, x)]:
        S = Sp = A(0)
        for k, u in enumerate(w[t]):
            v = u * (x * V) ** k * y ** (5 - k)
            S += v
            if der:
                Sp += v * (k / x - (5 - k) / y)
        if der:
            val += (2 * t - 1) * S.log() + a * Sp / S
        else:
            val += a * S.log()
    for k, l, r, n in R:
        H = Hp = A(0)
        for i, j in product((0, 1), repeat=2):
            m = 1 + l * i + r * j
            z = m + i + j
            v = comb(k, m) * x**z * y ** (k + 2 - z)
            H += v
            if der:
                Hp += v * (z / x - (k + 2 - z) / y)
        if der:
            val -= n * c * Hp / (M * (1 - c * H))
        else:
            val += n * (1 - c * H).log() / M
    return val


def partition(lo, hi, w, d=0):
    mid = (lo + hi) / 2
    r = rat((hi - lo) / 2)
    x = rat(mid)
    if 8 * r < x * (1 - x):
        V = trial(float(mid))
        require(V > 0, "tilt")
        z = box(x, V, w, False)
        grad = box(x + A(0, r.upper()), V, w, True)
        if z + r * abs(grad) < -rat(hi) / 10**8:
            return 1
    require(d < 47, "depth")
    return partition(lo, mid, w, d + 1) + partition(mid, hi, w, d + 1)


if __name__ == "__main__":
    counts()
    print("64 assignments per star, four switch outcomes, depth at most 48")
    print("verified intervals", partition(Q(1, 10**6), Q(9999, 10000), weights()))
