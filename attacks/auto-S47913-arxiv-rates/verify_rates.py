"""Checks for the cards S47915-S47921 (arXiv:2612.22763, rates 0.003403 and 0.013612).

Pure Python, no dependencies.  Run:  uv run python attacks/auto-S47913-arxiv-rates/verify_rates.py
Every check either prints a line ending in OK or raises AssertionError.
"""
from decimal import Decimal as D, getcontext
from itertools import product, permutations, combinations
from math import comb, ceil, log2, sqrt

getcontext().prec = 60
LN2 = D(2).ln()


def lg(z):
    return z.ln() / LN2


def y(t):
    return (1 - t * t).sqrt()


def L(x, b):
    return 1 - x * b - y(x) * y(b)


# ------------------------------------------------------------ 1. the constants
x, u, b, rho = D("0.61767"), D("0.85672"), D("0.57331"), D("0.21507")
Wu = 2 * (u + y(u))
lam = 4 * (1 - y(u)) / Wu
C = 1 - lg(1 + (-lam * LN2).exp()) - 4 * L(x, u) / Wu
rate = ((1 - b) * rho / 2 - 2 * L(x, b)) / (1 + b)
print("lambda      =", lam)
print("C_x(u)      =", C)
print("rate        =", rate)
assert lam < 1
assert C > D("0.215077") > rho
assert rate > D("0.027225")
assert D("0.027225") / 8 > D("0.003403") and D("0.027225") / 2 > D("0.013612")
print("margins: C - 0.215077 = %.3e, rate - 0.027225 = %.3e" % (C - D("0.215077"), rate - D("0.027225")))
print("1. constants OK")

# ------------------------------------------- 2. sectors (S47915), k = 3, r = 2
k = 3
Fk = list(product((0, 1), repeat=k))
G = [(1, 1, 0), (0, 1, 1)]
r = len(G)


def dot(a, c):
    return sum(i * j for i, j in zip(a, c)) % 2


def add(a, c):
    return tuple((i + j) % 2 for i, j in zip(a, c))


def mul(a, c):
    return tuple(i * j for i, j in zip(a, c))


def span(rows, n):
    out = []
    for v in product((0, 1), repeat=len(rows)):
        d = (0,) * n
        for vi, g in zip(v, rows):
            if vi:
                d = add(d, g)
        out.append((v, d))
    return out


Dcode = span(G, k)
assert sum(2.0 ** -sum(d) for v, d in Dcode if any(d)) <= 1
labels = [(xx, yy) for xx in Fk for yy in Fk]
rows = [(p, q) for p in Fk for q in Fk]
ridx = {pq: i for i, pq in enumerate(rows)}


def bell(a, kk=k, F=None):
    F = F or Fk
    xx, yy = a
    v = {}
    for bb in F:
        v[(bb, add(bb, xx))] = (-1) ** dot(bb, yy) * 2.0 ** (-kk / 2)
    return v


def swap(d, pq):
    p, q = pq
    return (tuple(q[i] if d[i] else p[i] for i in range(len(d))),
            tuple(p[i] if d[i] else q[i] for i in range(len(d))))


for v, d in Dcode:
    for a in labels:
        Ba = bell(a)
        Sd = {swap(d, pq): amp for pq, amp in Ba.items()}
        sign = (-1) ** dot(d, mul(*a))
        assert all(abs(Sd.get(pq, 0) - sign * amp) < 1e-12 for pq, amp in Ba.items())
M = 2 ** (2 * k - r)
sizes = {}
for s in product((0, 1), repeat=r):
    S = [a for a in labels if tuple(dot(g, mul(*a)) for g in G) == s]
    sizes[s] = len(S)
    assert 1 <= len(S) <= 2 * M
    # I = 2^r U U^T - sum_{d != 0} sigma(d) S_d, entry by entry
    UUt = [[0.0] * len(rows) for _ in rows]
    for a in S:
        Ba = bell(a)
        for pq, amp in Ba.items():
            for pq2, amp2 in Ba.items():
                UUt[ridx[pq]][ridx[pq2]] += amp * amp2
    for i, pq in enumerate(rows):
        for j, pq2 in enumerate(rows):
            val = 2 ** r * UUt[i][j]
            for v, d in Dcode:
                if any(d) and swap(d, pq2) == pq:
                    val -= (-1) ** dot(v, s)
            assert abs(val - (1.0 if i == j else 0.0)) < 1e-9
