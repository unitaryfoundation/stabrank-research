#!/usr/bin/env python3
"""Constants for Note 2e (mpmath, 50 digits).

  * the sector bound S(5a + q) <= 3^a T(1^a, Q) evaluated with the known
    values T(1^a, Q) = S(a + q) (a + q <= 6) and the certified S(7..14);
  * the ratios log2(r)/m of the new finite bounds and their minimum;
  * the asymptotic exponent beta* = log2(3)/4 from S(5t) <= 3^t S(t) and the
    layer-constant decay exponent gamma* = -log2(2^beta* - 1) = -log2(3^(1/4) - 1),
    derived as in Note 2d (stationary point sigma_0 = 2^beta/(2^beta - 1)).
"""
from math import comb
import mpmath as mp
mp.mp.dps = 50

S_KNOWN = {0: 1, 1: 2, 2: 3, 3: 4, 4: 5, 5: 6, 6: 8, 7: 12, 8: 15, 9: 18, 10: 24,
           11: 36, 12: 45, 13: 54, 14: 81}

print("finite bounds S(5a + q) <= 3^a S(a + q) when a spanning set of Sym_{a+q} with the")
print("needed block symmetry is available (a + q <= 6: symmetric or (3,3)-symmetric sets;")
print("a + q = 7, 8 with q <= 4: the (5,2), (5,3) block sets restricted to sub-blocks):")
rows = []
for a in range(3, 7):
    for q in range(0, 5):
        n = a + q
        if n > 8:
            continue
        m = 5 * a + q
        r = 3 ** a * S_KNOWN[n]
        ratio = mp.log(r, 2) / m
        rows.append((m, a, q, r, ratio))
rows.sort()
for m, a, q, r, ratio in rows:
    print("  m=%2d  a=%d q=%d  r=%6d  log2(r)/m=%s" % (m, a, q, r, mp.nstr(ratio, 8)))
best = min(rows, key=lambda t: t[4])
print("best finite ratio among these: m=%d r=%d ratio=%s" % (best[0], best[3], mp.nstr(best[4], 12)))

beta_star = mp.log(3, 2) / 4
print("asymptotic: c_sym <= log2(3)/4 =", mp.nstr(beta_star, 20))
# limit check: (a log2 3 + log2 S(4)) / (4a + 4) decreases to beta*
for a in (4, 10, 100, 1000, 10000):
    print("  a=%5d, n=4: ratio %s" % (a, mp.nstr((a * mp.log(3, 2) + mp.log(5, 2)) / (4 * a + 4), 12)))


def H(p):
    return -p * mp.log(p, 2) - (1 - p) * mp.log(1 - p, 2)


def gamma_of(beta):
    g = lambda s: s * H(1 / s) - beta * s
    two_beta = mp.power(2, beta)
    sigma0 = two_beta / (two_beta - 1)
    closed = -mp.log(two_beta - 1, 2)
    assert abs(g(sigma0) - closed) < mp.mpf(10) ** -40
    assert abs(mp.diff(g, sigma0)) < mp.mpf(10) ** -30 and mp.diff(g, sigma0, 2) < 0
    scan = max(g(mp.mpf(1) + mp.mpf(k) / 1000) for k in range(1, 200000))
    assert scan <= closed + mp.mpf(10) ** -30
    return sigma0, closed


for label, beta in (("beta = log2(54)/13 (Note 2d)", mp.log(54, 2) / 13),
                    ("beta = log2(216)/18 (new finite)", mp.log(216, 2) / 18),
                    ("beta* = log2(3)/4 (asymptotic)", beta_star)):
    sigma0, gamma = gamma_of(beta)
    print("%s: 2^beta=%s sigma0=%s gamma=%s" % (label, mp.nstr(mp.power(2, beta), 12), mp.nstr(sigma0, 12), mp.nstr(gamma, 15)))

print("gamma* closed form -log2(3^(1/4) - 1) =", mp.nstr(-mp.log(mp.power(3, mp.mpf(1) / 4) - 1, 2), 20))
# finite layer bounds from S(18) <= 216 on the lattice 18Z, as in Note 2d
print("finite: -log2(min_s 216^(s/18)/C(s,k))/k over multiples s of 18:")
for k in (10, 20, 50, 100, 200):
    vals = [mp.log(mp.power(216, q), 2) - mp.log(comb(18 * q, k), 2) for q in range(1, 200) if 18 * q >= k]
    print("  k=%3d rate=%s" % (k, mp.nstr(-min(vals) / k, 8)))
