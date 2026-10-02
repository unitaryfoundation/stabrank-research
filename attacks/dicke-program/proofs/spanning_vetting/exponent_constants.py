#!/usr/bin/env python3
"""Constants for Note 2d: the best certified ratio log2(r)/m, the exponent
beta = log2(54)/13, and the layer-constant decay exponent gamma obtained by
optimizing s/k in S(s)/binom(s,k) with S(13q) <= 54^q.  All arithmetic in
mpmath at 50 digits; the optimizer is checked against a direct scan and
the stationarity condition, and the O(log k) claim is checked by brute
force against the exact minimum over multiples of 13 for a range of k."""
from math import comb
import mpmath as mp
mp.mp.dps = 50

exact = {1: 2, 2: 3, 3: 4, 4: 5, 5: 6, 6: 8}           # Note 2, Proposition 6
certified = {7: 12, 8: 15, 9: 18, 10: 24, 11: 36, 12: 45, 13: 54, 14: 81}
print("ratios log2(S(m))/m (exact for m <= 6, certified upper bounds above):")
best = None
for m, r in sorted({**exact, **certified}.items()):
    ratio = mp.log(r, 2) / m
    print("  m=%2d r=%3d  %s" % (m, r, mp.nstr(ratio, 12)))
    if best is None or ratio < best[0]:
        best = (ratio, m, r)
beta, m0, r0 = best
print("best: m=%d, r=%d, beta=%s" % (m0, r0, mp.nstr(beta, 20)))
assert (m0, r0) == (13, 54)

# gamma: maximize g(sigma) = sigma H(1/sigma) - beta sigma over sigma > 1
def H(p):
    return -p * mp.log(p, 2) - (1 - p) * mp.log(1 - p, 2)
def g(s):
    return s * H(1 / s) - beta * s
two_beta = mp.power(2, beta)              # = 54^(1/13)
sigma0 = two_beta / (two_beta - 1)
gamma_closed = -mp.log(two_beta - 1, 2)
gamma_num = g(sigma0)
print("2^beta = 54^(1/13) =", mp.nstr(two_beta, 20))
print("sigma0 = 2^beta/(2^beta-1) =", mp.nstr(sigma0, 20))
print("g(sigma0) =", mp.nstr(gamma_num, 20))
print("-log2(2^beta - 1) =", mp.nstr(gamma_closed, 20))
assert abs(gamma_num - gamma_closed) < mp.mpf(10) ** -40
# stationarity and concavity
dg = mp.diff(g, sigma0)
d2g = mp.diff(g, sigma0, 2)
print("g'(sigma0) =", mp.nstr(dg, 5), " g''(sigma0) =", mp.nstr(d2g, 10))
assert abs(dg) < mp.mpf(10) ** -30 and d2g < 0
# scan: no sigma in (1, 200] beats sigma0
scan = max(g(mp.mpf(1) + mp.mpf(k) / 1000) for k in range(1, 200000))
assert scan <= gamma_num + mp.mpf(10) ** -30
print("scan max over sigma in (1, 200] =", mp.nstr(scan, 20), "<= gamma")

# brute force: exact min over multiples of 13 of 54^(s/13)/binom(s,k), vs 2^{-gamma k}
print("k, -log2(min_s 54^(s/13)/C(s,k))/k, gamma, and the O(log k) residual r(k) = log2(min) + gamma k:")
for k in [10, 20, 50, 100, 200, 400]:
    vals = []
    for q in range(1, 200):
        s = 13 * q
        if s >= k:
            vals.append(mp.log(mp.power(54, q), 2) - mp.log(comb(s, k), 2))
    mn = min(vals)
    print("  k=%4d  rate=%s  residual=%s  (log2 k = %s)" % (k, mp.nstr(-mn / k, 10), mp.nstr(mn + gamma_closed * k, 6), mp.nstr(mp.log(k, 2), 5)))
# comparison with Note 6d's gamma from S(6) = 8 and Note 2b's from S(8) <= 15
g6 = mp.log(2 + mp.sqrt(2), 2) - mp.mpf(1) / 2
g8 = -mp.log(mp.power(15, mp.mpf(1) / 8) - 1, 2)
print("gamma from S(6)=8:", mp.nstr(g6, 12), " from S(8)<=15:", mp.nstr(g8, 12), " from S(13)<=54:", mp.nstr(gamma_closed, 12))
