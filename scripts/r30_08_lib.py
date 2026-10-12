"""r30_08_lib.py -- round 30 route 08: symmetric 0/1 targets t_S = sum_{j in S} 1_{Lambda_j}.

Conventions of r29_22_lib / r26_04_amax: point x = sum_j x_j 2^j, states are complex numpy
vectors with entries in {0, +-1, +-i}, normalised rays (first nonzero entry 1).  A decomposition
is (states, Dc, D): t = sum_j (Dc_j / D) states_j with Dc_j Gaussian integers, D a positive int.
Slices (route file Lemma 1.1): coordinate slice on the last qubit (A = S cap [0,n-1],
B = S - 1) and parity slice in the coordinates (y, p), p = x_1 + ... + x_n (E, O).
"""
import sys, os
from fractions import Fraction as Fr
from math import lcm
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_22_lib import lift, rkey, depth, span_key  # noqa: E402


def popc(n):
    return np.array([bin(x).count("1") for x in range(1 << n)])


def tvec(n, S):
    return np.isin(popc(n), sorted(S)).astype(np.complex128)


def slices(n, S):
    """the four slice sets on n-1 qubits: A, B (coordinate), E, O (parity)."""
    S = set(S)
    A = frozenset(j for j in S if j <= n - 1)
    B = frozenset(j - 1 for j in S if j >= 1)
    E = frozenset(j for j in range(n) if j + (j % 2) in S)
    O = frozenset(j for j in range(n) if j + 1 - (j % 2) in S)
    return A, B, E, O


def parity_perm(n):
    """PI[x] = new index of point x in the (y, p) coordinates."""
    h = 1 << (n - 1)
    pc = popc(n)
    x = np.arange(1 << n)
    return (x & (h - 1)) | ((pc[x] & 1) * h)


def normalise(states, Dc):
    """rescale each state to a normalised ray, adjusting the coefficient (unit factors)."""
    out_s, out_c = [], []
    for s, c in zip(states, Dc):
        k = int(np.argmax(np.abs(s) > 0.5))
        lam = s[k]
        out_s.append(s / lam)
        out_c.append(c * lam)
    return out_s, out_c


def dkey(states):
    return frozenset(rkey(s) for s in states)


def check(dec, t):
    states, Dc, D = dec
    tot = sum(c * s for c, s in zip(Dc, states))
    assert np.array_equal(np.rint(tot.real) + 1j * np.rint(tot.imag), D * t), "bad decomposition"


def from_fractions(states, coeffs):
    """coeffs: list of (Fraction re, Fraction im) -> (states, Dc, D)."""
    D = 1
    for a, b in coeffs:
        D = lcm(D, a.denominator, b.denominator)
    Dc = [complex(int(a * D), int(b * D)) for a, b in coeffs]
    return (list(states), Dc, D)


def xflip(dec, n):
    """X^{(x)n} image: t_S -> t_{n-S}."""
    states, Dc, D = dec
    m = (1 << n) - 1
    idx = np.arange(1 << n) ^ m
    s2, c2 = normalise([s[idx] for s in states], Dc)
    return (s2, c2, D)


def to_coords(dec, perm):
    """apply the index permutation new[perm[x]] = old[x] to every state (Clifford)."""
    states, Dc, D = dec
    out = []
    for s in states:
        v = np.zeros_like(s)
        v[perm] = s
        out.append(v)
    s2, c2 = normalise(out, Dc)
    return (s2, c2, D)
