"""r30_18_lib.py -- round 30 route 18: block compositions F o g and small-n exact tools.

Conventions of r29_22_lib / r30_08_lib: point x = sum_j x_j 2^j; block j of F o g is qubits
[j m, (j+1) m); states are complex numpy vectors with entries in {0, +-1, +-i}, normalised rays.
A decomposition is (states, Dc, D): t = sum_j (Dc_j / D) states_j.
AGL(n,2) (n <= 4) acts on vectors by point permutations p: (p.v)[p[x]] = v[x].
"""
import itertools
import numpy as np


def comp(Ftab, k, gtab, m):
    """F o g on k*m qubits; Ftab[z] for z = sum z_j 2^j, gtab[y] for y in F_2^m."""
    N = 1 << (k * m)
    x = np.arange(N)
    z = np.zeros(N, np.int64)
    for j in range(k):
        z |= np.asarray(gtab)[(x >> (j * m)) & ((1 << m) - 1)] << j
    return np.asarray(Ftab)[z].astype(np.complex128)


def tab(f, k):
    """truth table of a python predicate on k bits (tuple of bits, LSB = input 0)."""
    return np.array([int(f(tuple((z >> j) & 1 for j in range(k)))) for z in range(1 << k)])


def gl(n):
    """all invertible n x n matrices over F_2 as tuples of column bitmasks."""
    out = []
    def rec(cols, span):
        if len(cols) == n:
            out.append(tuple(cols))
            return
        for c in range(1, 1 << n):
            if c not in span:
                rec(cols + [c], span | {s ^ c for s in span})
    rec([], {0})
    return out


def agl_perms(n):
    """array (|AGL(n,2)|, 2^n): perm[g, x] = A x + b."""
    N = 1 << n
    x = np.arange(N)
    rows = []
    for cols in gl(n):
        ax = np.zeros(N, np.int64)
        for j, c in enumerate(cols):
            ax ^= ((x >> j) & 1) * c
        for b in range(N):
            rows.append(ax ^ b)
    return np.array(rows, np.int64)


_AGL = {}


def agl(n):
    if n not in _AGL:
        _AGL[n] = agl_perms(n)
    return _AGL[n]


def act(perm, v):
    out = np.zeros_like(v)
    out[perm] = v
    return out


def canon(v, n):
    """(canonical integer key, perm p with p.v = canonical) under AGL(n,2), v with small
    nonnegative integer entries (0/1 targets)."""
    P = agl(n)
    N = 1 << n
    inv = np.argsort(P, axis=1)            # inv[g, y] = x with P[g, x] = y
    vals = np.rint(v.real).astype(np.int64)[inv]       # (G, N): image vectors
    w = (vals * (3 ** np.arange(N))[None, :]).sum(axis=1)
    g = int(np.argmin(w))
    return int(w[g]), P[g]


def stabilizer_group(v, n):
    """point perms of AGL(n,2) fixing the vector v."""
    P = agl(n)
    inv = np.argsort(P, axis=1)
    ok = np.all(v[inv] == v[None, :], axis=1)
    return P[ok]


def normalise(states, Dc):
    out_s, out_c = [], []
    for s, c in zip(states, Dc):
        k = int(np.argmax(np.abs(s) > 0.5))
        lam = s[k]
        out_s.append(s / lam)
        out_c.append(c * lam)
    return out_s, out_c


def move_dec(dec, perm):
    """image of a decomposition under the point permutation perm."""
    states, Dc, D = dec
    s2, c2 = normalise([act(perm, s) for s in states], Dc)
    return (s2, c2, D)


def check(dec, t):
    states, Dc, D = dec
    tot = sum(c * s for c, s in zip(Dc, states))
    return bool(np.array_equal(np.rint(tot.real) + 1j * np.rint(tot.imag), D * t))
