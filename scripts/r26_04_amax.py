#!/usr/bin/env python3
"""Round 26 route 04: exact computation of Sigma(V) and a_max(V) for stabilizer spans.

Conventions (ledger S0100): R = Z[i] localised at varpi = 1+i, v = v_varpi (v(2) = 2).
A stabilizer state is unnormalised, s = tau * 1_A, encoded as an int array of length 2^n with
entry -1 off the support and entry k in {0,1,2,3} meaning value i^k on the support.

Sigma(V): every element of V = span(s_1..s_M) is a function of the signature
sigma(x) = (s_1(x),...,s_M(x)); group points into atoms (distinct exact signatures), N = K x M
atom-value matrix.  A stabilizer state u in V, scaled so that its first nonzero value on a fixed
set of M pivot atoms (rows where N is nonsingular) is 1, has all values in {0} u mu_4.  So we
enumerate all (5^M - 1)/4 normalised pivot patterns g_piv, compute g = N N_piv^{-1} g_piv EXACTLY
(integer arithmetic after clearing the common denominator), keep those with all entries in
{0} u mu_4, and test that the support is an affine flat and the phase a Clifford phase.
This is complete (every stabilizer ray of V is found exactly once).

a_max: L_V = saturation of L_S in R^K (atom coordinates), so the elementary divisors of
L_V / L_S are the nonzero elementary divisors of the generator matrix G (K x |Sigma|) over the
DVR R; computed by exact elimination over Z[i] with pivots of minimal varpi-valuation (odd
Gaussian integers are units of R).  All arithmetic is exact (Python ints / Fractions); numpy is
used only for exact int64 matrix products, with an explicit overflow guard.
"""
import itertools
import math
from fractions import Fraction
import numpy as np

I4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # i^k as (re, im)


# ---------------------------------------------------------------- Gaussian integer helpers
def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def v2int(a):
    if a == 0:
        return 10 ** 9
    return (a & -a).bit_length() - 1


def gval(a):
    """varpi-adic valuation of a Gaussian integer (re, im)."""
    x, y = a
    if x == 0 and y == 0:
        return 10 ** 9
    m = min(v2int(x), v2int(y))
    x >>= m
    y >>= m
    return 2 * m + (1 if (x & 1) and (y & 1) else 0)


def gdiv_varpi(a, k):
    """exact division of a Gaussian integer by varpi^k (requires v(a) >= k)."""
    x, y = a
    for _ in range(k):
        s, d = x + y, y - x
        assert s % 2 == 0 and d % 2 == 0
        x, y = s // 2, d // 2
    return (x, y)


