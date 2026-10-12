"""r30_13_lib.py -- round 30 route 13 (referee of route 08): independent library.
Written from scratch (no r29_*/r30_08_* imports).  Points x = sum_j x_j 2^j.  States are
complex128 vectors with entries in {0,+-1,+-i}, rays normalised so the first nonzero entry is 1.
Stabilizer states: support an affine flat x0+<g_1..g_d>, phase i^{a.y}(-1)^{y^T Q y}
(a in Z_4^d, Q strictly upper triangular), which is every stabilizer state exactly once per ray.
Decomposition: (states list, Dc list of Gaussian integers as complex, D int): D t = sum Dc_j s_j.
"""
import itertools
from fractions import Fraction as Fr
from math import lcm
import numpy as np


def popc(n):
    return np.array([bin(x).count("1") for x in range(1 << n)])


def tvec(n, S):
    return np.isin(popc(n), sorted(S)).astype(np.complex128)


def subspaces(n):
    """all linear subspaces of F_2^n as (sorted tuple of elements, basis list)."""
    seen = {}
    for d in range(n + 1):
        for gens in itertools.combinations(range(1, 1 << n), d):
            span = {0}
            ok = True
            for g in gens:
                if g in span:
                    ok = False
                    break
                span |= {s ^ g for s in span}
            if ok:
                seen.setdefault(tuple(sorted(span)), list(gens))
    return seen


def all_rays(n):
    """every stabilizer ray on n qubits, normalised, as an array (count, 2^n)."""
    N = 1 << n
    out = []
    for elems, gens in subspaces(n).items():
        d = len(gens)
        cosets = {tuple(sorted(x ^ e for e in elems)) for x in range(N)}
        ys = np.array(list(itertools.product((0, 1), repeat=d)), dtype=int).reshape(2 ** d, d)
        pairs = [(j, k) for j in range(d) for k in range(j + 1, d)]
        quad = np.array([[y[j] * y[k] for j, k in pairs] for y in ys], dtype=int).reshape(len(ys), len(pairs))
        for cos in cosets:
            x0 = cos[0]
            pts = []
            for y in ys:
                p = x0
                for g, b in zip(gens, y):
                    if b:
                        p ^= g
                pts.append(p)
            for a in itertools.product(range(4), repeat=d):
                lin = ys @ np.array(a, dtype=int) if d else np.zeros(len(ys), int)
                for Q in itertools.product((0, 1), repeat=len(pairs)):
                    qv = quad @ np.array(Q, dtype=int) if pairs else np.zeros(len(ys), int)
                    v = np.zeros(N, np.complex128)
                    v[pts] = (1j) ** ((lin + 2 * qv) % 4)
                    out.append(v)
    R = np.array(out)
    return R


def rkey(s):
    """exact byte key of a ray (entries small Gaussian integers after normalisation)."""
    k = int(np.argmax(np.abs(s) > 0.5))
    v = s / s[k]
    return (np.rint(v.real).astype(np.int8).tobytes() + np.rint(v.imag).astype(np.int8).tobytes())


def normalise(s):
    k = int(np.argmax(np.abs(s) > 0.5))
    return s[k], s / s[k]


def gval(z):
    """valuation at varpi = 1+i of a nonzero Gaussian integer z (complex with int parts)."""
    a, b = int(round(z.real)), int(round(z.imag))
    assert (a, b) != (0, 0)
    v = 0
    while (a + b) % 2 == 0:
        a, b = (a + b) // 2, (b - a) // 2
        v += 1
    return v


def pdepth(dec):
    """presented depth max(0, -min_j v(Dc_j/D)) = e(B,t) for the basis B of the decomposition."""
    st, Dc, D = dec
    vD = gval(complex(D, 0))
    return max(0, max(vD - gval(c) for c in Dc))


def solve(states, t, maxden=1 << 12):
    """exact coefficients of t in span(states) or None; independence required.
    Float least squares, rationalised, then verified exactly (integers < 2^53)."""
    A = np.array(states).T
    if np.linalg.matrix_rank(A, tol=1e-8) < len(states):
        return None
    c, *_ = np.linalg.lstsq(A, t, rcond=None)
    if np.linalg.norm(A @ c - t) > 1e-7:
        return None
    fr = [(Fr(z.real).limit_denominator(maxden), Fr(z.imag).limit_denominator(maxden)) for z in c]
    D = 1
    for a, b in fr:
        D = lcm(D, a.denominator, b.denominator)
    Dc = [complex(int(a * D), int(b * D)) for a, b in fr]
    tot = sum(cc * s for cc, s in zip(Dc, states))
    assert np.array_equal(tot, D * t), "rationalisation failed"
    return Dc, D


def make_dec(states, t):
    """normalised exact decomposition with all coefficients nonzero, or None."""
    st = [normalise(s)[1] for s in states]
    r = solve(st, t)
    if r is None or any(c == 0 for c in r[0]):
        return None
    return (st, r[0], r[1])


def check(dec, t):
    st, Dc, D = dec
    tot = sum(c * s for c, s in zip(Dc, st))
    assert np.array_equal(tot, D * t), "bad decomposition"
    assert all(np.max(np.abs(np.abs(s[np.abs(s) > 0.5]) - 1)) < 1e-12 for s in st)


def dkey(dec):
    return frozenset(rkey(s) for s in dec[0])


def pauli_orbit(u):
    """{mu X^alpha Z^z u} as a deduplicated array (unnormalised, entries units or 0)."""
    N = len(u)
    x = np.arange(N)
    pc = popc(int(np.log2(N)))
    U = u[x[:, None] ^ x[None, :]]                       # U[al, x] = u(x + al)
    H = 1 - 2 * (pc[x[:, None] & x[None, :]] & 1)        # H[z, x] = (-1)^{z.x}
    M = (U[:, None, :] * H[None, :, :]).reshape(N * N, N)
    M = np.concatenate([M * m for m in (1, 1j, -1, -1j)])
    enc = np.concatenate([np.rint(M.real), np.rint(M.imag)], axis=1).astype(np.int8)
    _, idx = np.unique(enc, axis=0, return_index=True)
    return M[np.sort(idx)]


def span_key(states):
    Q, _ = np.linalg.qr(np.array(states).T)
    P = Q @ Q.conj().T
    sc = 3 * 2 ** 20          # rationals with odd or dyadic denominators never land on .5
    return (np.rint(P.real * sc).astype(np.int64).tobytes()
            + np.rint(P.imag * sc).astype(np.int64).tobytes())


def is_symmetric(s, n):
    """invariant under the transposition (0 1) and the n-cycle of the qubits."""
    x = np.arange(1 << n)
    b = [(x >> j) & 1 for j in range(n)]
    sw = sum(b[{0: 1, 1: 0}.get(j, j)] << j for j in range(n))
    cyc = sum(b[(j + 1) % n] << j for j in range(n))
    return np.array_equal(s[sw], s) and np.array_equal(s[cyc], s)


def summary(decs, t):
    """(n decs, n spans, e_min, e_max over spans, sorted multiset of (|Sigma|, e^min(V,t)),
    all terms symmetric?) from a complete list; e^min(V,t) = min presented depth in the span."""
    sp = {}
    for d in decs:
        k = span_key(d[0])
        e = pdepth(d)
        rays = {rkey(s) for s in d[0]}
        if k in sp:
            sp[k] = (min(sp[k][0], e), sp[k][1] | rays)
        else:
            sp[k] = (e, rays)
    es = [v[0] for v in sp.values()]
    prof = sorted((len(v[1]), v[0]) for v in sp.values())
    return len(decs), len(sp), min(es), max(es), prof