assert min(sizes.values()) <= M
print("sector sizes", sorted(sizes.values()), "M =", M)
print("2. sectors and the identity OK")

# ------------------------------------- 3. the paired product test (S47916)
import random

random.seed(20261215)


def trial(k, G, s, e, xi, pi, h, ell):
    """Apply the trial map literally to Z^e c_{2k}; return the matrix as a dict."""
    n = 2 * k
    F = list(product((0, 1), repeat=k))

    def cubic(z):
        return sum(a * c * d for a, c, d in z) % 2

    def amp0(z):
        lin = sum(ei * zi for et, zt in zip(e, z) for ei, zi in zip(et, zt))
        return (-1) ** (lin + cubic(z)) * 2.0 ** (-3 * k)

    def amp1(z):  # after C X^xi C
        zz = tuple(tuple((a + c) % 2 for a, c in zip(zt, xt)) for zt, xt in zip(z, xi))
        return (-1) ** (cubic(z) + cubic(zz)) * amp0(zz)

    def amp2(zp):  # after the permutation: triple j moves to position pi[j]
        return amp1(tuple(zp[pi[j]] for j in range(n)))

    out = {}
    for xx in F:
        for yy in F:
            tot = 0.0
            for q in F:
                if tuple(dot(g, q) for g in G) != s:
                    continue
                acc = 0.0
                for t1 in F:
                    for t2 in F:
                        zp = tuple((xx[j], yy[j], t1[j]) for j in range(k)) + \
                             tuple((xx[j], yy[j], t2[j]) for j in range(k))
                        acc += (-1) ** (dot(t1, q) + dot(t2, q)) * amp2(zp)
                tot += acc * 2.0 ** (-k) * 2.0 ** (-k / 2)
            tot *= 2.0 ** (5 * k / 2)
            if abs(tot) < 1e-12:
                continue
            col = tuple(dot(hr, xx + yy) for hr in h)
            for pq, a in bell((xx, yy), k, F).items():
                out[(pq, col)] = out.get((pq, col), 0.0) + tot * a
    return out


def predicted(k, G, s, e, xi, pi, h, ell):
    n = 2 * k
    F = list(product((0, 1), repeat=k))
    pe = [None] * n
    for j in range(n):
        pe[pi[j]] = e[j]
    u1, v1, z1 = (tuple(pe[j][i] for j in range(k)) for i in range(3))
    u2, v2, z2 = (tuple(pe[k + j][i] for j in range(k)) for i in range(3))
    out = {}
    if z1 != z2:
        return out
    sign0 = (-1) ** sum(ei * xi_ for et, xt in zip(e, xi) for ei, xi_ in zip(et, xt))
    target = tuple((si + dot(g, z1)) % 2 for si, g in zip(s, G))
    for xx in F:
        for yy in F:
            if tuple(dot(g, mul(xx, yy)) for g in G) != target:
                continue
            sg = sign0 * (-1) ** (dot(add(u1, u2), xx) + dot(add(v1, v2), yy))
            col = tuple(dot(hr, xx + yy) for hr in h)
            for pq, a in bell((xx, yy), k, F).items():
                out[(pq, col)] = out.get((pq, col), 0.0) + sg * a
    return out


def same(m1, m2):
    return all(abs(m1.get(key, 0.0) - m2.get(key, 0.0)) < 1e-9 for key in set(m1) | set(m2))


count = 0
k1, G1 = 1, [(1,)]
words1 = list(product(product((0, 1), repeat=3), repeat=2))
for e in words1:
    for pi in permutations(range(2)):
        for s in product((0, 1), repeat=1):
            for h in ([(1, 0)], [(0, 1)], [(1, 1)], [(0, 0)], [(1, 0), (0, 1)]):
                xi = random.choice(words1)
                assert same(trial(k1, G1, s, e, xi, pi, h, len(h)), predicted(k1, G1, s, e, xi, pi, h, len(h)))
                count += 1
