# Referee D2: parameters of S47911, S47908 and the second proof of S47826.
from fractions import Fraction as Fr
from math import log2, cos, pi, ceil, sqrt

L255 = log2(255)
print("log2(255) =", L255)

# ---------------- S47911 ----------------
print("== S47911")
for i in range(1, 9):
    u = 16 ** i
    r = 130 * u
    s = -(-r // 4)
    t = 9 * u // 2
    assert 2 * t == 9 * u and 2 * s == 65 * u
    d = 32 * u + s + t - 1
    P = 3 * d + 1
    assert d == 69 * u - 1 and P == 207 * u - 2
    assert s + P <= 240 * u, (u, s + P)
    assert 108 * P == 22356 * u - 216
    # S47909 at index i+1: genus <= 16(u-1) <= 16u, places >= 240u+1 >= 1+s+P
    assert 16 * (u - 1) <= 16 * u and 1 + s + P <= 240 * u + 1
    # Riemann-Roch degrees
    g = 16 * u
    assert d - s - t == 32 * u - 1 >= 2 * g - 1 and 3 * d - P == -1
print("parameters r=130u, s=65u/2, t=9u/2, d=69u-1, P=207u-2, N=22356u-216: identities hold, u=16^1..16^8")
lhs = Fr(9, 4) * L255 - 22356 / 6000
print("9/4 log2 255 - 22356/6000 =", float(lhs), " vs 0.10175*130 =", 0.10175 * 130)
assert lhs > 0.10175 * 130
rate = Fr(130) * Fr(582, 10000) / 22356
print("130*0.0582/22356 =", float(rate), " 1/3000 =", 1 / 3000, " exact comparison:", rate > Fr(1, 3000))
assert rate > Fr(1, 3000)
# the error sequence: log2 eps_i <= (N+m)/6000 - (9u/4) log2 255 ; target -0.10175 r - log2 r
for m in (1, 2, 1000, 10 ** 6, 10 ** 9):
    row = []
    for i in (1, 2, 4, 8, 12):
        u = 16 ** i
        N = 22356 * u - 216
        j = -(-N // m)
        assert m * j < N + m
        le = m * j / 6000 - 2.25 * u * L255
        tgt = -0.10175 * 130 * u - log2(130 * u)
        row.append(round(le - tgt, 3))
    print(f"   m={m}: log2(eps_i) - log2(2^(-0.10175 r)/r) at i=1,2,4,8,12:", row)
# finite-u value of the bound  0.0582*130u / (N/m+1) / m  as u grows (m fixed)
for m in (1, 3000, 10 ** 6):
    vals = []
    for i in (1, 3, 6, 10):
        u = 16 ** i
        N = 22356 * u - 216
        j = -(-N // m)
        vals.append(0.0582 * 130 * u / j / m)
    print(f"   m={m}: 0.0582*130u/(j m) at i=1,3,6,10:", ["%.8f" % v for v in vals])
# consequences
print("   1-delta^2 >= 2^(-m/3000) at delta=1/2 needs m >=", ceil(3000 * log2(4 / 3)))
m = 2
while 2 ** (m / 3000) < m ** 3:
    m += 1
print("   2^(m/3000) >= m^3 from m =", m, "on (checked up to 10^6:",
      all(mm / 3000 >= 3 * log2(mm) for mm in range(m, 10 ** 6, 997)), ")")
theta = log2(1 / cos(pi / 8) ** 2)
print("   theta = log2(1/cos^2(pi/8)) =", theta)

# ---------------- S47908 ----------------
print("== S47908")
print("   0.0582/4 =", Fr(582, 10000) / 4, "= 0.01455:", Fr(582, 10000) / 4 == Fr(1455, 100000))
print("   0.10175/4 =", Fr(10175, 100000) / 4, "= 0.0254375:", Fr(10175, 100000) / 4 == Fr(254375, 10 ** 7))
print("   1/69 =", 1 / 69, "< 0.01455:", Fr(1, 69) < Fr(1455, 100000))
c2 = cos(pi / 8) ** 2
print("   cos^2(pi/8) =", c2, " 1-cos^2 =", 1 - c2, " 2^-4 =", 2 ** -4)
assert all(1 - c2 ** mm > 2.0 ** (-4 * mm) for mm in range(1, 400))
mm = 2
while 2 ** (mm / 69) < mm ** 3:
    mm += 1
print("   2^(m/69) >= m^3 from m =", mm)

# ---------------- S47826, second proof ----------------
print("== S47826 second proof")
worst_ratio = 0.0
for eps in (0.0, 1e-9, 0.1, 0.5, 0.9, 0.99, 0.999999, 1 - 1e-12):
    a = eps / sqrt(1 - eps * eps)
    lam = max(0.0, log2(a)) if a > 0 else 0.0
    A = 8640 * (1 + 0.09 * lam)
    for k in range(1, 201):
        s = -(-k // 4)
        t = 1
        # least t >= 1 with a 255^(-t/2) <= 2^(-3k), in logs to avoid underflow
        if a > 0:
            while log2(a) - t * L255 / 2 > -3 * k:
                t += 1
        assert t <= 1 + (6 * k + 2 * lam) / L255 + 1e-9
        assert t <= 1 + 0.76 * k + 0.26 * lam + 1e-9
        assert s <= (k + 3) / 4
        X = 4 * s + 3 * t - 2
        assert X <= 3.28 * k + 4 + 0.78 * lam + 1e-9 <= (7.28 + 0.78 * lam) * k + 2e-9
        u = 1
        while 144 * u < X:
            u *= 16
        d = 32 * u + s + t - 1
        P = 3 * d + 1
        assert P == 96 * u + 3 * s + 3 * t - 2
        assert s + P <= 240 * u and P <= 240 * u
        assert u == 1 or 9 * u < X
        assert u <= (1 + 0.09 * lam) * k + 1e-9
        assert 108 * P <= 25920 * u <= 3 * A * k + 1e-6
        assert 108 * P <= 3 * ceil(A * k)
        if a > 0:
            assert log2(a) - t * L255 / 2 <= -3 * k
        worst_ratio = max(worst_ratio, 108 * P / (3 * ceil(A * k)))
    print(f"   eps={eps!r}: a={a:.6g}, lambda={lam:.4f}, A={A:.1f}: all inequalities hold for k=1..200")
print("   max of 108P / (3 ceil(Ak)) over the grid:", worst_ratio)
print("   6/log2 255 =", 6 / L255, " 2/log2 255 =", 2 / L255, " 7.28/9 =", 7.28 / 9, " 0.78/9 =", 0.78 / 9)
print("ALL OK")
