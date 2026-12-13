"""Referee D1: exact parameter checks for S47908, S47911 and the second proof of S47826."""
import math
from fractions import Fraction as Fr

L255 = math.log2(255)
print("log2(255) =", L255)

# ---------------- S47908
print("0.10175/4 == 0.0254375:", Fr(10175, 100000) / 4 == Fr(254375, 10000000))
print("0.0582/4 == 0.01455:", Fr(582, 10000) / 4 == Fr(1455, 100000))
print("1/69 < 0.01455:", Fr(1, 69) < Fr(1455, 100000), float(Fr(1, 69)))
c2 = math.cos(math.pi / 8) ** 2
print("1 - cos^2(pi/8) =", 1 - c2, "> 2^-4 =", 2.0 ** -4,
      "; m=1..60 all ok:", all(1 - c2 ** m > 2.0 ** (-4 * m) for m in range(1, 61)))

# ---------------- S47911
for i in range(1, 7):
    u = 16 ** i
    r = 130 * u
    s = -(-r // 4)
    assert (9 * u) % 2 == 0
    t = 9 * u // 2
    d = 32 * u + s + t - 1
    P = 3 * d + 1
    N = 108 * P
    ok = (2 * s == 65 * u and d == 69 * u - 1 and P == 207 * u - 2
          and N == 22356 * u - 216 and s + P <= 240 * u and d - s - t == 32 * u - 1)
    print("i=%d u=%d: s=%d t=%d d=%d P=%d N=%d  identities and s+P<=240u: %s  (240u-s-P=%d)"
          % (i, u, s, t, d, P, N, ok, 240 * u - s - P))
lhs = 9 / 4 * L255 - 22356 / 6000
print("9/4 log2 255 - 22356/6000 =", lhs, " 0.10175*130 =", 0.10175 * 130, " gap =", lhs - 13.2275)
# exact: (9/4) log2 255 > 13.2275 + 3.726 = 16.9535  <=>  255^90000 > 2^678140
print("exact integer form 255^90000 > 2^678140:", 255 ** 90000 > 2 ** 678140)
rate = Fr(130) * Fr(582, 10000) / 22356
print("130*0.0582/22356 =", float(rate), " > 1/3000:", rate > Fr(1, 3000), " 1/3000 =", 1 / 3000)
# epsilon / (2^(-0.10175 r)/r) upper bound, log2, for a few m and i
for m in (1, 1000, 10 ** 6):
    row = []
    for i in range(1, 7):
        u = 16 ** i
        N = 22356 * u - 216
        log_eps = (N + m) / 6000 - 9 * u / 4 * L255
        row.append(round(log_eps + 0.10175 * 130 * u + math.log2(130 * u), 1))
    print("m=%d: log2 of eps*r*2^(0.10175 r), i=1..6:" % m, row)
# the limit of 130u*0.0582*m/(N+m) over m
for m in (1, 3000, 10 ** 6):
    print("m=%d: 130u*0.0582/(N+m) at i=3,6,9:" % m,
          [float(Fr(130 * 16 ** i) * Fr(582, 10000) / (22356 * 16 ** i - 216 + m)) for i in (3, 6, 9)])
print("S41800 at delta=1/2: 3/4 >= 2^(-n/3000) iff n >=", 3000 * math.log2(4 / 3))
n = 2
while 2 ** (n / 3000) < n ** 3:
    n += 1
print("2^(n/3000) >= n^3 from n =", n, "(and stays: exponent growth)")

# ---------------- S47826, second proof: brute force over k and a = 2^(L/2)
c6, c2_ = 6 / L255, 2 / L255
print("6/log2(255) =", c6, "<= 0.76;  2/log2(255) =", c2_, "<= 0.26")
worst_u = Fr(0)
worst_A = Fr(0)
cases = 0
for twoL in [None] + list(range(-400, 2001, 23)):     # None means a = 0
    lam = 0.0 if twoL is None else max(0.0, twoL / 2)
    lamF = Fr(0) if twoL is None else max(Fr(0), Fr(twoL, 2))
    A = 8640 * (1 + Fr(9, 100) * lamF)
    for k in list(range(1, 200)) + [1000, 4096, 10 ** 4]:
        s = -(-k // 4)
        # least t >= 1 with a 255^(-t/2) <= 2^(-3k)  <=>  255^t >= 2^(6k + 2 log2 a)
        t = 1
        if twoL is not None:
            e = 6 * k + twoL
            if e > 0:
                t = max(1, int(e / L255) - 1)       # float guess, then exact
                while t > 1 and 255 ** (t - 1) >= 2 ** e:
                    t -= 1
                while 255 ** t < 2 ** e:
                    t += 1
                assert 255 ** t >= 2 ** e and (t == 1 or 255 ** (t - 1) < 2 ** e)
        assert t <= 1 + 0.76 * k + 0.26 * lam + 1e-9
        w = 4 * s + 3 * t - 2
        assert w <= 3.28 * k + 4 + 0.78 * lam + 1e-9
        u = 1
        while 144 * u < w:
            u *= 16
        d = 32 * u + s + t - 1
        P = 3 * d + 1
        assert P == 96 * u + 3 * s + 3 * t - 2
        assert s + P <= 240 * u and P <= 240 * u
        assert u == 1 or 9 * u < w
        assert Fr(u) <= (1 + Fr(9, 100) * lamF) * k
        assert 108 * P <= 3 * A * k <= 3 * math.ceil(A * k)
        worst_u = max(worst_u, Fr(u, 1) / ((1 + Fr(9, 100) * lamF) * k))
        worst_A = max(worst_A, Fr(108 * P) / (3 * A * k))
        cases += 1
print("S47826 brute force: cases", cases, " max u/((1+0.09 lam)k) =", float(worst_u),
      " max 108P/(3Ak) =", float(worst_A))
