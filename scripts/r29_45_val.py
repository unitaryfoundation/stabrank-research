"""Route 45: checks of S1481 (deg_F2 f <= D + max codim) by exact Gaussian-integer Moebius.

Usage: uv run --with numpy python scripts/r29_45_val.py PART   (PART = A, B or C)
A: all 36720 four-qubit states s = 1_A tau: v_pi(coef of x^T) >= |T| - codim A (slack, tightness).
B: random Q(i)-combinations f = sum c_i s_i on n = 5, 6: v(a_T(f)) >= |T| - D - kappa.
C: sieve pairs and quadric products: exact F2 degree against D + kappa.
"""
import sys
import random
import numpy as np
from r29_45_lib import all_states, random_state

RE = np.array([1, 0, -1, 0], dtype=object)
IM = np.array([0, 1, 0, -1], dtype=object)
BIG = 10 ** 6


def to_gauss(e):
    re = np.array([RE[k] if k >= 0 else 0 for k in e], dtype=object)
    im = np.array([IM[k] if k >= 0 else 0 for k in e], dtype=object)
    return re, im


def moebius(a):
    a = a.copy()
    N = len(a)
    h = 1
    while h < N:
        for i in range(0, N, 2 * h):
            a[i + h:i + 2 * h] = a[i + h:i + 2 * h] - a[i:i + h]
        h *= 2
    return a


def v2(x):
    x = int(x)
    return BIG if x == 0 else (x & -x).bit_length() - 1


def gval(x, y):
    x, y = int(x), int(y)
    if x == 0 and y == 0:
        return BIG
    m = min(v2(x), v2(y))
    x >>= m
    y >>= m
    return 2 * m + (1 if (x & 1) and (y & 1) else 0)


def pc(T):
    return bin(T).count("1")


def slack(re, im, extra):
    """min over T with a_T != 0 of v(a_T) - |T| + extra, for Moebius coefficients."""
    A, B = moebius(re), moebius(im)
    best = BIG
    for T in range(len(A)):
        v = gval(A[T], B[T])
        if v < BIG:
            best = min(best, v - pc(T) + extra)
    return best


def part_a():
    S = all_states(4)
    print("four-qubit states:", len(S))
    worst, tight, hist = BIG, 0, {}
    for e in S:
        c = 4 - int(np.log2((e >= 0).sum()))
        sl = slack(*to_gauss(e), c)
        worst = min(worst, sl)
        tight += sl == 0
        hist[(c, sl)] = hist.get((c, sl), 0) + 1
    print("min slack", worst, "tight states", tight)
    print("(codim, slack) histogram", sorted(hist.items()))


def gpow_pi(k):
    x, y = 1, 0
    for _ in range(k):
        x, y = x - y, x + y
    return x, y


def gmul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def part_b(trials=400, seed=45):
    rng = random.Random(seed)
    for n in (5, 6):
        worst, tight = BIG, 0
        for _ in range(trials):
            r = rng.randrange(1, 7)
            terms = [random_state(n, rng) for _ in range(r)]
            ks = [rng.randrange(0, 5) for _ in range(r)]
            K = max(ks)
            D, kap = 0, max(c for _, c in terms)
            re = np.zeros(2 ** n, dtype=object)
            im = np.zeros(2 ** n, dtype=object)
            for (e, c), k in zip(terms, ks):
                g = (0, 0)
                while g == (0, 0):
                    g = (rng.randrange(-3, 4), rng.randrange(-3, 4))
                D = max(D, k - gval(*g))
                coef = gmul(g, gpow_pi(K - k))
                sr, si = to_gauss(e)
                re = re + coef[0] * sr - coef[1] * si
                im = im + coef[0] * si + coef[1] * sr
            sl = slack(re, im, D + kap - K)
            worst = min(worst, sl)
            tight += sl == 0
        print(f"n={n}: {trials} random combinations, min slack {worst}, tight {tight}")


def f2deg(v):
    a = np.array(v, dtype=np.int64) & 1
    h = 1
    while h < len(a):
        for i in range(0, len(a), 2 * h):
            a[i + h:i + 2 * h] ^= a[i:i + h]
        h *= 2
    return max([pc(T) for T in range(len(a)) if a[T]], default=-1)


def part_c():
    for n in (5, 6, 7, 8):
        w = np.array([pc(p) for p in range(2 ** n)])
        O = (w % 2 == 1)
        e2 = (w * (w - 1) // 2) % 2
        t41 = (w % 4 == 1).astype(int)
        pair = 0.5 * O * (1 + (-1.0) ** e2)
        ok = np.allclose(pair, t41)
        t40 = (w % 4 == 0).astype(int)
        four = sum((1j ** (j * w)) for j in range(4)) / 4
        print(f"n={n}: sieve pair identity {ok}, deg t41={f2deg(t41)} (D+kappa=3); "
              f"full-support 4-term identity {np.allclose(four, t40)}, deg t40={f2deg(t40)} (D=4)")
    for m in (1, 2, 3, 4):
        n = 2 * m
        z = [int(all(((p >> (2 * j)) & (p >> (2 * j + 1)) & 1) == 0 for j in range(m)))
             for p in range(2 ** n)]
        print(f"quadric product m={m}: deg={f2deg(z)} (D=2m={2 * m}, kappa=0)")


if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "A"
    {"A": part_a, "B": part_b, "C": part_c}[part]()
