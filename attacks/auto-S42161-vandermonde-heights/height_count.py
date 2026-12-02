"""Points of P^1(Q(zeta_8)) by absolute Weil height, and the Vandermonde budget.

lambda = alpha/beta with alpha, beta in Z[zeta_8] (a PID), H(lambda)^4 = prod over the four
embeddings of max(|s alpha|, |s beta|) = (M1 M2)^2 when alpha, beta are coprime; a common
factor only raises the product, so the minimum over all pairs is H^4. Multiplying both by the
unit 1+sqrt2 scales (M1, M2) by (rho, 1/rho), so a pair with M1 M2 <= X^2 can be balanced to
M1, M2 <= X sqrt(rho), and then every coordinate in the basis 1, z, z^2, z^3 is at most that.
Budget: S(c) = sum over lambda of hinv(A - c log2 H(lambda)), A = 0.02298134, over all
lambda with log2 H < A/c, including 0 and infinity (height 1).
usage: height_count.py tau_max c
"""
import sys
import numpy as np
from itertools import product

tau, c = float(sys.argv[1]), float(sys.argv[2])
A = 0.02298134
z = np.exp(1j * np.pi / 4)
rho = 1 + np.sqrt(2)
X = 2.0 ** tau
Mmax = X * np.sqrt(rho)
B = int(np.floor(Mmax))
coords = np.array(list(product(range(-B, B + 1), repeat=4)))
v1 = coords @ np.array([z ** k for k in range(4)])
v2 = coords @ np.array([z ** (3 * k) for k in range(4)])
ok = (np.abs(v1) <= Mmax + 1e-9) & (np.abs(v2) <= Mmax + 1e-9) & np.any(coords != 0, axis=1)
v1, v2 = v1[ok], v2[ok]
a1, a2 = np.abs(v1), np.abs(v2)
print(f"tau={tau} c={c}: box B={B}, {ok.sum()} nonzero elements", flush=True)
best = {}
lim = X * X * (1 + 1e-9)
for i in range(len(v1)):
    P = np.maximum(a1[i], a1) * np.maximum(a2[i], a2)
    sel = np.flatnonzero(P <= lim)
    lam = np.round(v1[i] / v1[sel], 8)
    for l, p in zip(lam, P[sel]):
        k = (float(l.real) + 0.0, float(l.imag) + 0.0)
        if p < best.get(k, np.inf):
            best[k] = p
keys = list(best.keys())
logH = np.log2(np.array([best[k] for k in keys])) / 2  # H^4 = P^2, so log2 H = log2(P)/2
stab = np.array([k in [(1.0, 0.0), (-1.0, 0.0), (0.0, 1.0), (0.0, -1.0)] for k in keys])
logH = np.concatenate([logH, [0.0]])                   # lambda = infinity (0 is left out)
stab = np.concatenate([stab, [True]])
print("stabilizer lambda found (without 0):", int(stab.sum()))
rate = np.where(stab, 0.0, np.maximum(1.0, logH))      # nullity and height lower bounds


def h2(p):
    return -p * np.log2(p) - (1 - p) * np.log2(1 - p)


def hinv(y):
    if y <= 0:
        return 0.0
    lo, hi = 0.0, 0.5
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if h2(mid) < y else (lo, mid)
    return lo


PG = np.linspace(1e-12, 0.01, 400001)               # h2 is increasing on [0, 1/2]
HG = h2(PG)


def budget(cc, r):
    y = A - cc * np.asarray(r)
    y = y[y > 0]
    return float(np.sum(np.interp(y, HG, PG)))


print("height-1 points without 0:", int(np.sum(logH < 1e-9)))
for t in np.arange(0.0, tau + 1e-9, 0.125):
    sel = logH <= t + 1e-9
    print(f"log2H <= {t:5.3f}: N = {sel.sum():6d}  S_height = {budget(c, logH[sel]):.5f}"
          f"  S_rate = {budget(c, rate[sel]):.5f}", flush=True)
need = {"necessary 1-2*alpha*theta": 1 - 2 * 0.46010 * 0.42895,
        "sufficient 1-alpha*theta": 1 - 0.46010 * 0.42895}
H1 = rate[(rate <= 1.0) & ~stab]
print(f"nonstabilizer lambda with H <= 2: {len(H1)}; their budget at c: {budget(c, H1):.5f};"
      f" stabilizer budget {budget(c, rate[stab]):.5f}; one rate-1 lambda gives {hinv(A - c):.6f}")
for name, v in need.items():
    lo, hi = 1e-4, A / 1.0
    for _ in range(40):                                 # ceiling c*: largest c with budget >= v
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if budget(mid, rate[rate < A / mid]) >= v else (lo, mid)
    print(f"{name} = {v:.5f}: ceiling c* = {lo:.6f} (valid if A/c* <= tau, A/c* = {A / lo:.4f})")
