"""Independent calculation of the polynomials using the counts and trial
tilt from regular.py. Uses the mean value theorem and explicit
assignments instead of Taylor polynomials.
"""

from fractions import Fraction as Q
from itertools import product
from math import comb

from flint import arb as A
from flint import ctx
from regular import R, counts, rat, require, trial

ctx.prec = 137
M = 10**9
q = A(2) ** (-A(386727) / 10**6)
c = 1 - A(2) ** ((A(367504820) - 386727000) / M)
phi = A(6600) / M


def weights():
    # Enumerate all 64 assignments. Tally the number of ordinary marks
    # needed in each of the four rows directly from its multiplier.
    rows = [{}, {}]
    for t, *u in product((0, 1), repeat=6):
        pairs = sum(1 - t - z == 0 for z in u)
        extra = int(1 - sum(u) + 3 * t == 0)
        coeff = phi * q**pairs + (1 - phi) * q ** (pairs + extra)
        j = []
        for a, b in [(0, 1), (0, 2), (1, 2), (3, 4)]:
            (i,) = [i for i in range(16) if 1 - t - i + 7 * (u[a] + u[b]) == 0]
            j.append(i)
        key = (sum(u), tuple(sorted(j)))
        rows[t][key] = rows[t].get(key, 0) + coeff
    return rows


def box(x, B, w, der):
    V, T, *W = B
    r0 = 1 + (T - 1) * x
    u0 = (T - 1) / r0
    y = 1 - x
    if der:
        val = (y / x).log() - 5 * V.log()
    else:
        val = -x * x.log() - y * y.log() - 5 * x * V.log()
    if der:
        val += 60 * (u0 - T.log())
    else:
        val += 60 * (r0.log() - x * T.log())
    for t, a in [(0, y), (1, x)]:
        S = Sp = A(0)
        A0 = {}
        for (k, js), u in w[t].items():
            v = u * (x * V) ** k * y ** (5 - k)
            df = k / x - (5 - k) / y if der else A(0)
            for i in js:
                if i not in A0:
                    h = comb(15, i) * (T * x) ** i * y ** (15 - i) / (r0**15)
                    f = 1 - c * h
                    d = -c * h * (i / x - (15 - i) / y - 15 * u0) / f if der else A(0)
                    A0[i] = f, d
                f, d = A0[i]
                v *= f
                if der:
                    df += d
            S += v
            if der:
                Sp += v * df
        if der:
            val += (2 * t - 1) * S.log() + a * Sp / S
        else:
            val += a * S.log()
    for (k, left, r, n), t in zip(R, W):
        s = 1 + (t - 1) * x
        u = (t - 1) / s
        groups = 1 + (n * k - 1) // M
        if der:
            val += groups * (u - t.log())
        else:
            val += groups * (s.log() - x * t.log())
        H = Hp = A(0)
        for i, j in product((0, 1), repeat=2):
            m = 1 + left * i + r * j
            z = m + i + j
            v = comb(k, m) * t**m * x**z * y ** (k + 2 - z) * s ** (-k)
            H += v
            if der:
                Hp += v * (z / x - (k + 2 - z) / y - k * u)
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
        require(len(V) == len(R) + 2 and all(z > 0 for z in V), "tilts")
        z = box(x, V, w, False)
        grad = box(x + A(0, r.upper()), V, w, True)
        if z + r * abs(grad) < -rat(hi) / 10**9:
            return 1
    require(d < 47, "depth")
    return partition(lo, mid, w, d + 1) + partition(mid, hi, w, d + 1)


if __name__ == "__main__":
    counts()
    print(
        "64 assignments per star, four fixed leaf pairs and four free switch outcomes, depth at most 48"
    )
    W = weights()
    print("verified intervals", partition(Q(1, 10**6), Q(9999, 10000), W))
    # Check that the two formulations describe the same function.
    from regular import S, evaluate

    for i in [
        1,
        2,
        19,
        62,
        153,
        441,
        1515,
        91350,
        431326,
        500000,
        543210,
        887511,
        990000,
        993300,
        999900,
    ]:
        x = A(i) / 10**6
        V = trial(float(x))
        Taylor = evaluate(S([x, 1]), V)
        for j in range(2):
            require(
                abs(Taylor[j] - box(x, V, W, j)) < A(10) ** (-28), ("cross-check", i, j)
            )
    print(
        "Values and first derivatives agree to absolute error below 1e-28 at 15 points"
    )
