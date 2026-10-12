"""Route 41 (round 29): stabilizer-state tools for exact small-n rank computations.

States are unnormalised vectors on F_2^n with entries in {0, +-1, +-i}, stored as complex128
(all arithmetic below is on small Gaussian integers, hence exact in floating point), one
representative per ray (first nonzero entry = 1).  Index convention: x = sum_k x_k 2^k.
Phases on a k-flat a + span(B): i^(l.y) (-1)^(m.y + sum_{a<b} Q_ab y_a y_b), integer l.y.
"""
from itertools import combinations, product
from fractions import Fraction
import numpy as np


def subspaces(n, k):
    """RREF bases (lists of int bitmasks) of all k-dim subspaces of F_2^n, and pivots."""
    for piv in combinations(range(n), k):
        free = [[j for j in range(piv[i] + 1, n) if j not in piv] for i in range(k)]
        for bits in product((0, 1), repeat=sum(len(f) for f in free)):
            rows, t = [], 0
            for i in range(k):
                r = 1 << piv[i]
                for j in free[i]:
                    if bits[t]:
                        r |= 1 << j
                    t += 1
                rows.append(r)
            yield rows, piv


def stab_states(n):
    N = 1 << n
    out = []
    for k in range(n + 1):
        Ys = list(product((0, 1), repeat=k))
        Y = np.array(Ys, dtype=np.int64).reshape(len(Ys), k)
        pairs = list(combinations(range(k), 2))
        YY = (np.array([[y[a] * y[b] for a, b in pairs] for y in Ys], dtype=np.int64)
              .reshape(len(Ys), len(pairs)))
        L = np.array(list(product((0, 1), repeat=k)), dtype=np.int64).reshape(1 << k, k)
        Qs = (np.array(list(product((0, 1), repeat=len(pairs))), dtype=np.int64)
              .reshape(1 << len(pairs), len(pairs)))
        # exponent mod 4 for every (l, m, Q): shape (#l, #m, #Q, 2^k)
        e_l = L @ Y.T                     # (#l, 2^k)
        e_m = 2 * (L @ Y.T)               # m ranges over the same set
        e_q = 2 * (Qs @ YY.T)             # (#Q, 2^k)
        E = (e_l[:, None, None, :] + e_m[None, :, None, :] + e_q[None, None, :, :]) % 4
        E = E.reshape(-1, 1 << k)
        vals = np.array([1, 1j, -1, -1j])[E]
        for rows, piv in subspaces(n, k):
            nonpiv = [j for j in range(n) if j not in piv]
            for cb in product((0, 1), repeat=len(nonpiv)):
                a = sum(1 << j for j, b in zip(nonpiv, cb) if b)
                pts = []
                for y in Ys:
                    x = a
                    for i in range(k):
                        if y[i]:
                            x ^= rows[i]
                    pts.append(x)
                V = np.zeros((vals.shape[0], N), dtype=np.complex128)
                V[:, pts] = vals
                out.append(V)
    S = np.concatenate(out)
    first = S[np.arange(len(S)), np.argmax(S != 0, axis=1)]
    return S / first[:, None]


def count_states(n):
    c = 1 << n
    for k in range(1, n + 1):
        c *= (1 << k) + 1
    return c


def gauss(z):
    """complex with integral parts -> (int re, int im)."""
    return int(round(z.real)), int(round(z.imag))


def vpi_frac(re, im):
    """varpi-adic valuation of re + i im, re, im Fractions (not both 0): v_2 of the norm."""
    nrm = re * re + im * im
    num, den = nrm.numerator, nrm.denominator
    v = 0
    while num % 2 == 0:
        num //= 2; v += 1
    while den % 2 == 0:
        den //= 2; v -= 1
    return v
