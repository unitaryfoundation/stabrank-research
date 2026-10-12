"""r30_18_wit.py -- explicit upper-bound decompositions (witnesses) for block compositions.

A structured target is (Ftab, gs): F on k inputs, gs[j] = truth table of the block function on
m_j qubits (block j on the next m_j qubits).  Witness: per block a basis (B0, B1) of
span(G0, G1) from BASES, F o g = sum_w C(w) (x)_j B_{w_j}, each product expanded through the
tensor product of decompositions of the B's.  Every witness is verified exactly by the caller.
"""
import itertools
from math import lcm
import numpy as np
from r30_18_lib import normalise

# (B0, B1, M) with G_z = M[z][0] B0 + M[z][1] B1 ; names: one, g, gc = 1 - g, h = 1 - 2g
BASES = [("one", "g", ((1, -1), (0, 1))), ("one", "gc", ((0, 1), (1, -1))),
         ("gc", "g", ((1, 0), (0, 1))), ("one", "h", ((0.5, 0.5), (0.5, -0.5)))]


def vec_of(name, g):
    g = np.asarray(g, dtype=np.complex128)
    return {"one": np.ones_like(g), "g": g, "gc": 1 - g, "h": 1 - 2 * g}[name]


def tensor(d1, d2):
    """decomposition of v1 (x) v2 (v2 on the higher qubits) from decompositions of each."""
    s1, c1, D1 = d1
    s2, c2, D2 = d2
    S = [np.kron(b, a) for a in s1 for b in s2]
    C = [x * y for x in c1 for y in c2]
    return (S, C, D1 * D2)


def combine(parts):
    """sum_i q_i dec_i with q_i rationals given as (num, den) -> one decomposition."""
    D = 1
    for (num, den), (_, _, Di) in parts:
        D = lcm(D, den * Di)
    S, C = [], []
    for (num, den), (Si, Ci, Di) in parts:
        f = D // (den * Di)
        S += list(Si)
        C += [c * num * f for c in Ci]
    return (S, C, D)


def witnesses(Ftab, gs, declist):
    """yield (nterms, dec) over all per-block basis choices; declist(v, m) -> decomposition of
    the vector v on m qubits (an optimal one).  Coefficients C(w) are multiples of 1/2^k."""
    k = len(gs)
    for choice in itertools.product(range(len(BASES)), repeat=k):
        total, parts = 0, []
        for w in itertools.product((0, 1), repeat=k):
            cw = 0.0
            for z in range(1 << k):
                if Ftab[z]:
                    p = 1.0
                    for j in range(k):
                        p *= BASES[choice[j]][2][(z >> j) & 1][w[j]]
                    cw += p
            if abs(cw) < 1e-12:
                continue
            dec = ([np.ones(1, np.complex128)], [complex(1)], 1)
            for j in range(k):
                name = BASES[choice[j]][w[j]]
                m = int(np.log2(len(gs[j])))
                dec = tensor(dec, declist(vec_of(name, gs[j]), m))
            num = int(round(cw * (1 << k)))
            parts.append(((num, 1 << k), dec))
        if parts:
            dec = combine(parts)
            yield len(dec[0]), dec
