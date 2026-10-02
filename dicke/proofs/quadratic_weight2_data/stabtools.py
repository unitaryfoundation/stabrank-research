"""Exact helpers for decompositions of W_a (x) W_b.

Conventions. A string x in F_2^n is an integer with bit i (from the least
significant end) giving coordinate i.  For a target W_a (x) W_b built as
kron(w_a, w_b), the left side L is the high a bits (positions b .. n-1) and
the right side R is the low b bits (positions 0 .. b-1), matching
proofs/w_tensor_w_data.  Vectors are numpy arrays of Gaussian integers
(complex with integer parts) or Fractions; every decision below is exact.
"""
import itertools
from fractions import Fraction
import numpy as np

I4 = [1, 1j, -1, -1j]


def wvec(m):
    v = np.zeros(1 << m, dtype=complex)
    for i in range(m):
        v[1 << i] = 1
    return v


def target(a, b):
    """kron(w_a, w_b): left = high a bits, right = low b bits."""
    return np.kron(wvec(a), wvec(b))


def popcount(x):
    return bin(x).count("1")


def gauss_round(v):
    g = np.rint(v.real).astype(np.int64) + 1j * np.rint(v.imag).astype(np.int64)
    assert np.max(np.abs(g - v)) < 1e-6, "vector is not a Gaussian-integer vector"
    return g


def canonical(t):
    """Scale a stabilizer vector so that its first nonzero entry is 1 and
    entries are Gaussian integers; raise if impossible."""
    supp = np.flatnonzero(np.abs(t) > 1e-9)
    tc = t / t[supp[0]]
    return gauss_round(tc)


def f2_span(vectors):
    """Return the set of all F_2-combinations (as ints) of the given ints."""
    basis = []
    for v in vectors:
        w = v
        for b in basis:
            w = min(w, w ^ b)
        if w:
            basis.append(w)
    span = {0}
    for b in basis:
        span |= {s ^ b for s in span}
    return span, basis


def rref_basis(vectors):
    """Reduced basis (list of ints) of the F_2-span, pivots at highest bits."""
    basis = []
    for v in vectors:
        w = v
        for b in basis:
            if w ^ b < w:
                w ^= b
        if w:
            basis.append(w)
            basis.sort(reverse=True)
            # full reduction
            for i in range(len(basis)):
                for j in range(len(basis)):
                    if i != j and (basis[i] ^ basis[j]) < basis[i] and (basis[i] & (1 << (basis[j].bit_length() - 1))):
                        basis[i] ^= basis[j]
            basis.sort(reverse=True)
    return basis


def is_flat(points):
    """Is a set of ints an affine subspace of F_2^n?"""
    pts = list(points)
    if not pts:
        return False
    x0 = pts[0]
    span, basis = f2_span([p ^ x0 for p in pts])
    return len(span) == len(pts) and set(p ^ x0 for p in pts) == span


