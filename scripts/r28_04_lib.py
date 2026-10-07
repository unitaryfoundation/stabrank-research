"""Round 28 route 04 (referee of round 25 route 02): independent small exact toolkit.
Stabilizer states on n<=4 qubits are enumerated as unnormalised vectors (entries 0, +-1, +-i)
on affine flats with Clifford phases i^{lambda.y + 2 q(y)} in flat coordinates.
Elementary divisors of L_V/L_S(V) are the nonzero elementary divisors over R=Z[i]_(1+i)
of the matrix whose columns are the rays of V (Smith form argument, see 04-referee-r25-02.md).
"""
import itertools, math
import numpy as np

def subspaces(n, d):
    """all d-dim subspaces of F_2^n as (frozenset of elements, basis list)."""
    seen, out = set(), []
    vecs = range(1, 1 << n)
    for basis in itertools.combinations(vecs, d):
        span = {0}
        for b in basis:
            span |= {s ^ b for s in span}
        if len(span) != 1 << d:
            continue
        fs = frozenset(span)
        if fs in seen:
            continue
        seen.add(fs); out.append((fs, list(basis)))
    if d == 0:
        out = [(frozenset({0}), [])]
    return out

def flats(n):
    """all affine flats as (offset a, basis list); a = min element of the coset."""
    out = []
    for d in range(n + 1):
        for span, basis in subspaces(n, d):
            reps = set()
            for a in range(1 << n):
                coset = frozenset(a ^ s for s in span)
                m = min(coset)
                if m not in reps:
                    reps.add(m); out.append((m, basis))
    return out

I4 = [1, 1j, -1, -1j]

def stab_states(n):
    """every stabilizer state on n qubits up to global phase (value 1 at the offset point)."""
    N = 1 << n
    for a, basis in flats(n):
        d = len(basis)
        pairs = list(itertools.combinations(range(d), 2))
        for lam in itertools.product(range(4), repeat=d):
            for q in itertools.product(range(2), repeat=len(pairs)):
                vec = np.zeros(N, dtype=complex)
                for y in itertools.product(range(2), repeat=d):
                    x = a
                    for k in range(d):
                        if y[k]: x ^= basis[k]
                    ph = sum(lam[k] * y[k] for k in range(d)) + 2 * sum(q[t] * y[i] * y[j] for t, (i, j) in enumerate(pairs))
                    vec[x] = I4[ph % 4]
                yield vec

def in_span(B, w, tol=1e-8):
    """B: (N, M) complex array with independent columns; is w in the column span?"""
    c, *_ = np.linalg.lstsq(B, w, rcond=None)
    return np.linalg.norm(B @ c - w) < tol

def sigma(B, n):
    return [w for w in stab_states(n) if in_span(B, w)]

def gval(z):
    """varpi-adic valuation of a Gaussian integer given as complex with int parts (z != 0)."""
    a, b = int(round(z.real)), int(round(z.imag)); v = 0
    while (a + b) % 2 == 0:
        a, b = (a + b) // 2, (b - a) // 2; v += 1
    return v

def gdiv(z, k):
    a, b = int(round(z.real)), int(round(z.imag))
    for _ in range(k):
        a, b = (a + b) // 2, (b - a) // 2
    return complex(a, b)

def smith_exps(cols):
    """nonzero elementary-divisor exponents over R of the matrix with the given Gaussian-integer columns."""
    mat = [list(map(complex, c)) for c in zip(*cols)]  # rows
    rows, cs, exps = list(range(len(mat))), list(range(len(cols))), []
    while True:
        best = None
        for i in rows:
            for j in cs:
                z = mat[i][j]
                if z != 0 and (best is None or gval(z) < best[0]):
                    best = (gval(z), i, j)
        if best is None:
            return sorted(exps)
        bv, pi, pj = best; exps.append(bv)
        u = gdiv(mat[pi][pj], bv); rows.remove(pi); cs.remove(pj)
        for i in rows:
            a = mat[i][pj]
            if a == 0: continue
            w = gdiv(a, bv)
            mat[i] = [u * mat[i][j] - w * mat[pi][j] if j in cs else 0 for j in range(len(mat[i]))]
            g = 0
            for j in cs:
                g = math.gcd(g, abs(int(round(mat[i][j].real)))); g = math.gcd(g, abs(int(round(mat[i][j].imag))))
            while g % 2 == 0 and g > 0: g //= 2
            if g > 1: mat[i] = [z / g for z in mat[i]]

def amax(B, n, rays=None):
    rays = sigma(B, n) if rays is None else rays
    return max(smith_exps(rays)), len(rays)
