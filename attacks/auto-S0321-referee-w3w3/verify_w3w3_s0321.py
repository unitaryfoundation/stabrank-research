#!/usr/bin/env python3
"""Independent exact check of S0321: gamma(3,3) = 3, and W_3 (x) W_3 has exactly
two three-term stabilizer decompositions.

Written 2026-12-02 for the referee of card S0321 from the definitions (S0001,
S0004, S0301) and the slice lemma S0373 (refereed); nothing under
attacks/dicke-program/ is imported or read. The stabilizer test is the one of
attacks/auto-S0332-referee-spanning-sets/verify_spanning_s0332.py (affine
support and Z_4 phase of degree at most two), refereed with S0332.

Conventions. Six qubits, basis index x = sum_j x_j 2^(j-1), so qubit 1 is bit
0. psi = W_3 (x) W_3 is the 0/1 vector with psi(x) = 1 iff |x_1 x_2 x_3| = 1
and |x_4 x_5 x_6| = 1 (nine points). The linear involution L of F_2^6,
  L(x) = (x_1, x_2, x_3 + x_1 + x_2, x_4, x_5, x_6 + x_4 + x_5),
is a permutation of the basis that sends affine subspaces to affine
subspaces and degree-two phase functions to degree-two phase functions, so
it maps the set of stabilizer states onto itself and decompositions of psi
to decompositions of phi = psi o L term by term. On the support of psi the
third and sixth bits of L(x) are 1, so phi = t (x) |1>_3 (x) |1>_6 with t the
four-qubit vector on qubits (1, 2, 4, 5)
  t(y_1, y_2, y_4, y_5) = [ (y_1, y_2) != (1, 1) ] [ (y_4, y_5) != (1, 1) ],
that is g_2 (x) g_2 with g_2 = |00> + |01> + |10>.

Steps.
 A. chi(psi) >= 3 by the projection lemma on six qubits: if psi = c_1 s_1 +
    c_2 s_2 then either both terms are basis vectors (support of psi at most
    2) or some Hermitian Pauli Q with nonzero X part stabilizes s_1 up to a
    sign eps, and then (1 - eps Q) psi / 2 = c_2 (1 - eps Q) s_2 / 2 is zero
    or a multiple of a stabilizer state (a Pauli projector of a stabilizer
    state is a stabilizer state or zero). All 8064 signed Paulis with nonzero
    X part are tested.
 B. The two block-identity decompositions of S0318,
      psi = (u(x)u + v(x)v)/2 - |111>|111>,   psi = (u(x)v + v(x)u)/2 + |111>|111>,
    with u the indicator of the odd-weight three-bit strings and v the same
    with sign (-1)^C(|x|,2), are verified exactly, their terms are shown to be
    stabilizer states, and the two term sets are shown distinct.
 C. The 36720 four-qubit stabilizer states are generated from the normal form
    (reduced echelon affine subspace, Z_4 linear and F_2 quadratic phase),
    counted, and each one is passed through the stabilizer test.
 D. chi(t) >= 3 again, by an exact residue pass: reduce every state modulo t
    at a support point of t; two states give parallel residues iff t lies in
    their span.
 E. All three-term decompositions of t: for every pivot s_1, reduce every
    state modulo span(t, s_1) exactly (Gaussian integers), group parallel
    residues, and decide each candidate triple by an exact solve over Q(i).
 F. Lift to six qubits: a three-term decomposition of phi = t (x) |11> slices
    at (y_3, y_6) = (1, 1) to a three-term decomposition of t (every slice is
    nonzero because chi(t) = 3), and by the slice lemma every other slice of a
    term is zero or a fourth root of unity times a Pauli translate of its
    (1, 1) slice, at most 65 options per term; the other slices must cancel.
    All 65^3 patterns are tested for each base decomposition. If only the
    zero pattern cancels, every six-qubit decomposition is a base
    decomposition tensored with |11>, and the count on six qubits equals the
    count on four.
 G. The base decompositions are mapped back through L and compared with the
    two forms of B as sets of rays.
Planted controls at the end of each step.
"""
import importlib.util
import itertools
import sys
import time
from fractions import Fraction
from math import gcd
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location(
    "v0332", ROOT / "attacks/auto-S0332-referee-spanning-sets/verify_spanning_s0332.py")