def stab_data(t, n):
    """Recognize a stabilizer vector: return (x0, basis, phase function on
    the flat as dict point -> exponent in Z_4) with the first support point
    normalized to phase 0, or raise ValueError."""
    g = canonical(t)
    supp = [int(x) for x in np.flatnonzero(g != 0)]
    if not is_flat(supp):
        raise ValueError("support is not a flat")
    vals = {}
    for x in supp:
        z = g[x]
        if z not in I4:
            raise ValueError("entry not a fourth root of unity")
        vals[x] = I4.index(z)
    x0 = supp[0]
    basis = rref_basis([x ^ x0 for x in supp])
    d = len(basis)
    # check quadratic: r(y) with y affine coordinates; test third differences
    # Equivalent: for all x, h, k in direction space: r(x+h+k)-r(x+h)-r(x+k)+r(x)
    # depends only on (h, k) (second difference constant in x) -- we check
    # via the standard criterion on basis: fit l_j, q_ij and verify.
    def coords(x):
        y = x ^ x0
        c = []
        for b in basis:
            hb = 1 << (b.bit_length() - 1)
            bit = 1 if (y & hb) else 0
            c.append(bit)
            if bit:
                y ^= b
        assert y == 0
        return c
    l = [vals[x0 ^ basis[j]] for j in range(d)]
    q = {}
    for i in range(d):
        for j in range(i + 1, d):
            v = vals[x0 ^ basis[i] ^ basis[j]]
            q[(i, j)] = ((v - l[i] - l[j]) // 2) % 2
            if (v - l[i] - l[j]) % 2:
                raise ValueError("phase is not quadratic")
    for x in supp:
        c = coords(x)
        r = sum(l[j] * c[j] for j in range(d)) + 2 * sum(q[(i, j)] * c[i] * c[j] for (i, j) in q)
        if r % 4 != vals[x]:
            raise ValueError("phase is not quadratic (check failed)")
    return x0, basis, vals, l, q


def dim_of(t, n):
    return len(stab_data(t, n)[1])


def slices_L(t, a, b):
    """Slices of a vector on a+b qubits along the left a qubits: dict
    x_L (int in [0,2^a)) -> vector on b qubits (only nonzero slices)."""
    out = {}
    for xl in range(1 << a):
        sl = t[xl << b:(xl + 1) << b]
        if np.any(np.abs(sl) > 1e-9):
            out[xl] = sl
    return out


def bidegree(x, a, b):
    return popcount(x >> b), popcount(x & ((1 << b) - 1))


def load_npz(path):
    z = np.load(path)
    keys = sorted(z.files, key=lambda s: int(s.split("_")[-1]))
    return [np.asarray(z[k], dtype=complex) for k in keys]


def fit_coeffs_exact(terms, psi):
    """Solve sum c_k terms_k = psi exactly over Q(i) by Gaussian elimination
    on Fractions; terms are Gaussian-integer arrays. Returns list of (re, im)
    Fractions or None."""
    r = len(terms)
    N = len(psi)
    # Build real linear system: unknowns c_k = p_k + i q_k (2r reals)
    rows = []
    rhs = []
    for x in range(N):
        if all(terms[k][x] == 0 for k in range(r)) and psi[x] == 0:
            continue
        re = []
        im = []
        for k in range(r):
            tr, ti = int(terms[k][x].real), int(terms[k][x].imag)
            re += [Fraction(tr), Fraction(-ti)]
            im += [Fraction(ti), Fraction(tr)]
        rows.append(re); rhs.append(Fraction(int(round(psi[x].real))))
        rows.append(im); rhs.append(Fraction(int(round(psi[x].imag))))
    m = len(rows)
    ncol = 2 * r
    A = [rows[i] + [rhs[i]] for i in range(m)]
    piv = []
    rr = 0
    for c in range(ncol):
        s = next((i for i in range(rr, m) if A[i][c] != 0), None)
        if s is None:
            continue
        A[rr], A[s] = A[s], A[rr]
        pv = A[rr][c]
        A[rr] = [v / pv for v in A[rr]]
        for i in range(m):
            if i != rr and A[i][c] != 0:
                f = A[i][c]
                A[i] = [u - f * v for u, v in zip(A[i], A[rr])]
        piv.append(c)
        rr += 1
        if rr == m:
            break
    for i in range(rr, m):
        if A[i][ncol] != 0:
            return None
    sol = [Fraction(0)] * ncol
    for i, c in enumerate(piv):
        sol[c] = A[i][ncol]
    return [(sol[2 * k], sol[2 * k + 1]) for k in range(r)]


def fmt_c(c):
    re, im = c
    if im == 0:
        return str(re)
    if re == 0:
        return f"{im}i"
    return f"{re}{'+' if im > 0 else '-'}{abs(im)}i"


def bits(x, n):
    return "".join("1" if (x >> (n - 1 - i)) & 1 else "0" for i in range(n))


def describe(terms, a, b, names=None):
    """Print each term's dimension, layer block, bidegrees, and its slices
    along the left side."""
    n = a + b
    psi = target(a, b)
    T = [canonical(t) for t in terms]
    co = fit_coeffs_exact(T, psi)
    assert co is not None, "no exact identity"
    for k, t in enumerate(T):
        x0, basis, vals, l, q = stab_data(t, n)
        supp = sorted(vals)
        bideg = sorted(set(bidegree(x, a, b) for x in supp))
        lay = [x for x in supp if bidegree(x, a, b) == (1, 1)]
        rows = sorted(set((x >> b).bit_length() - 1 for x in lay))
        cols = sorted(set((x & ((1 << b) - 1)).bit_length() - 1 for x in lay))
        sl = slices_L(t, a, b)
        AL = sorted(sl)
        print(f"term {k}: coeff {fmt_c(co[k])}, dim {len(basis)}, |supp| {len(supp)}, "
              f"layer {len(lay)} pts rows {rows} cols {cols}, bidegrees {bideg}")
        print(f"   L-flat A^L = {[bits(x, a) for x in AL]} (dim {len(rref_basis([x ^ AL[0] for x in AL]))})")
        for xl in AL:
            v = sl[xl]
            nz = np.flatnonzero(v != 0)
            ent = " ".join(f"{bits(int(y), b)}:{I4.index(complex(v[y])) if complex(v[y]) in I4 else v[y]}" for y in nz[:12])
            more = "" if len(nz) <= 12 else f" ... ({len(nz)} pts)"
            print(f"     slice {bits(xl, a)} (|xL|={popcount(xl)}): {ent}{more}")
    return co