# ---------------------------------------------------------------- Smith exponents over R
def smith_exponents(cols):
    """cols: list of column vectors (lists of Gaussian ints (re,im)), all of length K.
    Returns the sorted list of varpi-exponents of the nonzero elementary divisors over R."""
    if not cols:
        return []
    K = len(cols[0])
    # store as rows of the K x C matrix
    C = len(cols)
    mat = [[cols[j][i] for j in range(C)] for i in range(K)]
    exps = []
    rows = list(range(K))
    colset = list(range(C))
    while True:
        best = None
        bv = 10 ** 9
        for i in rows:
            r = mat[i]
            for j in colset:
                e = r[j]
                if e[0] or e[1]:
                    vv = gval(e)
                    if vv < bv:
                        bv, best = vv, (i, j)
                        if vv == 0:
                            break
            if bv == 0:
                break
        if best is None:
            break
        pi, pj = best
        p = mat[pi][pj]
        u = gdiv_varpi(p, bv)
        exps.append(bv)
        rows.remove(pi)
        colset.remove(pj)
        prow = mat[pi]
        for i in rows:
            a = mat[i][pj]
            if a[0] == 0 and a[1] == 0:
                continue
            w = gdiv_varpi(a, bv)
            r = mat[i]
            newr = list(r)
            for j in colset:
                newr[j] = gsub(gmul(u, r[j]), gmul(w, prow[j]))
            newr[pj] = (0, 0)
            # remove common powers of 2 / content to limit growth (unit rescaling only by odd ints)
            g = 0
            for j in colset:
                g = math.gcd(g, abs(newr[j][0]))
                g = math.gcd(g, abs(newr[j][1]))
            if g > 1:
                while g % 2 == 0:
                    g //= 2
                if g > 1:
                    newr = [(e[0] // g, e[1] // g) for e in newr]
            mat[i] = newr
    return sorted(exps)


# ---------------------------------------------------------------- Gaussian rationals
class GQ:
    __slots__ = ("re", "im")

    def __init__(self, re, im=0):
        self.re = Fraction(re)
        self.im = Fraction(im)

    def __add__(s, o):
        return GQ(s.re + o.re, s.im + o.im)

    def __sub__(s, o):
        return GQ(s.re - o.re, s.im - o.im)

    def __mul__(s, o):
        return GQ(s.re * o.re - s.im * o.im, s.re * o.im + s.im * o.re)

    def inv(s):
        d = s.re * s.re + s.im * s.im
        return GQ(s.re / d, -s.im / d)

    def iszero(s):
        return s.re == 0 and s.im == 0


def gq_inverse(A):
    """exact inverse of a square matrix of GQ (raises if singular)."""
    n = len(A)
    M = [list(r) + [GQ(1 if i == j else 0) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        piv = next((r for r in range(c, n) if not M[r][c].iszero()), None)
        if piv is None:
            raise ValueError("singular")
        M[c], M[piv] = M[piv], M[c]
        iv = M[c][c].inv()
        M[c] = [e * iv for e in M[c]]
        for r in range(n):
            if r != c and not M[r][c].iszero():
                f = M[r][c]
                M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return [r[n:] for r in M]


def pick_pivot_rows(N):
    """greedy choice of M rows of the K x M matrix N (GQ entries) that are independent."""
    K, M = len(N), len(N[0])
    chosen, basis = [], []  # basis: reduced rows with pivot columns
    for i in range(K):
        r = list(N[i])
        for (pc, br) in basis:
            if not r[pc].iszero():
                f = r[pc]
                r = [a - f * b for a, b in zip(r, br)]
        pc = next((j for j in range(M) if not r[j].iszero()), None)
        if pc is None:
            continue
        iv = r[pc].inv()
        r = [e * iv for e in r]
        # keep basis rows reduced at the new pivot
        basis = [(q, [a - b[pc] * c for a, c in zip(b, r)]) if not b[pc].iszero() else (q, b)
                 for (q, b) in basis]
        basis.append((pc, r))
        chosen.append(i)
        if len(chosen) == M:
            break
    return chosen


# ---------------------------------------------------------------- stabilizer-state test
def is_stabilizer(support, zval):
    """support: list of points (ints), zval: dict point -> exponent in Z4.
    True iff support is an affine flat and x -> i^{zval[x]} is a Clifford phase on it."""
    S = len(support)
    if S == 0 or S & (S - 1):
        return False
    x0 = support[0]
    # F2 basis of the difference set (xor basis keyed by leading bit)
    lead = {}
    for x in support:
        d = x ^ x0
        while d:
            hb = d.bit_length() - 1
            if hb in lead:
                d ^= lead[hb]
            else:
                lead[hb] = d
                break
    basis = list(lead.values())
    k = len(basis)
    if (1 << k) != S:
        return False
    sset = set(support)
    # choose basis vectors (any basis of the direction space works)
    z0 = zval[x0]

    def pt(y):
        x = x0
        for j in range(k):
            if (y >> j) & 1:
                x ^= basis[j]
        return x

    for y in range(1 << k):
        if pt(y) not in sset:
            return False
    a = [(zval[pt(1 << j)] - z0) % 4 for j in range(k)]
    B = {}
    for j in range(k):
        for l in range(j + 1, k):
            bjl = (zval[pt((1 << j) | (1 << l))] - z0 - a[j] - a[l]) % 4
            if bjl % 2:
                return False
            B[(j, l)] = bjl
    for y in range(1 << k):
        bits = [j for j in range(k) if (y >> j) & 1]
        pred = sum(a[j] for j in bits) + sum(B[(j, l)] for j, l in itertools.combinations(bits, 2))
        if (zval[pt(y)] - z0 - pred) % 4:
            return False
    return True


# ---------------------------------------------------------------- the main routine
def atoms_of(states):
    """states: list of int arrays (len 2^n), entries -1 or 0..3.
    returns (atom_of_point, list of signatures) using exact signatures."""
    sigs = {}
    atom = []
    npts = len(states[0])
    for x in range(npts):
        sg = tuple(int(s[x]) for s in states)
        if sg not in sigs:
            sigs[sg] = len(sigs)
        atom.append(sigs[sg])
    siglist = [None] * len(sigs)
    for sg, k in sigs.items():
        siglist[k] = sg
    return atom, siglist


def val_of(e):
    return GQ(0) if e < 0 else GQ(*I4[e])


def sigma_and_amax(states, verbose=False, return_sigma=False):
    """Compute Sigma(V) (list of patterns on atoms) and the elementary-divisor exponents of
    L_V/L_S(V).  Returns dict."""
    M = len(states)
    atom, siglist = atoms_of(states)
    K = len(siglist)
    N = [[val_of(sg[l]) for l in range(M)] for sg in siglist]
    piv = pick_pivot_rows(N)
    if len(piv) < M:
        raise ValueError("states are linearly dependent")
    Np = [N[i] for i in piv]
    Npi = gq_inverse(Np)
    # T = N * Npi  (K x M)
    T = [[GQ(0) for _ in range(M)] for _ in range(K)]
    for i in range(K):
        for j in range(M):
            acc = GQ(0)
            for l in range(M):
                if not N[i][l].iszero() and not Npi[l][j].iszero():
                    acc = acc + N[i][l] * Npi[l][j]
            T[i][j] = acc
    D = 1
    for row in T:
        for e in row:
            D = D * e.re.denominator // math.gcd(D, e.re.denominator)
            D = D * e.im.denominator // math.gcd(D, e.im.denominator)
    TR = np.array([[int(e.re * D) for e in row] for row in T], dtype=np.int64)
    TI = np.array([[int(e.im * D) for e in row] for row in T], dtype=np.int64)
    assert np.abs(TR).max() * M < 2 ** 60 and np.abs(TI).max() * M < 2 ** 60
    # all normalised pivot patterns
    vals = [(0, 0), (1, 0), (0, 1), (-1, 0), (0, -1)]
    pats = []
    for first in range(M):
        # positions < first are 0, position first is 1, later positions arbitrary
        for rest in itertools.product(range(5), repeat=M - first - 1):
            pats.append([0] * first + [1] + list(rest))
    P = np.array(pats, dtype=np.int64)  # codes 0..4
    vr = np.array([v[0] for v in vals], dtype=np.int64)[P]
    vi = np.array([v[1] for v in vals], dtype=np.int64)[P]
    found = []
    chunk = 20000
    allowed = {(0, 0), (D, 0), (0, D), (-D, 0), (0, -D)}
    for c0 in range(0, len(P), chunk):
        R_ = vr[c0:c0 + chunk].T
        I_ = vi[c0:c0 + chunk].T
        GR = TR @ R_ - TI @ I_
        GI = TR @ I_ + TI @ R_
        # entry in {0, +-D, +-iD}
        ok = ((GR == 0) & ((GI == 0) | (np.abs(GI) == D))) | ((GI == 0) & (np.abs(GR) == D))
        good = np.nonzero(ok.all(axis=0))[0]
        for g in good:
            col = [(int(GR[i, g]) // D, int(GI[i, g]) // D) for i in range(K)]
            found.append(col)
    # stabilizer test on the actual points
    code = {(1, 0): 0, (0, 1): 1, (-1, 0): 2, (0, -1): 3}
    sigma = []
    for col in found:
        support = [x for x in range(len(atom)) if col[atom[x]] != (0, 0)]
        zval = {x: code[col[atom[x]]] for x in support}
        if is_stabilizer(support, zval):
            sigma.append(col)
    exps = smith_exponents(sigma)
    out = dict(M=M, K=K, nsigma=len(sigma), exps=exps,
               amax=(max(exps) if len(exps) == M else None), D=D)
    if len(exps) != M:
        out["error"] = "L_S has rank %d < M" % len(exps)
    # exponents relative to the given basis (L_V / L_B)
    basis_cols = [[(I4[sg[l]] if sg[l] >= 0 else (0, 0)) for sg in siglist] for l in range(M)]
    out["exps_B"] = smith_exponents(basis_cols)
    if return_sigma:
        out["sigma"] = sigma
        out["atom"] = atom
    return out


# ---------------------------------------------------------------- state constructors
def popcount(x):
    return bin(x).count("1")


def make_state(n, support_pred, phase_fn):
    """support_pred(x) -> bool, phase_fn(x) -> exponent in Z4 (int)."""
    return np.array([(phase_fn(x) % 4) if support_pred(x) else -1 for x in range(1 << n)],
                    dtype=np.int64)


def bit(x, j):
    return (x >> j) & 1


def tensor(s, t, nt):
    """tensor product s (x) t, t on nt qubits (low bits), s on high bits."""
    out = np.empty(len(s) * len(t), dtype=np.int64)
    for a in range(len(s)):
        for b in range(len(t)):
            out[(a << nt) | b] = -1 if (s[a] < 0 or t[b] < 0) else (s[a] + t[b]) % 4
    return out


def e2(x):
    w = popcount(x)
    return (w * (w - 1) // 2) % 2


if __name__ == "__main__":
    # self-tests against ledger facts
    n = 2
    V1 = [make_state(2, lambda x: True, lambda x: 0),
          make_state(2, lambda x: True, lambda x: bit(x, 0) + 2 * bit(x, 1))]
    print("V1 (S0105):", {k: v for k, v in sigma_and_amax(V1).items()})
    for n0 in (4, 5):
        V2 = [make_state(n0, lambda x: popcount(x) % 2 == 1, lambda x: 0),
              make_state(n0, lambda x: popcount(x) % 2 == 1, lambda x: 2 * e2(x))]
        print("sieve pair n0=%d (S0110/S0125):" % n0, sigma_and_amax(V2))
    for n in (4, 5):
        mod4 = [make_state(n, lambda x: True, lambda x, j=j: j * popcount(x)) for j in range(4)]
        print("mod-4 sieve span n=%d (S0242):" % n, sigma_and_amax(mod4))
