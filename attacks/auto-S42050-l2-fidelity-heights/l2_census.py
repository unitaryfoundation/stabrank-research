"""Census of Q(zeta_8) under the L2 / fidelity rate bound, and the S42050 budget.

usage: l2_census.py tau_max      (tau_max >= A/0.014 = 1.64152; every lambda with log2 H <= tau_max is listed)

For lambda = alpha/beta (alpha, beta in Z[zeta_8] coprime), the two complex places v = sigma_1, sigma_3,
x_v = |sigma_v lambda|^2, Den = N(beta) = |sigma_1 beta|^2 |sigma_3 beta|^2, phi = log2(1/cos^2(pi/8)):
    rho*(lambda) = least rho with 4 rho - sum_v max(log2(1+x_v) + (rho-1) phi, log2 max(1,x_v) + rho phi) >= log2 Den.
The rate bound is r(lambda) >= LB(lambda) = max(1, max over the 48-element Clifford orbit of rho*), for
non-stabilizer lambda. rho* >= log2 H, so an orbit point missing from the list has rho* > tau_max.
Enumeration of pairs as in attacks/auto-S42161-vandermonde-heights/height_count.py (refereed complete).
"""
import sys
from itertools import product
import numpy as np

tau = float(sys.argv[1])
A, c, NEED = 0.02298134, 0.014, 1 - 0.46010 * 0.42895
z = np.exp(1j * np.pi / 4)
PHI = np.log2(4 / (2 + np.sqrt(2)))
X = 2.0 ** tau
Mmax = X * np.sqrt(1 + np.sqrt(2))
B = int(np.floor(Mmax))
coords = np.array(list(product(range(-B, B + 1), repeat=4)))
v1 = coords @ np.array([z ** k for k in range(4)])
v2 = coords @ np.array([z ** (3 * k) for k in range(4)])
ok = (np.abs(v1) <= Mmax + 1e-9) & (np.abs(v2) <= Mmax + 1e-9) & np.any(coords != 0, axis=1)
v1, v2 = v1[ok], v2[ok]
a1, a2 = np.abs(v1), np.abs(v2)
best = {}                                   # key -> (P, Den, x1, x2)
lim = X * X * (1 + 1e-9)
for i in range(len(v1)):
    P = np.maximum(a1[i], a1) * np.maximum(a2[i], a2)
    sel = np.flatnonzero(P <= lim)
    lam = np.round(v1[i] / v1[sel], 8)
    den = (a1[sel] * a2[sel]) ** 2
    x1, x2 = (a1[i] / a1[sel]) ** 2, (a2[i] / a2[sel]) ** 2
    for t in range(len(sel)):
        k = (float(lam[t].real) + 0.0, float(lam[t].imag) + 0.0)
        p = P[sel[t]]
        if p < best.get(k, (np.inf,))[0] - 1e-9:
            best[k] = (p, den[t], x1[t], x2[t])


def rho_star(den, x1, x2):
    """least rho with f(rho) >= log2 Den; branch t=0 (whole code space, mass F^(m-l)) and t=1 (one coordinate,
    mass F^m) of the code-mass bound S4550"""
    target = np.log2(den)
    f = lambda r: 4 * r - sum(max(np.log2(1 + x) + (r - 1) * PHI, np.log2(max(1.0, x)) + r * PHI)
                              for x in (x1, x2)) - target
    lo, hi = 0.0, 20.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if f(mid) >= 0 else (mid, hi)
    return lo                               # rounded down: the conservative direction for a lower bound


STAB = {(1.0, 0.0), (-1.0, 0.0), (0.0, 1.0), (0.0, -1.0)}
rho = {k: rho_star(*best[k][1:]) for k in best if k not in STAB}
logH = {k: np.log2(best[k][0]) / 2 for k in best}


def key(w):
    w = complex(np.round(w, 8))
    return (float(w.real) + 0.0, float(w.imag) + 0.0)


def normal(M):                              # representative of M modulo scalars
    e = M.flatten()[np.argmax(np.abs(M.flatten()) > 1e-9)]
    return M / e


GENS = [np.diag([1, 1j]), np.array([[1, 1], [1, -1]]) / np.sqrt(2), np.array([[0, 1], [1, 0]])]
CLIFF, todo = [np.eye(2, dtype=complex)], [np.eye(2, dtype=complex)]
while todo:                                 # the 24 one-qubit Cliffords modulo phase, as exact products
    M = todo.pop()
    for G in GENS:
        N = normal(G @ M)
        if all(np.max(np.abs(N - K)) > 1e-9 for K in CLIFF):
            CLIFF.append(N)
            todo.append(N)
assert len(CLIFF) == 24, len(CLIFF)


GRID = {}                                   # tolerant lookup: cells of side 1e-5
for kk in best:
    GRID.setdefault((round(kk[0] * 1e5), round(kk[1] * 1e5)), []).append(kk)
STAB_C = [0, 1, -1, 1j, -1j]


