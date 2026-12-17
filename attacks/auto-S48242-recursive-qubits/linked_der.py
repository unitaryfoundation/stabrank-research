"""Independent calculation of the polynomials using the counts and trial
tilt from linked.py. Uses the mean value theorem and explicit
assignments instead of Taylor polynomials.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

from flint import arb as A
from flint import ctx

from linked import R, counts, rat, require, trial

ctx.prec = 137
M = 10**9
q = A(2) ** (-A(386745) / 10**6)
c = 1 - A(2) ** ((A(367504820) - 386745000) / M)
phi = A(6600) / M


def weights():
    # Tabulate the 64 masks and 10 unordered choices of two leaf positions.
    # Count admissible patterns on the other 15 bits of one attached row.
    W = [[A(0) for _ in range(6)] for _ in range(2)]
    nums = [[None for _ in range(6)] for _ in range(2)]
    for t, *u in product(range(2), repeat=6):
        k = sum(u)
        pairs = sum(1 - t - z == 0 for z in u)
        extra = int(1 - sum(u) + 3 * t == 0)
        W[t][k] += phi * q**pairs + (1 - phi) * q ** (pairs + extra)
        hit = [0] * 16
        for a, b in combinations(range(5), 2):
            for i in range(16):
                if 1 - t - i + 7 * (u[a] + u[b]) == 0:
                    hit[i] += comb(15, i)
        require(nums[t][k] is None or hit == nums[t][k], "exchangeability")
        nums[t][k] = hit
    return W, nums


def box(x, V, w, der):
    w, nums = w
    y = 1 - x
    if der:
        val = (y / x).log() - 5 * V.log()
    else:
        val = -x * x.log() - y * y.log() - 5 * x * V.log()
    for t, a in [(0, y), (1, x)]:
        S = Sp = A(0)
        for k, u in enumerate(w[t]):
            v = u * (x * V) ** k * y ** (5 - k)
            H = Hp = A(0)
            for i, n in enumerate(nums[t][k]):
                if n:
                    h = n * x**i * y ** (15 - i) / 10
                    H += h
                    if der:
                        Hp += h * (i / x - (15 - i) / y)
            v *= (1 - c * H) ** 4
            S += v
            if der:
                Sp += v * (k / x - (5 - k) / y - 4 * c * Hp / (1 - c * H))
        if der:
            val += (2 * t - 1) * S.log() + a * Sp / S
        else:
            val += a * S.log()
    for k, left, r, n in R:
        H = Hp = A(0)
        for i, j in product((0, 1), repeat=2):
            m = 1 + left * i + r * j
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
        if z + r * abs(grad) < -rat(hi) / 10**9:
            return 1
    require(d < 47, "depth")
    return partition(lo, mid, w, d + 1) + partition(mid, hi, w, d + 1)


if __name__ == "__main__":
    counts()
    print(
        "64 assignments per star, ten leaf pairs and four free switch outcomes, depth at most 48"
    )
    W = weights()
    print("verified intervals", partition(Q(1, 10**6), Q(9999, 10000), W))
    # Check that the two formulations describe the same function.
    from linked import S, evaluate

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
