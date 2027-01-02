"""Integer checks for the bounds in TWO_LISTS.md. Standard Python 3."""

from collections import Counter
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import combinations

A = Fr(71, 40)
B = Fr(121, 50)
C = Fr(57, 20)
GAMMA = Fr(117, 200)
M = 5 * 2**17
U = 10**7


def check(ok):
    if not ok:
        raise ValueError("certificate failed")


def power_lt(x, a, y):
    return x**a.numerator < y**a.denominator


def alpha_check():
    c = Fr(70711, 100000)
    check(2 * c * c > 1)
    check(2**A.numerator > (1 / (1 - c)) ** A.denominator)
    check(2 * (1 - c) > GAMMA)
    check(Fr(31, 100) + Fr(47, 100) + c * Fr(31, 100) < 1)
    check((2 / Fr(4226, 10000) - 3) ** 2 > 3)
    check(power_lt(Fr(1, 5), B, 1 / (1 + Fr(10, 1) / (B * Fr(31, 100) ** 2))))


@lru_cache(None)
def scaled(p, s):
    """Lower approximation to U times ((1-p/M)**(-s)-1)."""
    num, den = s.numerator, s.denominator

    def fits(v):
        return (v + U) ** den * (M - p) ** num <= U**den * M**num

    a = round(U * ((M / (M - p)) ** float(s) - 1))
    while not fits(a):
        a -= 1
    check(a >= 0 and fits(a))
    return a


def splits(s, w, axis, bonus, fac):
    """Weights are in units of 1/30000. The determinant is quadratic."""
    D = 30000 * U
    n = len(w)
    pairs = [
        (i, j, 2 if axis[i] == axis[j] else 1) for i, j in combinations(range(n), 2)
    ]

    def enough(t):
        v = [wi * scaled(pi, s) for wi, pi in zip(w, t)]
        S = sum(v)
        L = sum(u * v[i] * v[j] for i, j, u in pairs)
        R = min(v[0], v[1]) if bonus else 0
        a, b = fac.numerator, fac.denominator
        return 100 * a * (2 * D * (D + S) + L) >= b * D * (200 * (2 * D + S) - 117 * R)

    todo = [([0] * n, [4 * M // 5] * n, 0)]
    hist = Counter()
    while todo:
        lo, hi, k = todo.pop()
        sl, sh = sum(lo), sum(hi)
        if sl > M or sh < M:
            continue
        lo = [max(x, M - sh + y) for x, y in zip(lo, hi)]
        hi = [min(y, M - sum(lo) + x) for x, y in zip(lo, hi)]
        if enough(lo):
            hist[k] += 1
            continue
        d, i = max((y - x, i) for i, (x, y) in enumerate(zip(lo, hi)))
        if d == 0:
            raise ValueError((s, w, lo, hi))
        mid = (lo[i] + hi[i]) // 2
        u, v = lo[:], hi[:]
        v[i] = mid
        u[i] = mid + 1
        todo.extend(((lo, v, k + 1), (u, hi, k + 1)))
    print(
        "s",
        s,
        "factor",
        fac,
        "weights",
        w,
        "boxes",
        sum(hist.values()),
        "depth",
        max(hist),
        flush=True,
    )
    check(sum(hist.values()) > 0)


def rate_checks():
    xi = Fr(1171573, 1000000)
    check((4 - xi) ** 2 < 8 and xi**4 < 2)
    for s, d, x, y, z in (
        (B, Fr(28, 25), Fr(869, 1000), Fr(1), Fr(334, 1000)),
        (C, Fr(1), Fr(88610, 100000), Fr(1019798, 1000000), Fr(28481, 100000)),
    ):
        # Constant upper bounds, using xi as a rational upper estimate.
        h = A / (A + s - 1)
        check(power_lt(xi, 4 * s, (2 * x * x) ** 4 / d))
        check(power_lt(xi, 4 * (A + s), (2 * y * y) ** 4 / d))
        check(h ** int(A * 200) * (1 - h) ** int((s - 1) * 200) < z**400)
        if s == C:
            for k in (5, 64):
                check(x**k + z * y**k < 1)
        else:
            check(d**19 * (x**65 + z) ** 2 < 1)
    # For the separated case. Here a=(xi^((2+A)/2))*2^(-.435) and
    # b=xi*2^(-.435), with xi in the text equal to 4-2*sqrt(2).
    a, b = Fr(9974, 10000), Fr(867, 1000)
    check(xi ** int((2 + A) * 200) < a**400 * 2**174)
    check(xi**200 < b**200 * 2**87)
    check(a**40 + b**40 < Fr(24, 25))
    for k in range(5, 40):
        h = 1 - xi ** (-k)
        check(power_lt(h, (1 + A) / 2, (Fr(24, 25) - b**k) / a**k))
    print("Rates and both endpoint tests passed.")


def verify():
    rate_checks()
    alpha_check()
    # Pad a set of at most three letters to a triple.
    splits(B, (12678, 12678, 12678), "zxy", True, Fr(1))
    splits(B, (10000, 20000, 20000), "zyy", False, Fr(1))
    for s, r in [(B, Fr(28, 25)), (C, Fr(1))]:
        splits(s, (9300, 9300, 14100, 14100), "zxyy", True, r)


if __name__ == "__main__":
    verify()