def find(w):
    """the listed key within 1e-6 of w, or None (then log2 H(w) > tau)"""
    if abs(w) > 1e7 or min(abs(w - s) for s in STAB_C) < 1e-6:
        raise ValueError(f"orbit reached a stabilizer value: {w}")
    cx, cy = round(w.real * 1e5), round(w.imag * 1e5)
    hits = [kk for dx in (-1, 0, 1) for dy in (-1, 0, 1) for kk in GRID.get((cx + dx, cy + dy), [])
            if abs(complex(*kk) - w) < 1e-6]
    if len(hits) > 1:
        raise ValueError(f"ambiguous lookup at {w}: {hits}")
    return hits[0] if hits else None


def orbit(k):                               # D P_lambda, D P_lambda-bar for all 24 D: lambda' = (D10 + D11 l)/(D00 + D01 l)
    w0 = complex(*k)
    out, missing = set(), 0
    for w in (w0, np.conj(w0)):
        for D in CLIFF:
            kk = find((D[1, 0] + D[1, 1] * w) / (D[0, 0] + D[0, 1] * w))
            if kk is None:
                missing += 1
            else:
                out.add(kk)
    return out, missing


LB, size, nmiss = {}, [], 0
for k in rho:
    orb, miss = orbit(k)
    size.append(len(orb))
    nmiss += miss > 0
    LB[k] = np.inf if miss else max(1.0, max(rho[kk] for kk in orb))
sz, cnt = np.unique(size, return_counts=True)
print(f"tau={tau}: box B={B}, {len(best)} lambda listed (without 0); listed orbit sizes {dict(zip(sz.tolist(), cnt.tolist()))};"
      f" {nmiss} lambda with an orbit point beyond the list (LB > tau)")
low = sorted((LB[k], k) for k in LB if LB[k] < 1.3)
print("  lambda with LB < 1.3:", [(round(v, 4), (round(k[0], 4), round(k[1], 4))) for v, k in low])


def h2(p):
    return -p * np.log2(p) - (1 - p) * np.log2(1 - p)


def hinv(y):                                # inverse of h on [0, 1/2], rounded up (bisection hi)
    if y <= 0:
        return 0.0
    lo, hi = 0.0, 0.5
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if h2(mid) < y else (lo, mid)
    return hi


# sanity: the twelve T-type values have r = 1, the 48 values with m_1 = 2 have r <= 2
s2 = np.sqrt(2)
ttype = [z, z ** 3, z ** 5, z ** 7] + [e * (s2 + t) for e in (1, -1, 1j, -1j) for t in (1, -1)]
m1two = [3 + 2 * s2, 3 - 2 * s2, s2, 1 / s2, (2 * s2 + 1j) / 3, s2 + 1j, (s2 + 1j) / 3, (1 + 1j) * (1 + 1 / s2)]
for name, vals, cap in (("T-type", ttype, 1.0), ("m_1=2 samples", m1two, 2.0)):
    got = [max(rho[kk] for kk in orbit(find(w))[0]) for w in vals]
    print(f"  check {name}: max orbit rho* = {max(got):.4f} (must be <= {cap})", "OK" if max(got) <= cap + 1e-9 else "FAIL")

stab_budget = 5 * hinv(A)                   # 0, +-1, +-i: rate 0
keys = list(LB)
lb = np.array([LB[k] for k in keys])
lh = np.array([max(1.0, logH[k]) for k in keys])
old = stab_budget + sum(hinv(A - c * r) for r in lh)
new = stab_budget + sum(hinv(A - c * r) for r in lb)
print(f"budget with max(1, log2 H) (S42049 bound, lambda in Q(zeta_8)): {old:.5f}")
print(f"budget with the orbit L2/fidelity bound:                       {new:.5f}   (S42050 needs > {NEED:.5f})")
r0 = np.array([max(1.0, rho[k]) for k in keys])        # without the orbit step
n0 = int(np.sum(r0 < A / c))
print(f"without the orbit step: {n0} non-stabilizer lambda with max(1, rho*) < A/c, budget"
      f" {stab_budget + sum(hinv(A - c * r) for r in r0):.5f}; crude cap 5 hinv(A) + N hinv(A - c) ="
      f" {stab_budget + n0 * hinv(A - c):.5f}; with the orbit step the crude cap is"
      f" {stab_budget + int(np.sum(lb < A / c)) * hinv(A - c):.5f}")
print(f"  non-stabilizer lambda with LB < A/c = {A / c:.5f}: {int(np.sum(lb < A / c))}"
      f" (old bound: {int(np.sum(lh < A / c))}); with LB = 1: {int(np.sum(lb <= 1 + 1e-12))}")
for t in (1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, A / c):
    sel = lb <= t + 1e-12
    print(f"  LB <= {t:.4f}: {int(sel.sum()):6d} values, budget {sum(hinv(A - c * r) for r in lb[sel]):.5f}")
print("  smallest LB above 1:", np.round(np.sort(lb[lb > 1 + 1e-9])[:8], 4))