_v0332 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_v0332)
stabilizer_test = _v0332.stabilizer_test  # (re, im) int arrays -> (is_stab, is_real, dim)

PH = np.array([1, 1j, -1, -1j])


# ------------------------------------------------------------- basic helpers
def is_stab(vec):
    """vec: complex array with Gaussian-integer entries."""
    re = np.rint(vec.real).astype(np.int64)
    im = np.rint(vec.imag).astype(np.int64)
    assert np.allclose(vec, re + 1j * im)
    if not np.any(re) and not np.any(im):
        return False
    return stabilizer_test(re, im)[0]


def ray_key(vec):
    """Projective canonical key of a nonzero Gaussian-integer vector."""
    re = np.rint(vec.real).astype(np.int64)
    im = np.rint(vec.imag).astype(np.int64)
    nz = np.flatnonzero(re | im)
    assert len(nz)
    lr, li = int(re[nz[0]]), int(im[nz[0]])
    # multiply by the conjugate of the leading entry
    r2 = re * lr + im * li
    i2 = im * lr - re * li
    g = 0
    for a in np.concatenate([np.abs(r2), np.abs(i2)]):
        g = gcd(g, int(a))
    return (r2 // g).tobytes() + (i2 // g).tobytes()


def vec_key(vec):
    re = np.rint(vec.real).astype(np.int64)
    im = np.rint(vec.imag).astype(np.int64)
    return re.tobytes() + im.tobytes()


def bits_of(n):
    x = np.arange(1 << n)
    return (x[:, None] >> np.arange(n)) & 1


def pauli_apply(a, b, w, n):
    """(X^a Z^b w)(x) = (-1)^(b.(x xor a)) w(x xor a), without the global phase."""
    x = np.arange(1 << n)
    xa = x ^ a
    sign = 1 - 2 * (np.array([bin(b & v).count("1") & 1 for v in xa]))
    return sign * w[xa]


# ------------------------------------------------------------- the vectors
N6 = 6
B6 = bits_of(N6)
w_lo = B6[:, 0] + B6[:, 1] + B6[:, 2]
w_hi = B6[:, 3] + B6[:, 4] + B6[:, 5]
PSI = ((w_lo == 1) & (w_hi == 1)).astype(complex)


def L_perm():
    x = np.arange(1 << N6)
    b = B6
    y3 = b[:, 2] ^ b[:, 0] ^ b[:, 1]
    y6 = b[:, 5] ^ b[:, 3] ^ b[:, 4]
    return (b[:, 0] | (b[:, 1] << 1) | (y3 << 2) | (b[:, 3] << 3) | (b[:, 4] << 4) | (y6 << 5))


LP = L_perm()
assert np.array_equal(LP[LP], np.arange(64)), "L is an involution"
PHI = PSI[LP]  # phi(y) = psi(L y)

# four-qubit picture on qubits (1, 2, 4, 5); y_3 = y_6 = 1 on the support
B4 = bits_of(4)
IDX4_OF_Y = B6[:, 0] | (B6[:, 1] << 1) | (B6[:, 3] << 2) | (B6[:, 4] << 3)
SLICE11 = (B6[:, 2] == 1) & (B6[:, 5] == 1)
T4 = np.zeros(16, dtype=complex)
T4[IDX4_OF_Y[SLICE11]] = PHI[SLICE11]
assert not np.any(PHI[~SLICE11]), "phi lives on the (1,1) slice"
G2 = np.array([1, 1, 1, 0], dtype=complex)
assert np.array_equal(T4, np.kron(G2, G2)), "t = g_2 (x) g_2"


def embed6(w4):
    """Four-qubit vector on (1,2,4,5) tensored with |1>_3 |1>_6, in phi coordinates."""
    out = np.zeros(64, dtype=complex)
    out[SLICE11] = w4[IDX4_OF_Y[SLICE11]]
    return out


def to_psi_coords(v_phi):
    """A six-qubit vector S in phi coordinates becomes S o L in psi coordinates."""
    return v_phi[LP]


# ------------------------------------------------------------- step A
def step_A():
    t0 = time.time()
    assert int(np.count_nonzero(PSI)) == 9
    hits = []
    for a in range(1, 64):
        for b in range(64):
            ab = bin(a & b).count("1")
            q = PH[ab % 4] * pauli_apply(a, b, PSI, 6)  # Hermitian Pauli image
            for eps in (1, -1):
                v = PSI + eps * q
                if not np.any(v) or is_stab(v):
                    hits.append((a, b, eps))
    n_tested = 63 * 64 * 2
    ok = len(hits) == 0
    print("A. projection lemma on six qubits: %d signed Paulis with nonzero X part tested, "
          "%d project psi to zero or a stabilizer multiple -> chi(psi) >= 3: %s (%.1fs)"
          % (n_tested, len(hits), ok, time.time() - t0))
    # control: g_2 (x) |0000> has rank 2 on six qubits and must produce a hit
    g6 = np.zeros(64, dtype=complex)
    g6[[0, 1, 2]] = 1
    c_hits = 0
    for a in range(1, 64):
        for b in range(64):
            q = PH[bin(a & b).count("1") % 4] * pauli_apply(a, b, g6, 6)
            for eps in (1, -1):
                v = g6 + eps * q
                if not np.any(v) or is_stab(v):
                    c_hits += 1
    print("   control: the rank-2 vector g_2 (x) |0000> gives %d hits: %s" % (c_hits, c_hits > 0))
    return ok and c_hits > 0


# ------------------------------------------------------------- step B
def block_terms():
    B3 = bits_of(3)
    odd = (B3.sum(axis=1) % 2 == 1)
    u = odd.astype(complex)
    w3 = B3.sum(axis=1)
    v = np.where(odd, (-1.0) ** (w3 * (w3 - 1) // 2), 0.0).astype(complex)
    e111 = np.zeros(8, dtype=complex)
    e111[7] = 1
    # qubit 1 is bit 0: the low block is the first factor in index order,
    # so the vector "a on qubits 1-3 and b on qubits 4-6" is kron(b, a).
    tp = lambda a, b: np.kron(b, a)
    form1 = [(Fraction(1, 2), tp(u, u)), (Fraction(1, 2), tp(v, v)), (Fraction(-1), tp(e111, e111))]
    form2 = [(Fraction(1, 2), tp(u, v)), (Fraction(1, 2), tp(v, u)), (Fraction(1), tp(e111, e111))]
    return form1, form2


def step_B():
    form1, form2 = block_terms()
    ok = True
    for name, form in (("form 1", form1), ("form 2", form2)):
        s = sum(float(c) * vec for c, vec in form)
        exact = np.array_equal(np.rint(2 * s.real), np.rint(2 * PSI.real)) and not np.any(np.rint(s.imag))
        stabs = [is_stab(vec) for _, vec in form]
        ok &= exact and all(stabs)
        print("B. %s: identity exact %s, terms stabilizer %s, supports %s"
              % (name, exact, stabs, [int(np.count_nonzero(vec)) for _, vec in form]))
    k1 = {ray_key(vec) for _, vec in form1}
    k2 = {ray_key(vec) for _, vec in form2}
    distinct = k1 != k2
    print("   the two term sets are distinct: %s (shared rays: %d)" % (distinct, len(k1 & k2)))
    # control: flipping one sign breaks the identity
    bad = form1[0][1].copy()
    bad[np.flatnonzero(bad)[0]] *= -1
    s = 0.5 * bad + 0.5 * form1[1][1] - form1[2][1]
    print("   control: one sign flipped breaks form 1: %s" % (not np.allclose(s, PSI)))
    return ok and distinct and not np.allclose(s, PSI), form1, form2


# ------------------------------------------------------------- step C
def stabilizer_dictionary(n):
    """Every n-qubit stabilizer state once, as a Gaussian-integer vector with
    entry 1 at the offset of its support (so distinct rows are distinct rays)."""
    vecs = []
    cols = list(range(n))
    for d in range(n + 1):
        for piv in itertools.combinations(cols, d):
            free_pos = [[c for c in cols if c not in piv and c > piv[i]] for i in range(d)]
            nfree = sum(len(f) for f in free_pos)
            nonpiv = [c for c in cols if c not in piv]
            for fbits in range(1 << nfree):
                basis = []
                k = 0
                for i in range(d):
                    bv = 1 << piv[i]
                    for c in free_pos[i]:
                        if (fbits >> k) & 1:
                            bv |= 1 << c
                        k += 1
                    basis.append(bv)
                for obits in range(1 << len(nonpiv)):
                    x0 = 0
                    for j, c in enumerate(nonpiv):
                        if (obits >> j) & 1:
                            x0 |= 1 << c
                    pts = []
                    for tt in range(1 << d):
                        x = x0
                        for i in range(d):
                            if (tt >> i) & 1:
                                x ^= basis[i]
                        pts.append(x)
                    pairs = list(itertools.combinations(range(d), 2))
                    for l in itertools.product(range(4), repeat=d):
                        for qb in range(1 << len(pairs)):
                            vec = np.zeros(1 << n, dtype=complex)
                            for tt, x in enumerate(pts):
                                e = sum(l[i] for i in range(d) if (tt >> i) & 1)
                                e += 2 * sum(1 for k2, (i, j) in enumerate(pairs)
                                             if (qb >> k2) & 1 and (tt >> i) & 1 and (tt >> j) & 1)
                                vec[x] = PH[e % 4]
                            vecs.append(vec)
    return np.array(vecs)


def step_C():
    t0 = time.time()
    D = stabilizer_dictionary(4)
    n = len(D)
    expected = 1
    for j in range(1, 5):
        expected *= (2 ** j + 1)
    expected *= 2 ** 4
    keys = {vec_key(v) for v in D}
    all_stab = all(is_stab(v) for v in D)
    ok = n == expected == len(keys) and all_stab
    print("C. four-qubit dictionary: %d states (formula %d), distinct %d, all pass the stabilizer "
          "test %s (%.1fs)" % (n, expected, len(keys), all_stab, time.time() - t0))
    return ok, D


# ------------------------------------------------------------- residues
def canon_arrays(R):
    """Projective canonical form of the rows of a complex array with
    Gaussian-integer entries: multiply by the conjugate of the leading entry,
    divide by the gcd of all parts. Returns (re, im, has_nonzero)."""
    re = np.rint(R.real).astype(np.int64)
    im = np.rint(R.imag).astype(np.int64)
    nz = (re != 0) | (im != 0)
    has = nz.any(axis=1)
    lead = np.argmax(nz, axis=1)
    lr = re[np.arange(len(R)), lead]
    li = im[np.arange(len(R)), lead]
    r2 = re * lr[:, None] + im * li[:, None]
    i2 = im * lr[:, None] - re * li[:, None]
    g = np.gcd.reduce(np.concatenate([np.abs(r2), np.abs(i2)], axis=1), axis=1)
    g[g == 0] = 1
    return r2 // g[:, None], i2 // g[:, None], has


_rng = np.random.default_rng(20261202)
HV1 = _rng.integers(-(1 << 62), 1 << 62, size=16, dtype=np.int64)
HV2 = _rng.integers(-(1 << 62), 1 << 62, size=16, dtype=np.int64)


def parallel_groups(R):
    """Groups (lists of row indices, size >= 2) of mutually parallel nonzero
    rows of R. A 64-bit hash (wrapping integer dot products) selects
    candidates; equality of the canonical forms is then checked exactly."""
    r2, i2, has = canon_arrays(R)
    h = r2 @ HV1 + i2 @ HV2
    h[~has] = np.iinfo(np.int64).min
    uniq, inv, counts = np.unique(h, return_inverse=True, return_counts=True)
    groups = []
    for u in np.flatnonzero(counts >= 2):
        members = np.flatnonzero(inv == u)
        members = [int(m) for m in members if has[m]]
        if len(members) < 2:
            continue
        by_key = {}
        for m in members:
            by_key.setdefault(r2[m].tobytes() + i2[m].tobytes(), []).append(m)
        groups.extend(g for g in by_key.values() if len(g) >= 2)
    return groups, has


def step_D(D):
    t0 = time.time()
    p = int(np.flatnonzero(T4)[0])
    Dp = D - D[:, p:p + 1] * T4[None, :]  # residues modulo t at coordinate p
    groups, has = parallel_groups(Dp)
    assert bool(np.all(has)), "a state proportional to t"
    pairs = sum(len(g) * (len(g) - 1) // 2 for g in groups)
    ok = pairs == 0 and not is_stab(T4)
    print("D. residue pass modulo t: %d parallel pairs -> chi(t) >= 3: %s; t itself is not a "
          "stabilizer state: %s (%.1fs)" % (pairs, pairs == 0, not is_stab(T4), time.time() - t0))
    # control: g_2 (x) |00> has rank 2 and must give pairs
    t2 = np.kron(np.array([1, 0, 0, 0], dtype=complex), G2)
    assert not is_stab(t2)
    p2 = int(np.flatnonzero(t2)[0])
    groups2, _ = parallel_groups(D - D[:, p2:p2 + 1] * t2[None, :])
    pairs2 = sum(len(g) * (len(g) - 1) // 2 for g in groups2)
    print("   control: the rank-2 vector g_2 (x) |00> gives %d parallel pairs: %s" % (pairs2, pairs2 > 0))
    return ok and pairs2 > 0


# ------------------------------------------------------------- exact Q(i) solve
class QI:
    """Element of Q(i) as a pair of Fractions."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(s, o): return QI(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return QI(s.a - o.a, s.b - o.b)
    def __mul__(s, o): return QI(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    def __neg__(s): return QI(-s.a, -s.b)
    def inv(s):
        n = s.a * s.a + s.b * s.b
        return QI(s.a / n, -s.b / n)
    def __truediv__(s, o): return s * o.inv()
    def iszero(s): return s.a == 0 and s.b == 0
    def __eq__(s, o): return s.a == o.a and s.b == o.b
    def __repr__(s): return "%s%+si" % (s.a, s.b) if s.b else "%s" % s.a


def qi_of(z):
    return QI(int(round(z.real)), int(round(z.imag)))


def exact_solve(cols, target):
    """Solve target = sum c_j cols[j] exactly over Q(i); return list of QI or
    None if unsolvable. cols: list of complex int arrays."""
    m = len(cols)
    rows = [[qi_of(c[x]) for c in cols] + [qi_of(target[x])] for x in range(len(target))]
    piv_cols = []
    r = 0
    for col in range(m):
        sel = next((i for i in range(r, len(rows)) if not rows[i][col].iszero()), None)
        if sel is None:
            continue
        rows[r], rows[sel] = rows[sel], rows[r]
        pv = rows[r][col]
        rows[r] = [v / pv for v in rows[r]]
        for i in range(len(rows)):
            if i != r and not rows[i][col].iszero():
                f = rows[i][col]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        piv_cols.append(col)
        r += 1
    # consistency: every zero row in the coefficient block must have zero target
    for i in range(r, len(rows)):
        if not rows[i][m].iszero():
            return None
    if len(piv_cols) < m:
        return None  # dependent columns: not a decomposition with m distinct independent terms
    sol = [None] * m
    for i, col in enumerate(piv_cols):
        sol[col] = rows[i][m]
    return sol


def step_E(D):
    t0 = time.time()
    p = int(np.flatnonzero(T4)[0])
    Dp = D - D[:, p:p + 1] * T4[None, :]
    N = len(D)
    found = {}
    candidates = 0
    exact_checks = 0
    for i1 in range(N - 1):
        s1p = Dp[i1]
        nzq = np.flatnonzero((np.rint(s1p.real) != 0) | (np.rint(s1p.imag) != 0))
        q = int(nzq[0])
        sub = Dp[i1 + 1:]  # each unordered triple is examined from its smallest index
        R = s1p[q] * sub - sub[:, q:q + 1] * s1p[None, :]
        groups, has = parallel_groups(R)
        assert bool(np.all(has)), "a state in span(t, s_1): two-term decomposition"
        for g in groups:
            for j2, j3 in itertools.combinations(g, 2):
                i2, i3 = i1 + 1 + j2, i1 + 1 + j3
                candidates += 1
                A = np.stack([D[i1], D[i2], D[i3]], axis=1)
                c, res, rk, _ = np.linalg.lstsq(A, T4, rcond=None)
                if rk == 3 and np.linalg.norm(A @ c - T4) > 1e-6:
                    continue  # float screen (superset); exact decision below
                exact_checks += 1
                sol = exact_solve([D[i1], D[i2], D[i3]], T4)
                if sol is not None and all(not s.iszero() for s in sol):
                    found[frozenset((i1, i2, i3))] = ((i1, i2, i3), sol)
        if i1 % 5000 == 0:
            print("   pivot %d/%d, candidates so far %d, decompositions %d (%.0fs)"
                  % (i1, N, candidates, len(found), time.time() - t0), flush=True)
    print("E. three-term decompositions of t: %d pivots, %d candidate triples, %d exact solves, "
          "%d decompositions found (%.1fs)" % (N, candidates, exact_checks, len(found), time.time() - t0))
    for (idx, sol) in found.values():
        print("   terms %s coefficients %s supports %s" % (idx, sol, [int(np.count_nonzero(D[i])) for i in idx]))
    return found


# ------------------------------------------------------------- step F
def pauli_rays(w):
    rays = {}
    for a in range(16):
        for b in range(16):
            v = pauli_apply(a, b, w, 4)
            rays.setdefault(ray_key(v), v)
    return list(rays.values())


def step_F(D, found):
    t0 = time.time()
    ok = True
    for (idx, sol) in found.values():
        terms = [D[i] for i in idx]
        den = 1
        for s in sol:
            for f in (s.a, s.b):
                den = den * f.denominator // gcd(den, f.denominator)
        C = [complex(s.a * den, s.b * den) for s in sol]  # Gaussian integers
        opts = []
        for w in terms:
            rays = pauli_rays(w)
            o = [np.zeros(16, dtype=complex)]
            for r in rays:
                for ph in PH:
                    o.append(ph * r)
            opts.append(o)
        n_opt = [len(o) for o in opts]
        k12 = {}
        for a_i, oa in enumerate(opts[0]):
            for b_i, ob in enumerate(opts[1]):
                k12.setdefault(vec_key(C[0] * oa + C[1] * ob), []).append((a_i, b_i))
        sols = []
        for c_i, oc in enumerate(opts[2]):
            for ab in k12.get(vec_key(-C[2] * oc), []):
                sols.append(ab + (c_i,))
        nonzero = [s for s in sols if s != (0, 0, 0)]
        ok &= len(nonzero) == 0 and (0, 0, 0) in sols
        print("F. decomposition %s: options per term %s, patterns %d, cancelling patterns %d "
              "(nonzero %d) -> every lift is the tensor with |11>: %s"
              % (idx, n_opt, n_opt[0] * n_opt[1] * n_opt[2], len(sols), len(nonzero), len(nonzero) == 0))
    # control: a triple with two equal terms and opposite coefficients has nonzero cancelling patterns
    (idx, sol) = next(iter(found.values()))
    w = D[idx[0]]
    o = [np.zeros(16, dtype=complex)] + [ph * r for r in pauli_rays(w) for ph in PH]
    k = {}
    for a_i, oa in enumerate(o):
        k.setdefault(vec_key(oa), []).append(a_i)
    c_sols = sum(len(k.get(vec_key(ob), [])) for ob in o) - 1
    print("   control: terms (w, w) with coefficients (1, -1) admit %d nonzero cancelling patterns: %s"
          % (c_sols, c_sols > 0))
    print("   (%.1fs)" % (time.time() - t0))
    return ok and c_sols > 0


# ------------------------------------------------------------- step G
def step_G(D, found, form1, form2):
    sets6 = []
    for (idx, sol) in found.values():
        rays = frozenset(ray_key(to_psi_coords(embed6(D[i]))) for i in idx)
        sets6.append(rays)
    k1 = frozenset(ray_key(vec) for _, vec in form1)
    k2 = frozenset(ray_key(vec) for _, vec in form2)
    match = set(sets6) == {k1, k2}
    print("G. mapped back through L: the %d decompositions of t are exactly the two block-identity "
          "forms of S0318: %s" % (len(sets6), match))
    return match


def main():
    t_all = time.time()
    print("S0321 independent verification, %s" % time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    okA = step_A()
    okB, form1, form2 = step_B()
    okC, D = step_C()
    okD = step_D(D)
    found = step_E(D)
    okE = len(found) == 2
    okF = step_F(D, found) if found else False
    okG = step_G(D, found, form1, form2)
    verdict = okA and okB and okC and okD and okE and okF and okG
    print("summary: A %s, B %s, C %s, D %s, E %s (count %d), F %s, G %s" %
          (okA, okB, okC, okD, okE, len(found), okF, okG))
    print("VERDICT: %s (%.1fs)" % ("gamma(3,3) = 3 and W_3 (x) W_3 has exactly two three-term "
                                   "decompositions, the two forms of the block identity" if verdict
                                   else "FAILURE, see above", time.time() - t_all))
    sys.exit(0 if verdict else 1)


if __name__ == "__main__":
    main()