k2, G2 = 2, [(1, 1)]
triples = list(product((0, 1), repeat=3))
for _ in range(120):
    e = tuple(random.choice(triples) for _ in range(4))
    if random.random() < 0.5:  # force a match often: copy the t part across the halves
        e = (e[0], e[1], e[2][:2] + (e[0][2],), e[3][:2] + (e[1][2],))
    xi = tuple(random.choice(triples) for _ in range(4))
    pi = random.choice([p for p in permutations(range(4))])
    pi = pi if random.random() < 0.5 else (0, 1, 2, 3)
    s = (random.randint(0, 1),)
    h = [tuple(random.randint(0, 1) for _ in range(4)) for _ in range(3)]
    assert same(trial(k2, G2, s, e, xi, pi, h, 3), predicted(k2, G2, s, e, xi, pi, h, 3))
    count += 1
print("3. product test formula on", count, "instances (k = 1 exhaustive in e, pi, s; k = 2 sampled) OK")

# ------------------------------------------------ 4. matching counts (S47916)
for kk in (2, 3, 4, 5):
    for Wt in range(0, 2 * kk + 1):
        matches = 0
        for T in combinations(range(2 * kk), Wt):
            first = {j for j in T if j < kk}
            second = {j - kk for j in T if j >= kk}
            matches += first == second
        want = comb(kk, Wt // 2) if Wt % 2 == 0 else 0
        assert matches == want
        if Wt % 2 == 0:
            assert matches * comb(kk, Wt // 2) <= comb(2 * kk, Wt)
print("4. matching counts C(k,w) of C(2k,2w), and C(k,w)^2 <= C(2k,2w) OK")

# ------------------------------------ 5. arithmetic of the hash length (S47917)
for kk in range(1, 301):
    for rr in range(0, kk + 1):
        t = rr / 2
        ell = ceil(2 * kk - rr + t + 2 * log2(kk + 1) + 4)
        Mm = 2.0 ** (2 * kk - rr)
        assert 2 * Mm * (kk + 1) * 2.0 ** t * 2.0 ** (-ell) <= 1 / (8 * (kk + 1)) * (1 + 1e-12)
        assert 4 * 2.0 ** (2 * kk - ell - t) <= 1 / (4 * (kk + 1) ** 2) * (1 + 1e-12)
        assert 2 * kk - ell >= rr / 2 - 2 * log2(kk + 1) - 5 - 1e-9
        assert 2.0 ** rr * 0.75 ** (4 * kk) <= (81 / 128) ** kk * (1 + 1e-12)
print("5. hash length arithmetic for k <= 300, 0 <= r <= k OK")

# ------------------------------------------- 6. the two Clifford means (S47920)
w8 = complex(sqrt(0.5), sqrt(0.5))
Dm = [[0, w8.conjugate()], [w8, 0]]
Tv = [sqrt(0.5), w8 * sqrt(0.5)]
X2, Y2, Z2 = [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]


def mm(A, B):
    return [[sum(A[i][l] * B[l][j] for l in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def close(A, B):
    return all(abs(A[i][j] - B[i][j]) < 1e-12 for i in range(len(A)) for j in range(len(A[0])))


assert close([[(i == j) / 2 + Dm[i][j] / 2 for j in range(2)] for i in range(2)],
             [[Tv[i] * Tv[j].conjugate() for j in range(2)] for i in range(2)])
assert close(mm(mm(Dm, X2), Dm), Y2) and close(mm(mm(Dm, Y2), Dm), X2)
assert close(mm(mm(Dm, Z2), Dm), [[-1, 0], [0, 1]])
B8 = list(product((0, 1), repeat=3))
mean = [[0.0] * 8 for _ in range(8)]
for xi in B8:  # <z| CCZ X^xi CCZ |z'> = (-1)^(f(z)+f(z')) [z = z' + xi]
    for i, z in enumerate(B8):
        zz = add(z, xi)
        mean[i][B8.index(zz)] += (-1) ** (z[0] * z[1] * z[2] + zz[0] * zz[1] * zz[2]) / 8
c1 = [(-1) ** (z[0] * z[1] * z[2]) / sqrt(8) for z in B8]
assert close(mean, [[c1[i] * c1[j] for j in range(8)] for i in range(8)])
print("6. (I + D)/2 = |T><T|, D Clifford, mean of CCZ X^xi CCZ = |c_1><c_1| OK")
print("ALL OK")
