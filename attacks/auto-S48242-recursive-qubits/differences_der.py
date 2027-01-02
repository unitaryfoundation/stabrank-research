"""Independent calculation of the polynomials using the counts and trial
tilts from differences.py. Uses the mean value theorem and explicit
assignments instead of Taylor polynomials.
"""

from fractions import Fraction as Q
from itertools import product
from math import comb
from functools import lru_cache
from flint import arb as A, ctx
from differences import counts, WALKS, R, trial, require, rat

ctx.prec = 137
M = 10**9
q = A(2) ** (-A(386723) / 10**6)
c = 1 - A(2) ** ((A(36750482) - 38672300) / 10**8)
phi = A(66) / 10**7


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


@lru_cache(None)
def grid(k):
    return [(A(2 * j) / (k + 2)).cos_pi() for j in range(k + 2)]


def walk_probs(k, d):
    """Recover masses 0 and 1 by a finite Fourier sum.
    A walk of k steps cannot reach any other label congruent to
    0 or 1 modulo k+2.
    """
    p = r = s = t = A(0)
    for z in grid(k):
        h = 1 + (z - 1) * d
        g = h ** (k - 1) / (k + 2)
        v = k * (z - 1) * g
        p += g * h
        r += z * g * h
        s += v
        t += z * v
    return p, r, s, t


def box(x, B, w, der, pr=None):
    V, T, D, *W = B
    if pr is None:
        pr = [walk_probs(k, D) for k, j, n in WALKS]
    m0 = m1 = r0 = r1 = A(0)
    for (k, j, n), (p0, p1, t0, t1) in zip(WALKS, pr):
        a = 2 * x * (1 - x)
        da = 2 - 4 * x
        h = 1 - c * (p1 + (p0 - p1) * a)
        e = -c * (t1 + (t0 - t1) * a) / h
        r0 += n * e / M
        if der:
            u = -c * (p0 - p1) * da / h
            r1 += n * (-c * (t0 - t1) * da / h - e * u) / M
            m1 += n * u / M
        else:
            m0 += n * h.log() / M
    K = (r0 / 5).exp()
    mean = meanp = A(0)

    denT = 1 + (T - 1) * x
    u0 = (T - 1) / denT
    y = 1 - x
    if der:
        val = (y / x).log() - 5 * V.log()
    else:
        val = -x * x.log() - y * y.log() - 5 * x * V.log()
    if der:
        val += 60 * (u0 - T.log())
    else:
        val += 60 * (denT.log() - x * T.log())
    for t, a in [(0, y), (1, x)]:
        S = Sp = B0 = B1 = A(0)
        A0 = {}
        for (k, js), u in w[t].items():
            v = u * (x * V) ** k * y ** (5 - k)
            df = k / x - (5 - k) / y if der else A(0)
            for i in js:
                if i not in A0:
                    h = comb(15, i) * (T * x) ** i * y ** (15 - i) / (denT**15)
                    f = 1 - c * h
                    d = -c * h * (i / x - (15 - i) / y - 15 * u0) / f if der else A(0)
                    A0[i] = f, d
                f, d = A0[i]
                v *= f
                if der:
                    df += d
            mismatch = 5 - k if t else k
            v *= K**mismatch
            S += v
            B0 += mismatch * v
            if der:
                df += mismatch * r1 / 5
                Sp += v * df
                B1 += mismatch * v * df
        mean += a * B0 / (5 * S)
        if der:
            meanp += ((2 * t - 1) * B0 + a * (B1 - B0 * (Sp / S))) / (5 * S)
        if der:
            val += (2 * t - 1) * S.log() + a * Sp / S
        else:
            val += a * S.log()
    if der:
        val += m1 - r1 * D + (mean - D) * meanp / (D * (1 - D) + (mean - D) ** 2)
    else:
        val += m0 - r0 * D + ((1 - mean) ** 2 / (1 - D) + mean**2 / D).log() / 2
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
        require(len(V) == len(R) + 3 and V[2] < 1 and all(z > 0 for z in V), "tilts")
        pr = [walk_probs(k, V[2]) for k, j, n in WALKS]
        z = box(x, V, w, False, pr)
        grad = box(x + A(0, r.upper()), V, w, True, pr)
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
    # Check that the two formulations describe the same function.
    from differences import evaluate, S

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
    print("verified intervals", partition(Q(1, 10**6), Q(9999, 10000), W))
