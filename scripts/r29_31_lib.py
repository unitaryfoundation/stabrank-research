"""Round 29 route 31 library: exact stabilizer tests and small decompositions of indicator pieces.
Vectors are complex numpy arrays with dyadic Gaussian entries (exact in float64)."""
import numpy as np


def vec(expo):
    """state exponent list (i^v, -1 = zero) -> complex vector."""
    e = np.array(expo)
    v = np.zeros(len(e), complex)
    nz = e >= 0
    v[nz] = 1j ** e[nz]
    return v


def flat_basis(P):
    """(x0, gens) if the point set P is an affine flat, else None."""
    P = sorted(P)
    x0 = P[0]
    gens, span = [], {0}
    for p in P:
        v = p ^ x0
        if v not in span:
            gens.append(v)
            span = span | {s ^ v for s in span}
    if len(span) != len(P) or {s ^ x0 for s in span} != set(P):
        return None
    return x0, gens


def is_stab_multiple(w, tol=1e-9):
    """True iff w != 0 is a scalar multiple of a stabilizer state (exact up to dyadic rounding)."""
    sup = [int(x) for x in np.nonzero(np.abs(w) > tol)[0]]
    if not sup:
        return False
    fb = flat_basis(sup)
    if fb is None:
        return False
    x0, gens = fb
    r = w / w[x0]
    if not np.allclose(np.abs(r[sup]), 1, atol=tol):
        return False
    f = {}
    for x in sup:
        z = r[x]
        k = int(np.argmin([abs(z - 1j ** j) for j in range(4)]))
        if abs(z - 1j ** k) > tol:
            return False
        f[x] = k
    d = len(gens)
    pt = lambda y: x0 ^ np.bitwise_xor.reduce([g for j, g in enumerate(gens) if (y >> j) & 1] + [0])
    l = [f[pt(1 << j)] for j in range(d)]
    q = {}
    for a in range(d):
        for b in range(a + 1, d):
            qq = (f[pt((1 << a) | (1 << b))] - l[a] - l[b]) % 4
            if qq not in (0, 2):
                return False
            q[(a, b)] = qq
    for y in range(1 << d):
        e = sum(l[j] for j in range(d) if (y >> j) & 1)
        e += sum(qq for (a, b), qq in q.items() if (y >> a) & 1 and (y >> b) & 1)
        if (e - f[pt(y)]) % 4:
            return False
    return True


def indicator(P, N):
    v = np.zeros(N, complex)
    v[list(P)] = 1
    return v


def flats_inside(Y, size):
    """all affine flats of the given size contained in the point set Y (small Y)."""
    Y = set(Y)
    out = set()

    def grow(F):
        if len(F) == size:
            out.add(frozenset(F)); return
        for y in Y:
            if y in F:
                continue
            d = y ^ min(F)
            G = F | {f ^ d for f in F}
            if G <= Y and frozenset(G) not in seen:
                seen.add(frozenset(G)); grow(G)
    seen = set()
    for y in Y:
        grow({y})
    return list(out)
