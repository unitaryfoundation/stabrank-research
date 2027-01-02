"""Check the finite Hadamard-orbit argument in ORBITS.md, using integers only."""
from functools import cache
from itertools import combinations, product
from math import isqrt

# Scaled integers. Signed label j denotes sign(j) * 2^(-abs(j)/2), 0 denotes zero.
M = 1 << 80
EPS = 8  # any sum of eight rounded correlations has error < EPS
R = [isqrt((M * M) >> i) for i in range(49)]
K = {j: R[abs(j)] * ((j > 0) - (j < 0)) for j in range(-48, 49)}
X = [M]  # upper bounds on (4 - 2 sqrt(2))^i
for i in range(48):
    X.append((X[-1] * (4 * M - 2 * isqrt(2 * M * M)) + M - 1) // M)

# Every nonzero Walsh sum is > 2^-51 in absolute value by the norm
# in Z[sqrt(2)] after clearing denominator 2^24. See ORBITS.md.
assert M >> 51 > 2 * EPS
assert X[8] < 4 * M and X[13] < 8 * M
assert 4 * (R[17] + 1) * 50 < M
PLANES = [(i, j, i ^ j) for i, j in combinations(range(1, 8), 2) if j < (i ^ j)]
assert len(PLANES) == 7 and PLANES[0] == (1, 2, 3)


@cache
def options(lo, hi, parity):
    return (0,) + tuple(s * j for j in range(lo, hi + 1)
                       if (j - parity) % 2 == 0 for s in (-1, 1))


def walsh(v):
    a = [M] + [K[x] for x in v[1:]]
    step = 1
    while step < len(a):
        for j in range(len(a)):
            if not j & step:
                a[j], a[j + step] = a[j] + a[j + step], a[j] - a[j + step]
        step *= 2
    return a


@cache
def plane(i, j, k):
    # -1 means impossible, None means no bound needed
    w = [abs(x) for x in (i, j, k) if x]
    if len(w) < 2:
        return None
    if len(w) == 2:
        return sum(w) - 1
    d = sum(w) // 2 - (i * j * k < 0)
    return d if d >= max(w) and sum(w) % 2 == 0 else -1


def price(d, total, size):
    return (X[d] * (total + EPS) + M * size - 1) // (M * size)


def check(v, D, p, S, r):
    bound = D + abs(v[4])
    seen = []
    for L in PLANES:
        d = plane(*(v[i] for i in L))
        if d is None:
            continue
        if d < 0:
            return
        A = M + sum(K[v[i]] for i in L)
        if r * (S - EPS) > 8 * price(d, A, 4):
            return
        for i in range(1, 8):
            if i not in L and v[i]:
                bound = min(bound, d + abs(v[i]))
        for J, e in seen:
            z, = set(L).intersection(J)
            bound = min(bound, d + e - abs(v[z]))
        seen.append((L, d))
    if X[bound] < r * M:
        return

    if r == 8:
        # Full rank. Small negative generators and compression on the first plane.
        if -3 <= v[1] <= -1:
            small = price(-v[1], M + K[v[1]], 2)
            if (S - EPS) * 10000 > small * 6863:
                return
        t = 2 * (14 - D) - abs(v[4])
        A = M + sum(K[i] for i in v[1:4])
        if t > 0 and (S + EPS) * M < (A - EPS) * (M - R[t] - 1):
            return
    raise AssertionError((v, bound, S, p, r))


def verify():
    planes = trials = tests = 0
    for a in range(1, 17):
        for b in range(a, 17):
            for i, j, k in product((-a, a), (-b, b), options(b, a+b, a+b)):
                D = plane(i, j, k)
                if D < 0:
                    continue
                base = (0, i, j, k)
                w = walsh(base)
                if min(w) < -EPS or w[0] <= EPS:
                    continue
                pos = [x for x in w if x > EPS]
                p = min(M // 2, price(D, w[0], 4),
                        *(price(abs(x), M + K[x], 2) for x in base if x))
                assert min(pos) - EPS > M // 25 + 1
                assert (w[0] - EPS) * len(pos) > 4 * p + (M * len(pos) + 49) // 50
                planes += 1

                p = min(p, (4437 * M + 9999) // 10000)
                for c in range(b, 17):
                    if D + c < 9:
                        continue
                    tail = R[c] + 1
                    least = max(4, len(pos) + sum(x - EPS > 4 * tail for x in pos))
                    if (w[0] - EPS - 4 * tail) * least > 8 * p:
                        continue
                    for l, m, n in product((-c, c), options(c, c+a, c+a),
                                           options(c, c+b, c+b)):
                        if plane(i, l, m) < max(0, 9-b) or plane(j, l, n) < max(0, 9-a):
                            continue
                        y = w[0] + K[l] + K[m] + K[n]
                        if (y - EPS - tail) * least > 8 * p:
                            continue
                        for o in options(c, c+D, c+a+b):
                            trials += 1
                            S = y + K[o]
                            if S <= EPS or (S - EPS) * least > 8 * p:
                                continue
                            v = base + (l, m, n, o)
                            spec = walsh(v)
                            r = sum(x > EPS for x in spec)
                            if min(spec) < -EPS or r < 4 or (S - EPS) * r > 8 * p:
                                continue
                            tests += 1
                            check(v, D, p, S, r)
    print(planes, "first planes,", trials, "third-generator trials,", tests, "full tests")


if __name__ == "__main__":
    verify()
