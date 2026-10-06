"""AllDec(phi, k) by slice recursion: every decomposition of an n-qubit vector phi (n <= 6)
into k linearly independent stabilizer rays with nonzero coefficients, optimal or not, for
k <= 5, obtained by slicing along the top qubit and recursing on the base slice.

Setting. phi = |0> phi_0 + |1> phi_1 along the top qubit; a decomposition phi = sum_j c_j s_j
(s_j independent stabilizer states, c_j != 0) has s_j = |0> u_j + |1> v_j with u_j zero or a
stabilizer ray and, when u_j != 0, v_j in {0} u {mu P u_j} (Note 5, Lemma 4, items 2 and 3);
when u_j = 0, v_j is any stabilizer ray (an invisible term). Let U be the multiset of the
nonzero base slices, m = |U|, V = span U, rho = dim V. Then phi_0 = sum c_j u_j lies in V,
the coefficient vector of the visible terms lies in an affine space of dimension f = m - rho,
and the invisible terms satisfy sum_{inv} c_j v_j = phi_1 - sum_{vis} c_j v_j.

Reduction of repeats (lift-difference lemma). If two visible terms have the same base ray u,
with lifts v, v', then s' - s = |1> (x) (v' - v) and v' - v is zero or a stabilizer ray: for
v = mu P u, v' = mu' P' u one has v' - v = mu P (R - 1) u with R a phased Pauli, and (R - 1) u
is 0, a multiple of u, -2 Pi^{-+}_Q u (R = +-Q Hermitian), or the Clifford image -(1 -+ iQ) u
(R = +-iQ); the cases v = 0 or v' = 0 are immediate. Hence merging all copies of a repeated
base ray into one visible term and the lift differences into invisible terms maps every
decomposition to one with a repeat-free base multiset and k' <= k terms (k' < k exactly when
the merged coefficient of some ray vanishes, in which case that ray disappears). The inverse
operations are
  U1: an invisible term c_d d and a visible ray u with lift v_u are replaced by the two terms
      (mu_u - c) s_u, c s_u' with s_u' = |0> u + |1> v', v' - v_u = kappa d, c = c_d / kappa,
      mu_u - c != 0;
  U2: an invisible term c_d d is replaced by -c s_1 + c s_2 with s_i = |0> e + |1> v_i, e any
      ray on n - 1 qubits, v_2 - v_1 = kappa d, c = c_d / kappa (k grows by one).
So AllDec(phi, k) = U1*( Enum(phi, k) u U2(AllDec(phi, k - 1)) ), where Enum(phi, k) lists the
decompositions with a repeat-free base multiset and U1* is the closure under U1.

Enum(phi, k). A repeat-free base multiset is U = U_0 u E u W with U_0 in AllDec(phi_0, rho')
(an independent set with phi_0 = sum d_u u, all d_u != 0; by the exchange argument every U
contains such a subset), E a set of rays independent modulo span U_0 (new directions), and W
a set of further rays in span(U_0 u E), all distinct and distinct from U_0 u E. Every new
direction must be dependent on the rest of U (else its coefficient vanishes), so |E| >= 1
forces |W| >= 1; the coefficient family of U is computed exactly and configurations on which
some coefficient vanishes identically are discarded. With f = |W| free parameters and
j = k - m invisible terms, the slice equation is handled by: a meet in the middle on exact
Gaussian-integer keys (f = 0, j = 0); the residual R = phi_1 - sum c_u v_u must be a ray /
have a two-term / three-term decomposition (f = 0, j = 1, 2, 3); the proportionality
u = alpha d (f = 1, j = 0) and the exact solve of the lifted system (f >= 2, j = 0); the
one-parameter lemma, Note 6e, Lemma 7 (f = 1, j = 1); its two-parameter form (f = 2, j = 1,
primitive P2); and the one-parameter rank-2 case (f = 1, j = 2, primitive P1), in which the
two-term lemma (Note 6e, Lemma 6) pins the parameter through Lemma 7 at some projection.
The new directions E are enumerated through the projective classes of the dictionary modulo
span U_0 (two rays are in the same class iff they span the same line modulo U_0), so |E| = 1
costs one pass over the dictionary.

Everything is exact: vectors are Gaussian integers (complex128 with integer entries, far
below 2^53), rays are tested by integer normalization against the exact dictionary, hash
joins are verified by exact comparison, linear algebra is over Q(i) with Fractions, and
every decomposition is re-verified (rays, exact identity, independence) before it is
recorded. The rank-2 and rank-3 sub-enumerations are the established routines of rank3.py
and g3b.py (float candidates with a 1e-7 tolerance, which cannot miss on vectors of this
height); their output is reconstructed exactly and re-verified.

CLI: run NAME K [--workers W] [--shard i/k]; merge NAME K k; compare A.json B.json;
planted NAME K SEED [COUNT]; selftest.
"""
import sys, os, time, json, itertools, math, hashlib
from fractions import Fraction
import numpy as np
import sr
import g3b
from stabdict import StabDict, encode_codes, hash_pair, TOL
from rank3 import Rank3, Paulis

RESULTS = os.path.join(sr.HERE, "results")
ROOTS = np.array([1, 1j, -1, -1j])
INNER_ROWS = 300000          # target size of the vectorized inner block of lift patterns

_DICTS, _PAULIS, _RANK3, _STATES = {}, {}, {}, {}


def get_dict(n):
    if n not in _DICTS:
        _DICTS[n] = StabDict(n)
    return _DICTS[n]


def get_paulis(n):
    if n not in _PAULIS:
        _PAULIS[n] = Paulis(n)
    return _PAULIS[n]


def get_rank3(n):
    if n not in _RANK3:
        _RANK3[n] = Rank3(n, get_dict(n))
    return _RANK3[n]


# ----------------------------------------------------------------------------- exact helpers

def nbits(v):
    return int(round(math.log2(len(v))))


def gint(V):
    V = np.asarray(V, dtype=complex)
    R = np.rint(V.real) + 1j * np.rint(V.imag)
    assert (np.max(np.abs(R - V)) < 1e-7) if V.size else True, "not a Gaussian-integer vector"
    return R


def normalize_codes_exact(V):
    """V: (K, N) Gaussian-integer complex. codes 0 for zero, 1 + q for i^q times the first
    nonzero entry p; ok iff every entry e has e conj(p) in {0, |p|^2, i|p|^2, -|p|^2, -i|p|^2}."""
    V = np.asarray(V)
    K, N = V.shape
    Vr = np.rint(V.real).astype(np.int64)
    Vi = np.rint(V.imag).astype(np.int64)
    nz = (Vr != 0) | (Vi != 0)
    zero = ~nz.any(axis=1)
    first = np.argmax(nz, axis=1)
    rows = np.arange(K)
    pr, pi = Vr[rows, first], Vi[rows, first]
    pr = np.where(zero, 1, pr)
    pi = np.where(zero, 0, pi)
    n2 = pr * pr + pi * pi
    qr = Vr * pr[:, None] + Vi * pi[:, None]
    qi = Vi * pr[:, None] - Vr * pi[:, None]
    codes = np.zeros((K, N), dtype=np.int8)
    c1 = (qr == n2[:, None]) & (qi == 0)
    c2 = (qr == 0) & (qi == n2[:, None])
    c3 = (qr == -n2[:, None]) & (qi == 0)
    c4 = (qr == 0) & (qi == -n2[:, None])
    codes[c1] = 1; codes[c2] = 2; codes[c3] = 3; codes[c4] = 4
    ok = np.all((~nz) | c1 | c2 | c3 | c4, axis=1)
    return codes, ok, zero


def is_ray_numpy(V, n=None):
    """Exact: each row of V (Gaussian integers) is a nonzero stabilizer ray (numpy path)."""
    V = np.atleast_2d(np.asarray(V, dtype=complex))
    if len(V) == 0:
        return np.zeros(0, dtype=bool)
    n = n or nbits(V[0])
    D = get_dict(n)
    codes, ok, zero = normalize_codes_exact(V)
    hi, lo = encode_codes(codes)
    h = hash_pair(hi, lo)
    idx = np.searchsorted(D.h, h)
    idx = np.minimum(idx, len(D.h) - 1)
    found = np.zeros(len(h), dtype=bool)
    for off in range(4):
        j = np.minimum(idx + off, len(D.h) - 1)
        found |= (D.h[j] == h) & (D.hi[j] == hi) & (D.lo[j] == lo)
    return ok & found & ~zero


_CPP = None


def is_ray(V, n=None):
    """Exact ray test; the C++ kernel (rayscan) when its library is present, else numpy. Both
    implement the same normalization, packing, hash, and exact comparison."""
    global _CPP
    V = np.atleast_2d(np.asarray(V, dtype=complex))
    if len(V) == 0:
        return np.zeros(0, dtype=bool)
    n = n or nbits(V[0])
    if _CPP is None:
        try:
            import rayscan
            _CPP = rayscan if rayscan.available() else False
        except Exception:
            _CPP = False
    if _CPP:
        return _CPP.is_ray(V, n)
    return is_ray_numpy(V, n)


def ray_key(v):
    codes, ok, zero = normalize_codes_exact(np.asarray(v, dtype=complex)[None, :])
    assert ok[0] and not zero[0]
    return codes[0].tobytes()


def vec_key(v):
    v = np.asarray(v, dtype=complex)
    return np.rint(v.real).astype(np.int64).tobytes() + np.rint(v.imag).astype(np.int64).tobytes()


_HASHW = {}


def row_hashes(M):
    """Two uint64 hashes per row of a Gaussian-integer matrix (vectorized)."""
    M = np.atleast_2d(M)
    N = M.shape[1]
    if N not in _HASHW:
        rng = np.random.default_rng(12345 + N)
        _HASHW[N] = [rng.integers(1, 2 ** 63, size=2 * N, dtype=np.int64).astype(np.uint64) | np.uint64(1) for _ in range(2)]
    X = np.concatenate([np.rint(M.real), np.rint(M.imag)], axis=1).astype(np.int64).astype(np.uint64)
    with np.errstate(over="ignore"):
        h1 = (X * _HASHW[N][0][None, :]).sum(axis=1)
        h2 = (X * _HASHW[N][1][None, :]).sum(axis=1)
    return h1, h2


def normalize_ray(v):
    v = np.asarray(v, dtype=complex)
    f = int(np.flatnonzero(np.abs(v) > TOL)[0])
    return gint(v / v[f])


def dec_key(terms):
    return tuple(sorted(ray_key(t) for t in terms))


def states(n):
    """All dictionary rays on n qubits as int8 (re, im) matrices with entries in {-1, 0, 1}."""
    if n not in _STATES:
        D = get_dict(n)
        N = 1 << n
        codes = np.zeros((D.size, N), dtype=np.int8)
        for j in range(N):
            if j < 16:
                codes[:, j] = ((D.lo >> np.uint64(3 * j)) & np.uint64(7)).astype(np.int8)
            else:
                codes[:, j] = ((D.hi >> np.uint64(3 * (j - 16))) & np.uint64(7)).astype(np.int8)
        re = np.zeros(codes.shape, dtype=np.int8); im = np.zeros(codes.shape, dtype=np.int8)
        re[codes == 1] = 1; im[codes == 2] = 1; re[codes == 3] = -1; im[codes == 4] = -1
        _STATES[n] = (re, im)
    return _STATES[n]


def state_vec(n, i):
    re, im = states(n)
    return re[i].astype(float) + 1j * im[i].astype(float)


def project_states(n, K, chunk=250000):
    """K (r, N) Gaussian-integer rows applied to every dictionary ray: returns (P, inspan)
    with P the (states, r) complex Gaussian-integer products (exact in float64) and inspan the
    rows with P = 0."""
    re, im = states(n)
    Kr, Ki = np.rint(K.real), np.rint(K.imag)
    assert np.max(np.abs(Kr)) < 1e7 and np.max(np.abs(Ki)) < 1e7
    out = np.zeros((len(re), K.shape[0]), dtype=complex)
    for c0 in range(0, len(re), chunk):
        Wr = re[c0:c0 + chunk].astype(np.float64); Wi = im[c0:c0 + chunk].astype(np.float64)
        out[c0:c0 + chunk] = (Wr @ Kr.T - Wi @ Ki.T) + 1j * (Wr @ Ki.T + Wi @ Kr.T)
    inspan = ~(np.abs(out) > 0.5).any(axis=1)
    return out, inspan


# ----------------------------------------------------------------------------- Q(i) linear algebra

def cfrac(z):
    return (Fraction(int(round(z.real))), Fraction(int(round(z.imag))))


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cinv(a):
    d = a[0] * a[0] + a[1] * a[1]
    return (a[0] / d, -a[1] / d)


def csub(a, b):
    return (a[0] - b[0], a[1] - b[1])


CZERO = (Fraction(0), Fraction(0))
CONE = (Fraction(1), Fraction(0))


def rref(rows, ncols):
    rows = [list(r) for r in rows]
    piv = []
    rr = 0
    for c in range(ncols):
        s = next((i for i in range(rr, len(rows)) if rows[i][c] != CZERO), None)
        if s is None:
            continue
        rows[rr], rows[s] = rows[s], rows[rr]
        inv = cinv(rows[rr][c])
        rows[rr] = [cmul(inv, x) for x in rows[rr]]
        for i in range(len(rows)):
            if i != rr and rows[i][c] != CZERO:
                f = rows[i][c]
                rows[i] = [csub(x, cmul(f, y)) for x, y in zip(rows[i], rows[rr])]
        piv.append(c)
        rr += 1
        if rr == len(rows):
            break
    return rows[:rr], piv


def solve_exact(cols, rhs):
    """Solve sum_j c_j cols[j] = rhs over Q(i). Returns (particular, kernel basis) or None."""
    m = len(cols)
    N = len(rhs)
    A = []
    for x in range(N):
        row = [cfrac(c[x]) for c in cols] + [cfrac(rhs[x])]
        if any(e != CZERO for e in row):
            A.append(row)
    if not A:
        return [CZERO] * m, [[CONE if i == j else CZERO for i in range(m)] for j in range(m)]
    R, piv = rref(A, m + 1)
    if m in piv:
        return None
    sol = [CZERO] * m
    for i, c in enumerate(piv):
        sol[c] = R[i][m]
    kernel = []
    for fc in [c for c in range(m) if c not in piv]:
        vec = [CZERO] * m
        vec[fc] = CONE
        for i, pc in enumerate(piv):
            vec[pc] = (-R[i][fc][0], -R[i][fc][1])
        kernel.append(vec)
    return sol, kernel


def rank_exact(vectors):
    rows = [[cfrac(x) for x in v] for v in vectors]
    R, piv = rref(rows, len(vectors[0]))
    return len(piv)


def independent(vectors):
    """Exact independence, with a float singular-value screen: sigma_min > 1e-6 certifies
    independence of integer vectors (a dependent set has sigma_min ~ 1e-13); otherwise exact."""
    M = np.array(vectors).T
    s = np.linalg.svd(M, compute_uv=False)
    if len(s) == len(vectors) and s[-1] > 1e-6:
        return True
    return rank_exact(vectors) == len(vectors)


def annihilator(terms):
    """Integer basis (rows) of {k : k . t = 0 for all t} over Q(i), shape (N - r, N)."""
    N = len(terms[0])
    rows = [[cfrac(x) for x in t] for t in terms]
    R, piv = rref(rows, N)
    assert len(piv) == len(terms), "terms are dependent"
    free = [c for c in range(N) if c not in piv]
    K = np.zeros((len(free), N), dtype=complex)
    for q, fc in enumerate(free):
        vec = [CZERO] * N
        vec[fc] = CONE
        for i, pc in enumerate(piv):
            vec[pc] = (-R[i][fc][0], -R[i][fc][1])
        den = common_denominator(vec)
        K[q] = [complex(a * den, b * den) for a, b in vec]
    return K


def common_denominator(fracs):
    den = 1
    for a, b in fracs:
        den = den * a.denominator // math.gcd(den, a.denominator)
        den = den * b.denominator // math.gcd(den, b.denominator)
    return den


def frac_to_gint_scaled(fracs, den):
    return np.array([complex(a * den, b * den) for a, b in fracs])


# ----------------------------------------------------------------------------- lifts and fibers

_LIFTS = {}


def lifts(u, n):
    """{0} u {mu sigma_P u} for a normalized ray u, exact, deduplicated: (1 + 4 2^n, 2^n)."""
    key = (n, ray_key(u))
    if key in _LIFTS:
        return _LIFTS[key]
    P = get_paulis(n)
    N = P.N
    cand = [np.zeros(N, dtype=complex)]
    for a in range(N):
        for b in range(N):
            s = gint(P.sigma(a, b, u))
            for mu in ROOTS:
                cand.append(gint(mu * s))
    M = np.array(cand)
    h1, h2 = row_hashes(M)
    order = np.lexsort((h2, h1))
    keep = [order[0]]
    for i in range(1, len(order)):
        a, b = order[i - 1], order[i]
        if h1[a] != h1[b] or h2[a] != h2[b] or np.max(np.abs(M[a] - M[b])) > 0.5:
            keep.append(b)
    L = M[sorted(keep)]
    assert len(L) == 1 + 4 * (1 << n), len(L)
    if len(_LIFTS) < 200000:
        _LIFTS[key] = L
    return L


def pauli_orbit(u, n):
    P = get_paulis(n)
    seen = {}
    for a in range(P.N):
        for b in range(P.N):
            v = normalize_ray(gint(P.sigma(a, b, u)))
            seen.setdefault(ray_key(v), v)
    out = list(seen.values())
    assert len(out) == 1 << n
    return out


def proportional_exact(A, C):
    """Row-wise: A[i] = alpha_i C[i], C[i] != 0; returns (mask, A at pivot, C at pivot)."""
    A = np.atleast_2d(A); C = np.atleast_2d(C)
    K, N = A.shape
    nzC = np.abs(C) > 0.5
    okC = nzC.any(axis=1)
    f = np.argmax(nzC, axis=1)
    rows = np.arange(K)
    Cf = C[rows, f]
    Af = A[rows, f]
    good = okC & (np.max(np.abs(A * Cf[:, None] - Af[:, None] * C), axis=1) < 0.5)
    return good, Af, Cf


# ----------------------------------------------------------------------------- rank 2 and 3 (exact wrappers)

def exact_reconstruct(terms, target):
    fr = []
    for t in terms:
        fr.append([(Fraction(x.real).limit_denominator(1 << 20), Fraction(x.imag).limit_denominator(1 << 20)) for x in t])
    den = 1
    for ft in fr:
        d = common_denominator(ft)
        den = den * d // math.gcd(den, d)
    T = [frac_to_gint_scaled(ft, den) for ft in fr]
    tg = gint(np.asarray(target, dtype=complex)) * den
    if np.max(np.abs(sum(T) - tg)) > 0.5 or not is_ray(np.array(T)).all():
        return None
    return den, T


_R2CACHE, _R3CACHE = {}, {}


def alldec2(v, n):
    key = vec_key(v)
    if (n, key) in _R2CACHE:
        return _R2CACHE[(n, key)]
    out, seen = [], set()
    if (np.abs(v) > TOL).any():
        for r, t in get_rank3(n).enumerate_rank2(v):
            rec = exact_reconstruct([r, t], v)
            assert rec is not None
            k = dec_key(rec[1])
            if k not in seen:
                seen.add(k); out.append(rec)
    if len(_R2CACHE) < 100000:
        _R2CACHE[(n, key)] = out
    return out


def enumerate_rank3_general(R, v):
    """g3b.enumerate_rank3_all without the assertion that v is not a ray (sound for a ray v:
    no term of a decomposition of a ray into three independent rays is proportional to v, so
    every non-basis term has a Lagrangian element with nonzero X-part outside G_v)."""
    N = R.N
    found = {}
    supp = np.flatnonzero(np.abs(v) > TOL)

    def record(terms):
        if np.linalg.matrix_rank(np.array(terms).T, tol=1e-7) == 3:
            found.setdefault(g3b.deckey(terms), terms)

    if len(supp) == 3:
        record([np.eye(N, dtype=complex)[x] * v[x] for x in supp])
    for a in range(1, N):
        for b in range(N):
            sv = R.P.sigma(a, b, v)
            for eps in (1, -1):
                w = (v + eps * sv) / 2
                if not (np.abs(w) > TOL).any() or np.max(np.abs(w - v)) < 1e-7:
                    continue
                if R.is_stab(w):
                    Tw = R.T(w, a, b, eps)
                    for bp in Tw:
                        res = v - bp
                        if not (np.abs(res) > TOL).any():
                            continue
                        for r, t in R.enumerate_rank2(res):
                            record([bp, r, t])
                    for ib in range(len(Tw)):
                        bp = Tw[ib]
                        u = v - bp
                        Dm = Tw - bp[None, :]
                        rows = np.array([ia for ia in range(len(Tw)) if ia != ib and not R._proportional(u, Dm[ia])])
                        if len(rows) == 0:
                            continue
                        U = np.broadcast_to(u, (len(rows), N))
                        for kk, al in g3b.one_parameter_batch(R, U, Dm[rows]):
                            if abs(al) < TOL or abs(al - 1) < TOL:
                                continue
                            ap = Tw[int(rows[kk])]
                            t1 = u - al * (ap - bp)
                            if not (np.abs(t1) > TOL).any():
                                continue
                            record([al * ap, (1 - al) * bp, t1])
                for r, t in R.enumerate_rank2(w):
                    if not g3b.in_eigenspace(R, r, a, b, eps):
                        continue
                    Tr = R.T(r, a, b, eps)
                    Tt = R.T(t, a, b, eps)
                    res = (v[None, None, :] - Tr[:, None, :] - Tt[None, :, :]).reshape(-1, N)
                    for j in np.flatnonzero(R.D.is_stab(res)):
                        ir, it = divmod(j, len(Tt))
                        record([Tr[ir], Tt[it], res[j]])
    return found


def alldec3(v, n):
    key = vec_key(v)
    if (n, key) in _R3CACHE:
        return _R3CACHE[(n, key)]
    out, seen = [], set()
    if (np.abs(v) > TOL).any() and g3b.support_size(v) >= 3:
        for terms in enumerate_rank3_general(get_rank3(n), v).values():
            rec = exact_reconstruct(terms, v)
            assert rec is not None
            k = dec_key(rec[1])
            if k not in seen:
                seen.add(k); out.append(rec)
    if len(_R3CACHE) < 20000:
        _R3CACHE[(n, key)] = out
    return out


def alldec_brute(v, k, n):
    """n <= 2: all k-subsets of the dictionary, independent, spanning v with nonzero
    coefficients. Float least squares as a screen, exact confirmation."""
    re, im = states(n)
    W = re.astype(float) + 1j * im.astype(float)
    out = []
    for idx in itertools.combinations(range(len(W)), k):
        M = W[list(idx)].T
        c, res, rk, _ = np.linalg.lstsq(M, v, rcond=None)
        if rk < k or np.max(np.abs(M @ c - v)) > 1e-6 or np.min(np.abs(c)) < 1e-6:
            continue
        sol = solve_exact([W[i] for i in idx], v)
        if sol is None or sol[1] or any(s == CZERO for s in sol[0]):
            continue
        den = common_denominator(sol[0])
        out.append((den, [frac_to_gint_scaled([s], den)[0] * W[i] for s, i in zip(sol[0], idx)]))
    return out


# ----------------------------------------------------------------------------- quotient method (n <= 3)

def canonical_projective_keys(Pr):
    """Rows of a Gaussian-integer matrix -> (hash1, hash2) of the canonical projective
    representative (row times conj(first nonzero entry), divided by the gcd of all entries and
    of |pivot|^2, with |pivot|^2 appended). Rows that are zero get key (0, 0)."""
    K, M = Pr.shape
    Rr = np.rint(Pr.real).astype(np.int64); Ri = np.rint(Pr.imag).astype(np.int64)
    nz = (Rr != 0) | (Ri != 0)
    zero = ~nz.any(axis=1)
    f = np.argmax(nz, axis=1)
    rows = np.arange(K)
    pr, pi = Rr[rows, f], Ri[rows, f]
    pr = np.where(zero, 1, pr); pi = np.where(zero, 0, pi)
    n2 = pr * pr + pi * pi
    qr = Rr * pr[:, None] + Ri * pi[:, None]
    qi = Ri * pr[:, None] - Rr * pi[:, None]
    X = np.concatenate([qr, qi, n2[:, None]], axis=1)
    g = np.gcd.reduce(np.abs(X), axis=1)
    g = np.where(g == 0, 1, g)
    X = X // g[:, None]
    with np.errstate(over="ignore"):
        W1 = _hash_weights(X.shape[1])
        Xu = X.astype(np.uint64)
        h1 = (Xu * W1[0][None, :]).sum(axis=1)
        h2 = (Xu * W1[1][None, :]).sum(axis=1)
    h1 = np.where(zero, 0, h1); h2 = np.where(zero, 0, h2)
    return h1, h2, zero


def _hash_weights(M):
    key = ("w", M)
    if key not in _HASHW:
        rng = np.random.default_rng(777 + M)
        _HASHW[key] = [rng.integers(1, 2 ** 63, size=M, dtype=np.int64).astype(np.uint64) | np.uint64(1) for _ in range(2)]
    return _HASHW[key]


MODP = 536870879          # prime, 3 mod 4, below 2^29: Z[i]/(p) is the field F_{p^2}


def _fp2_rref(rows, ncols):
    """Reduced row echelon form over F_{p^2} (elements as (re, im) mod p) of a list of rows;
    returns (rows, pivot columns)."""
    P = MODP
    rows = [list(r) for r in rows]
    piv = []
    rr = 0
    for c in range(ncols):
        s_ = next((i for i in range(rr, len(rows)) if rows[i][c] != (0, 0)), None)
        if s_ is None:
            continue
        rows[rr], rows[s_] = rows[s_], rows[rr]
        a, b = rows[rr][c]
        nrm = (a * a + b * b) % P
        inv = pow(nrm, P - 2, P)
        ia, ib = (a * inv) % P, (-b * inv) % P          # (a + bi)^-1 = (a - bi) / (a^2 + b^2)
        rows[rr] = [((x * ia - y * ib) % P, (x * ib + y * ia) % P) for x, y in rows[rr]]
        for i in range(len(rows)):
            if i != rr and rows[i][c] != (0, 0):
                fa, fb = rows[i][c]
                rows[i] = [((x - (fa * u - fb * v)) % P, (y - (fa * v + fb * u)) % P)
                           for (x, y), (u, v) in zip(rows[i], rows[rr])]
        piv.append(c)
        rr += 1
        if rr == len(rows):
            break
    return rows[:rr], piv


def _fp2_annihilator(vectors, N):
    """Integer annihilator rows of span(vectors) over F_{p^2} as (Are, Aim) int64 arrays of
    shape (N - r, N), or None if the vectors are dependent modulo p."""
    P = MODP
    rows = [[(int(np.rint(v[x].real)) % P, int(np.rint(v[x].imag)) % P) for x in range(N)] for v in vectors]
    R, piv = _fp2_rref(rows, N)
    if len(piv) < len(vectors):
        return None
    free = [c for c in range(N) if c not in piv]
    Are = np.zeros((len(free), N), dtype=np.int64); Aim = np.zeros((len(free), N), dtype=np.int64)
    for q, fc in enumerate(free):
        Are[q, fc] = 1
        for i, pc in enumerate(piv):
            Are[q, pc] = (-R[i][fc][0]) % P
            Aim[q, pc] = (-R[i][fc][1]) % P
    return Are, Aim


def _fp_inv(x):
    """Vectorized modular inverse mod MODP by Fermat (x != 0)."""
    P = MODP
    e = P - 2
    result = np.ones_like(x)
    base = x % P
    while e:
        if e & 1:
            result = (result * base) % P
        base = (base * base) % P
        e >>= 1
    return result


def _fp2_class_keys(Pre, Pim):
    """Canonical projective keys over F_{p^2} of the rows (Pre, Pim) (K, r): the row divided by
    its first nonzero entry, hashed; zero rows get key 0."""
    P = MODP
    K, r = Pre.shape
    nz = (Pre != 0) | (Pim != 0)
    zero = ~nz.any(axis=1)
    f = np.argmax(nz, axis=1)
    rows = np.arange(K)
    a, b = Pre[rows, f], Pim[rows, f]
    a = np.where(zero, 1, a); b = np.where(zero, 0, b)
    inv = _fp_inv((a * a + b * b) % P)
    ia, ib = (a * inv) % P, ((-b) * inv) % P
    Nre = (Pre * ia[:, None] - Pim * ib[:, None]) % P
    Nim = (Pre * ib[:, None] + Pim * ia[:, None]) % P
    X = np.concatenate([Nre, Nim], axis=1).astype(np.uint64)
    W1 = _hash_weights(2 * r)
    with np.errstate(over="ignore"):
        h1 = (X * W1[0][None, :]).sum(axis=1)
        h2 = (X * W1[1][None, :]).sum(axis=1)
    key = h1 ^ (h2 * np.uint64(0x9E3779B97F4A7C15))
    return np.where(zero, np.uint64(0), key)


def _fp2_mul(ar, ai, br, bi):
    P = MODP
    return (ar * br - ai * bi) % P, (ar * bi + ai * br) % P


def _fp2_matmul(Ar, Ai, Br, Bi):
    """(K, m) @ (m, n) over F_{p^2}; entries below p, m <= 8: no int64 overflow."""
    P = MODP
    return (Ar @ Br - Ai @ Bi) % P, (Ar @ Bi + Ai @ Br) % P


def _quotient_task(args):
    """One block of (k-2)-subsets S (first index in [lo, hi)). For each S with S u {phi}
    independent, with W = span(S, phi) and B the basis (S, phi): the rref of [B | I] over
    F_{p^2} gives the pivot columns, the row transform E, and the annihilator A of W; the rays
    are projected by A and grouped into projective classes (a pair proportional over Q(i) is
    proportional modulo p, so no pair is missed); for a pair (t, t') in one class with ratio
    lambda of their projections, w = t' - lambda t lies in W, its coordinates c = w[piv] E in
    the basis B are formed, and the pair is a candidate when the coordinate on phi and all
    coordinates on S are nonzero (then phi = (t' - lambda t - sum a_j s_j) / b with every
    coefficient nonzero; by the Hadamard bound the coefficients have numerators and
    denominators below p, so vanishing modulo p is vanishing over Q(i), and independence is
    preserved). Candidates are confirmed by the exact solve over Q(i). Each k-set is produced
    once, from its k - 2 smallest indices. A subset dependent modulo p is re-checked exactly."""
    phi, k, n, lo, hi = args
    re, im = states(n)
    W = re.astype(float) + 1j * im.astype(float)
    Wre = re.astype(np.int64); Wim = im.astype(np.int64)
    K = len(W)
    N = len(phi)
    P = MODP
    out = {}
    cnt = 0
    spurious = 0
    m = k - 1
    if k - 2 == 0:
        subsets = [()]
    else:
        subsets = ((a,) + rest for a in range(lo, hi) for rest in itertools.combinations(range(a + 1, K), k - 3))
    for S in subsets:
        cols = [W[i] for i in S] + [phi]
        rows = [[(int(np.rint(v[x].real)) % P, int(np.rint(v[x].imag)) % P) for x in range(N)]
                + [((1, 0) if j == q else (0, 0)) for q in range(m)] for j, v in enumerate(cols)]
        R, piv = _fp2_rref(rows, N)
        if len(piv) < m:
            if rank_exact(cols) < m:
                continue
            raise RuntimeError("exact rank k-1 but deficient modulo p: not expected at this height")
        free = [c for c in range(N) if c not in piv]
        Are = np.zeros((len(free), N), dtype=np.int64); Aim = np.zeros((len(free), N), dtype=np.int64)
        for q, fc in enumerate(free):
            Are[q, fc] = 1
            for i, pc in enumerate(piv):
                Are[q, pc] = (-R[i][fc][0]) % P
                Aim[q, pc] = (-R[i][fc][1]) % P
        Ere = np.array([[R[i][N + j][0] for j in range(m)] for i in range(m)], dtype=np.int64)   # R = E B, rows i
        Eim = np.array([[R[i][N + j][1] for j in range(m)] for i in range(m)], dtype=np.int64)
        Bre = np.array([[int(np.rint(v[x].real)) % P for x in range(N)] for v in cols], dtype=np.int64)
        Bim = np.array([[int(np.rint(v[x].imag)) % P for x in range(N)] for v in cols], dtype=np.int64)
        lo_idx = (max(S) + 1) if S else 0
        if lo_idx >= K - 1:
            continue
        Pre = (Wre[lo_idx:] @ Are.T - Wim[lo_idx:] @ Aim.T) % P
        Pim = (Wre[lo_idx:] @ Aim.T + Wim[lo_idx:] @ Are.T) % P
        nz = (Pre != 0) | (Pim != 0)
        zero = ~nz.any(axis=1)
        f = np.argmax(nz, axis=1)
        rr_ = np.arange(len(Pre))
        kr, ki = Pre[rr_, f], Pim[rr_, f]          # pivot entries kappa
        keys = _fp2_class_keys(Pre, Pim)
        order = np.argsort(keys, kind="stable")
        ks = keys[order]
        change = np.flatnonzero(np.diff(ks)) + 1
        starts = np.concatenate([[0], change]); ends = np.concatenate([change, [len(ks)]])
        pa, pb = [], []
        for st, en in zip(starts, ends):
            if ks[st] == 0 or en - st < 2:
                continue
            mem = np.sort(order[st:en])
            ia, ib = np.triu_indices(len(mem), 1)
            pa.append(mem[ia]); pb.append(mem[ib])
        if not pa:
            continue
        pa = np.concatenate(pa); pb = np.concatenate(pb)
        # lambda = kappa_b / kappa_a  (projections: proj(t_b) = lambda proj(t_a))
        na = (kr[pa] * kr[pa] + ki[pa] * ki[pa]) % P
        inv = _fp_inv(na)
        iar, iai = (kr[pa] * inv) % P, ((-ki[pa]) * inv) % P
        lr, li = _fp2_mul(kr[pb], ki[pb], iar, iai)
        ta_re, ta_im = Wre[lo_idx + pa], Wim[lo_idx + pa]
        tb_re, tb_im = Wre[lo_idx + pb], Wim[lo_idx + pb]
        # w = t_b - lambda t_a
        lt_re, lt_im = _fp2_mul(lr[:, None], li[:, None], ta_re % P, ta_im % P)
        w_re = (tb_re - lt_re) % P; w_im = (tb_im - lt_im) % P
        # coordinates c = w[piv] E  (row vector times E), then check reconstruction c B = w
        cr, ci = _fp2_matmul(w_re[:, piv], w_im[:, piv], Ere, Eim)
        rec_re, rec_im = _fp2_matmul(cr, ci, Bre, Bim)
        inW = ((rec_re == w_re) & (rec_im == w_im)).all(axis=1)
        nonzero = ((cr != 0) | (ci != 0)).all(axis=1)
        good = inW & nonzero
        for t in np.flatnonzero(good):
            idx = tuple(S) + (int(lo_idx + pa[t]), int(lo_idx + pb[t]))
            cnt += 1
            sol = solve_exact([W[i] for i in idx], phi)
            if sol is None or sol[1] or any(c == CZERO for c in sol[0]):
                spurious += 1
                continue
            den = common_denominator(sol[0])
            out[idx] = (den, [frac_to_gint_scaled([c], den)[0] * W[i] for c, i in zip(sol[0], idx)])
    return list(out.values()), cnt


def alldec_quotient(phi, k, n):
    """AllDec(phi, k) on n <= 3 qubits by the quotient method: for every (k-2)-subset S of
    rays with phi not in span S, the remaining two rays t, t' of a decomposition satisfy
    c t + c' t' in W = span(S, phi), i.e. their images in C^N / W are proportional: pairs
    within one projective class modulo W. Every k-set is found from each of its (k-2)-subsets;
    the coefficients are then solved exactly and must be unique and nonzero."""
    K = len(states(n)[0])
    nblocks = max(1, min(K, 64 * _WORKERS)) if k >= 4 else 1
    bounds = np.linspace(0, K, nblocks + 1).astype(int)
    tasks = [(phi, k, n, int(bounds[b]), int(bounds[b + 1])) for b in range(nblocks) if bounds[b + 1] > bounds[b]]
    found = {}
    tested = 0
    if _WORKERS > 1 and len(tasks) > 1:
        import multiprocessing as mp
        t0 = time.time()
        done = 0
        with mp.get_context("fork").Pool(_WORKERS) as pool:
            for decs, cnt in pool.imap_unordered(_quotient_task, tasks):
                tested += cnt
                for den, T in decs:
                    found.setdefault(dec_key(T), (den, T))
                done += 1
                if done % max(1, len(tasks) // 20) == 0:
                    log(f"    quotient: {done}/{len(tasks)} blocks, {tested} candidates, {len(found)} found, {time.time() - t0:.0f}s")
    else:
        for t in tasks:
            decs, cnt = _quotient_task(t)
            tested += cnt
            for den, T in decs:
                found.setdefault(dec_key(T), (den, T))
    log(f"  quotient method n={n} k={k}: {tested} candidate {k}-sets tested, {len(found)} decompositions")
    return list(found.values())


# ----------------------------------------------------------------------------- the recursion

_MEMO = {}
_VERBOSE = int(os.environ.get("SLICEDEC_VERBOSE", "1"))
_WORKERS = 1
_SHARD = None
_SYM = False
_NO_RECORD = None        # (label, k) of the target a `run` command computes: never loaded from a record


def log(msg):
    if _VERBOSE:
        print(msg, flush=True)


def base_name(name):
    """Name of the base slice of a g3b target along its top qubit: gg_A_B -> gg_A_{B-1}, or g_A
    when B = 1 (the slices of g_A (x) g_1 are g_A and g_A); g_m -> g_{m-1}."""
    if name.startswith("gg_"):
        _, a, b = name.split("_")
        a, b = int(a), int(b)
        return f"gg_{a}_{b - 1}" if b >= 2 else f"g_{a}"
    if name.startswith("g_"):
        m = int(name[2:])
        return f"g_{m - 1}" if m >= 2 else ""
    return ""


def record_path(name, k):
    return os.path.join(RESULTS, f"slicedec_{name}_k{k}.json")


KNOWN_RECORDS = {("gg_2_3", 4): "oneup_gg_2_3.json", ("gg_2_2", 4): "alldec4_gg_2_2.json",
                 ("gg_2_2", 3): "list_gg_2_2_rank3.json", ("gg_3_3", 4): "avlift_oneup_gg_3_3.json"}


def find_record(name, k):
    """An existing complete record of AllDec(name, k): slicedec, itemdec, or a known record of
    the project (returns the path or None)."""
    for fn in (f"slicedec_{name}_k{k}.json", f"itemdec_{name}_k{k}.json", KNOWN_RECORDS.get((name, k))):
        if fn and os.path.exists(os.path.join(RESULTS, fn)):
            return os.path.join(RESULTS, fn)
    return None


def alldec(phi, k, n, label=""):
    """All decompositions of phi (Gaussian-integer vector on n qubits) into k independent rays
    with nonzero coefficients: list of (Delta, [T_1..T_k]) with sum T_j = Delta phi."""
    phi = gint(np.asarray(phi, dtype=complex))
    key = (n, k, vec_key(phi))
    if key in _MEMO:
        return _MEMO[key]
    rp = find_record(label, k) if (label and (label, k) != _NO_RECORD) else None
    if rp:
        rec, decs = load_record(rp)
        assert rec.get("complete"), f"{rp} is not complete"
        out = verify_all(decs, phi, k, n)
        assert len(out) == len(decs)
        _MEMO[key] = out
        log(f"alldec({label}, k={k}, n={n}): {len(out)} decompositions loaded from {os.path.basename(rp)} "
            f"(sha256 {str(rec.get('sha256'))[:16]})")
        return out
    t0 = time.time()
    if not (np.abs(phi) > 0.5).any():
        out = []
    elif k == 1:
        out = [(1, [phi.copy()])] if is_ray(phi[None, :], n)[0] else []
    elif k == 2:
        out = alldec2(phi, n)
    elif k == 3:
        out = alldec3(phi, n)
    elif n <= 3:
        out = alldec_quotient(phi, k, n)
    else:
        out = alldec_slice(phi, k, n, label)
    out = verify_all(out, phi, k, n)
    _MEMO[key] = out
    if label:
        log(f"alldec({label}, k={k}, n={n}): {len(out)} decompositions ({time.time() - t0:.1f}s)")
    return out


def verify_all(decs, phi, k, n):
    seen = {}
    for den, T in decs:
        T = [gint(t) for t in T]
        assert len(T) == k
        assert np.max(np.abs(sum(T) - den * phi)) < 0.5
        assert is_ray(np.array(T), n).all()
        assert independent(T)
        seen.setdefault(dec_key(T), (den, T))
    return list(seen.values())


def top_slices(v, n):
    N = 1 << (n - 1)
    return v[:N].copy(), v[N:].copy()


def unslice_top(v0, v1):
    return np.concatenate([v0, v1])


def ray_coeff(T):
    u = normalize_ray(T)
    f = int(np.flatnonzero(np.abs(u) > TOL)[0])
    return u, cfrac(T[f] / u[f])


class Collector:
    """Verified, deduplicated decompositions of phi."""

    def __init__(self, phi, n):
        self.phi = phi; self.n = n; self.found = {}

    def add(self, den, T):
        T = [gint(t) for t in T]
        if np.max(np.abs(sum(T) - den * self.phi)) > 0.5:
            return False
        if not is_ray(np.array(T), self.n).all():
            return False
        if not independent(T):
            return False
        key = dec_key(T)
        if key in self.found:
            return False
        self.found[key] = (den, T)
        return True


# --- worker tasks (module-level for forking pools)
_TASK_CTX = {}


def _task(args):
    kind, idx = args
    ctx = _TASK_CTX
    phi, phi0, phi1, k, n = ctx["phi"], ctx["phi0"], ctx["phi1"], ctx["k"], ctx["n"]
    col = Collector(phi, n)
    t0 = time.time()
    if kind == "enum":
        rho_p, bi = idx
        den0, T0 = ctx["bases"][rho_p][bi]
        enum_base(phi, phi0, phi1, k, n, den0, T0, col.add)
    else:
        den, T = ctx["lower"][idx]
        unmerge_U2_one(den, T, phi, n, col.add)
    return kind, idx, list(col.found.values()), time.time() - t0


def slice_symmetries(label, n):
    """Qubit permutations preserving the g3b target `label` and fixing the top qubit, as index
    arrays (g3b.perm_index); the identity first."""
    if not label or not label.startswith("gg_"):
        return [np.arange(1 << n)]
    perms = [pi for pi in g3b.block_permutations(label) if pi[n - 1] == n - 1]
    perms.sort(key=lambda pi: pi != tuple(range(n)))
    return [g3b.perm_index(pi) for pi in perms]


def permute_vec(v, idx):
    out = np.zeros_like(v)
    out[idx] = v
    return out


def orbit_representatives(decs, idxs, n_sub):
    """Representatives of the orbits of a list of (den, T) (vectors on n_sub qubits) under the
    permutations restricted to the low n_sub qubits."""
    sub = [np.array([i for i in idx[: 1 << n_sub]]) for idx in idxs]
    seen = set()
    reps = []
    for q, (den, T) in enumerate(decs):
        key = dec_key(T)
        if key in seen:
            continue
        reps.append(q)
        for idx in sub:
            seen.add(dec_key([permute_vec(t, idx) for t in T]))
    return reps


def alldec_shard(phi, k, n, label):
    """Top-level shard of the slice level (sub-lists complete, top-level tasks sharded)."""
    return verify_all(alldec_slice(phi, k, n, label, _SHARD), phi, k, n)


def alldec_slice(phi, k, n, label, shard=None):
    phi0, phi1 = top_slices(phi, n)
    m1 = n - 1
    blabel = base_name(label) if label else ""
    bases = {}
    for rho_p in range(1, k + 1):
        bases[rho_p] = alldec(phi0, rho_p, m1, blabel)
    lower = alldec(phi, k - 1, n, label) if k >= 2 else []
    idxs = slice_symmetries(label, n) if _SYM else [np.arange(1 << n)]
    if _SYM:
        for idx in idxs:
            assert np.max(np.abs(permute_vec(phi, idx) - phi)) < 0.5
        reps = {rho_p: orbit_representatives(bases[rho_p], idxs, n - 1) for rho_p in bases}
        lreps = orbit_representatives(lower, idxs, n) if lower else []
        log(f"  symmetry: {len(idxs)} permutations fixing the top qubit; base representatives "
            + ", ".join(f"rho'={r}: {len(reps[r])}/{len(bases[r])}" for r in bases) + f"; U2 representatives {len(lreps)}/{len(lower)}")
    else:
        reps = {rho_p: list(range(len(bases[rho_p]))) for rho_p in bases}
        lreps = list(range(len(lower)))
    tasks = [("enum", (rho_p, bi)) for rho_p in bases for bi in reps[rho_p]]
    tasks += [("u2", i) for i in lreps]
    if shard:
        i, kk = shard
        tasks = tasks[i::kk]
    log(f"  slice level {label or 'vec'} k={k} n={n}: bases " + ", ".join(f"rho'={r}: {len(b)}" for r, b in bases.items())
        + f"; U2 sources {len(lower)}; tasks {len(tasks)}" + (f" (shard {shard[0]} of {shard[1]})" if shard else ""))
    _TASK_CTX.update(dict(phi=phi, phi0=phi0, phi1=phi1, k=k, n=n, bases=bases, lower=lower))
    col = Collector(phi, n)
    t0 = time.time()
    done = 0
    if _WORKERS > 1 and len(tasks) > 1:
        import multiprocessing as mp
        with mp.get_context("fork").Pool(_WORKERS) as pool:
            for kind, idx, decs, secs in pool.imap_unordered(_task, tasks, chunksize=max(1, len(tasks) // (50 * _WORKERS))):
                for den, T in decs:
                    col.add(den, T)
                done += 1
                if done % 200 == 0 or done == len(tasks):
                    log(f"    {done}/{len(tasks)} tasks, {len(col.found)} found, {time.time() - t0:.0f}s")
    else:
        for t in tasks:
            kind, idx, decs, secs = _task(t)
            for den, T in decs:
                col.add(den, T)
            done += 1
            if done % 200 == 0 or done == len(tasks):
                log(f"    {done}/{len(tasks)} tasks, {len(col.found)} found, {time.time() - t0:.0f}s")
    if _SYM and len(idxs) > 1:
        n0 = len(col.found)
        for den, T in list(col.found.values()):
            for idx in idxs[1:]:
                col.add(den, [permute_vec(t, idx) for t in T])
        log(f"  symmetrization: {n0} -> {len(col.found)}")
    n_before = len(col.found)
    closure_U1(col, phi, n)
    log(f"  U1 closure: {n_before} -> {len(col.found)} ({time.time() - t0:.0f}s)")
    return list(col.found.values())


def enum_base(phi, phi0, phi1, k, n, den0, T0, add):
    """All repeat-free configurations over one base decomposition U_0."""
    m1 = n - 1
    rho_p = len(T0)
    U0 = [ray_coeff(T)[0] for T in T0]
    for nE in range(0, k - rho_p + 1):
        for nW in range(0, k - rho_p - nE + 1):
            if nE >= 1 and nW == 0:
                continue
            for E, Wset in extra_configs(U0, nE, nW, m1):
                handle_config(phi, phi0, phi1, k, n, U0 + E + Wset, add)


def projective_classes(U0, m1):
    """Classes of the dictionary rays modulo span U0 (rays not in the span): dict key -> row
    indices; two rays are in one class iff they span the same line modulo U0."""
    K = annihilator(U0)
    Pr, inspan = project_states(m1, K)
    classes = {}
    for i in np.flatnonzero(~inspan):
        row = Pr[i]
        nz = np.abs(row) > 0.5
        f = int(np.argmax(nz))
        p = row[f]
        n2 = int(round((p * p.conjugate()).real))
        q = gint(row * p.conjugate())
        ints = [(int(q[x].real), int(q[x].imag)) for x in range(len(row))]
        g = n2
        for a, b in ints:
            g = math.gcd(g, abs(a)); g = math.gcd(g, abs(b))
        key = tuple((a // g, b // g) for a, b in ints) + (n2 // g,)
        classes.setdefault(key, []).append(int(i))
    return classes, inspan


def extra_configs(U0, nE, nW, m1):
    """Yield (E, Wset): E independent modulo span U0 (|E| = nE), Wset further distinct rays in
    span(U0 u E) not among U0 u E (|Wset| = nW)."""
    if nE == 0 and nW == 0:
        yield [], []
        return
    keys0 = set(ray_key(u) for u in U0)
    if nE == 0:
        K = annihilator(U0)
        Pr, inspan = project_states(m1, K)
        extras = [state_vec(m1, i) for i in np.flatnonzero(inspan)]
        extras = [w for w in extras if ray_key(w) not in keys0]
        for comb in itertools.combinations(range(len(extras)), nW):
            yield [], [extras[i] for i in comb]
        return
    classes, inspan = projective_classes(U0, m1)
    if nE == 1:
        for key, members in classes.items():
            if len(members) < nW + 1:
                continue
            for comb in itertools.combinations(members, nW + 1):
                rays = [state_vec(m1, i) for i in comb]
                yield [rays[0]], rays[1:]
        return
    if nE == 2:
        assert nW == 1, "nE = 2 is only needed with nW = 1"
        keys = list(classes.keys())
        K = annihilator(U0)
        Q = [gint(state_vec(m1, classes[key][0]) @ K.T) for key in keys]
        Qm = np.array(Q)
        for i1 in range(len(keys)):
            for i2 in range(i1 + 1, len(keys)):
                A = annihilator([Q[i1], Q[i2]])
                inplane = ~(np.abs(Qm @ A.T) > 0.5).any(axis=1)
                for i3 in np.flatnonzero(inplane):
                    if i3 <= i2:
                        continue
                    for a in classes[keys[i1]]:
                        for b in classes[keys[i2]]:
                            for c in classes[keys[i3]]:
                                yield [state_vec(m1, a), state_vec(m1, b)], [state_vec(m1, c)]
        return
    raise NotImplementedError("nE > 2")


def handle_config(phi, phi0, phi1, k, n, U, add):
    m = len(U)
    m1 = n - 1
    j = k - m
    sol = solve_exact(U, phi0)
    if sol is None:
        return
    c0, kernel = sol
    f = len(kernel)
    for i in range(m):
        if c0[i] == CZERO and all(kv[i] == CZERO for kv in kernel):
            return
    Ls = [lifts(u, m1) for u in U]
    if f == 0:
        den = common_denominator(c0)
        handle_fixed(phi, phi1, k, n, U, Ls, frac_to_gint_scaled(c0, den), den, j, add)
    else:
        handle_param(phi, phi1, k, n, U, Ls, c0, kernel, j, add)


def split_inner(Ls):
    """Number of leading terms forming the vectorized inner block (product of sizes <= INNER_ROWS)."""
    h, prod = 0, 1
    for L in Ls:
        if prod * len(L) > INNER_ROWS and h >= 1:
            break
        prod *= len(L); h += 1
    return max(1, min(h, len(Ls) - 1)) if len(Ls) > 1 else 1


def allsums(lst, N):
    acc = np.zeros((1, N), dtype=complex)
    idx = np.zeros((1, 0), dtype=np.int64)
    for L in lst:
        acc = (acc[:, None, :] + L[None, :, :]).reshape(-1, N)
        idx = np.concatenate([np.repeat(idx, len(L), axis=0),
                              np.tile(np.arange(len(L)), len(idx))[:, None]], axis=1)
    return acc, idx


def hash_join(SL, need):
    """Indices (i, q) with SL[i] == need[q] exactly (hash join, exact confirmation)."""
    h1, h2 = row_hashes(SL)
    g1, g2 = row_hashes(need)
    order = np.lexsort((h2, h1))
    hs1, hs2 = h1[order], h2[order]
    lo = np.searchsorted(hs1, g1, side="left")
    hi = np.searchsorted(hs1, g1, side="right")
    out = []
    for q in np.flatnonzero(hi > lo):
        for pos in range(lo[q], hi[q]):
            if hs2[pos] == g2[q]:
                i = order[pos]
                if np.max(np.abs(SL[i] - need[q])) < 0.5:
                    out.append((int(i), int(q)))
    return out


def handle_fixed(phi, phi1, k, n, U, Ls, C, den, j, add):
    if _CPP is None:
        is_ray(np.ones((1, 1 << (n - 1)), dtype=complex), n - 1)
    m = len(U)
    m1 = n - 1
    N1 = 1 << m1
    scaled = [C[i] * Ls[i] for i in range(m)]
    target = den * phi1
    if j == 0:
        h = m // 2
        SL, iL = allsums(scaled[:h], N1)
        SR, iR = allsums(scaled[h:], N1)
        for i, q in hash_join(SL, target[None, :] - SR):
            pat = list(iL[i]) + list(iR[q])
            add(den, [unslice_top(C[t] * U[t], scaled[t][pat[t]]) for t in range(m)])
        return
    h = split_inner(Ls) if m > 1 else 1
    SL, iL = allsums(scaled[:h], N1)
    SR, iR = allsums(scaled[h:], N1) if h < m else (np.zeros((1, N1), dtype=complex), np.zeros((1, 0), dtype=np.int64))
    if j == 1 and _CPP:
        for i, q in _CPP.scan_pairs(target, SL, SR, m1):
            R = gint(target - SL[i] - SR[q])
            pat = list(iL[i]) + list(iR[q])
            T = [unslice_top(C[t] * U[t], scaled[t][pat[t]]) for t in range(m)]
            T.append(unslice_top(np.zeros(N1, dtype=complex), R))
            add(den, T)
        return
    for q in range(len(SR)):
        R = target[None, :] - SR[q][None, :] - SL
        if j == 1:
            for i in np.flatnonzero(is_ray(R, m1)):
                pat = list(iL[i]) + list(iR[q])
                T = [unslice_top(C[t] * U[t], scaled[t][pat[t]]) for t in range(m)]
                T.append(unslice_top(np.zeros(N1, dtype=complex), R[i]))
                add(den, T)
        else:
            cand = np.flatnonzero((np.abs(R) > 0.5).any(axis=1))
            if j == 2 and len(cand):
                cand = cand[g3b.rank2_filter(get_rank3(m1), R[cand])]
            for i in cand:
                for den2, T2 in alldec(R[i], j, m1):
                    pat = list(iL[i]) + list(iR[q])
                    T = [den2 * unslice_top(C[t] * U[t], scaled[t][pat[t]]) for t in range(m)]
                    T += [unslice_top(np.zeros(N1, dtype=complex), t2) for t2 in T2]
                    add(den * den2, T)


def handle_param(phi, phi1, k, n, U, Ls, c0, kernel, j, add):
    """f >= 1 parameters: c(alpha) = c0 + sum_p alpha_p kernel_p; scaled by den,
    R(alpha) = u - sum_p alpha_p d_p with u = den phi_1 - sum (den c0_u) v_u and
    d_p = sum (den kernel_p,u) v_u."""
    m = len(U)
    f = len(kernel)
    m1 = n - 1
    N1 = 1 << m1
    den = common_denominator(c0 + [x for kv in kernel for x in kv])
    C0 = frac_to_gint_scaled(c0, den)
    Kp = [frac_to_gint_scaled(kv, den) for kv in kernel]
    target = den * phi1
    h = split_inner(Ls)
    SLc, iL = allsums([C0[t] * Ls[t] for t in range(h)], N1)
    SLk = [allsums([Kp[p][t] * Ls[t] for t in range(h)], N1)[0] for p in range(f)]
    if h < m:
        SRc, iR = allsums([C0[t] * Ls[t] for t in range(h, m)], N1)
        SRk = [allsums([Kp[p][t] * Ls[t] for t in range(h, m)], N1)[0] for p in range(f)]
    else:
        SRc, iR = np.zeros((1, N1), dtype=complex), np.zeros((1, 0), dtype=np.int64)
        SRk = [np.zeros((1, N1), dtype=complex) for p in range(f)]
    if f == 1 and j == 0 and _CPP:
        # u = alpha d with u = (target - SRc[q]) - SLc[i], d = SLk[i] + SRk[q]: left rows (-SLc, SLk),
        # right rows (target - SRc, SRk)
        for i, q in _CPP.scan_prop(-SLc, SLk[0], target[None, :] - SRc, SRk[0]):
            u = gint(target - SRc[q] - SLc[i]); d = gint(SLk[0][i] + SRk[0][q])
            good, num, dnm = proportional_exact(u[None, :], d[None, :])
            assert good[0]
            a = num[0] * np.conj(dnm[0]); den2 = int(round((dnm[0] * np.conj(dnm[0])).real))
            pat = list(iL[i]) + list(iR[q])
            coeffs = [den2 * C0[t] + a * Kp[0][t] for t in range(m)]
            if any(abs(c) < 0.5 for c in coeffs):
                continue
            add(den * den2, [unslice_top(coeffs[t] * U[t], coeffs[t] * Ls[t][pat[t]]) for t in range(m)])
        return
    for q in range(len(SRc)):
        u = target[None, :] - SRc[q][None, :] - SLc
        d = [SLk[p] + SRk[p][q][None, :] for p in range(f)]
        for i, alphas, inv_terms, den2 in solve_params(u, d, j, m1):
            pat = list(iL[i]) + list(iR[q])
            coeffs = [den2 * C0[t] + sum(alphas[p] * Kp[p][t] for p in range(f)) for t in range(m)]
            if any(abs(c) < 0.5 for c in coeffs):
                continue
            T = [unslice_top(coeffs[t] * U[t], coeffs[t] * Ls[t][pat[t]]) for t in range(m)]
            T += [unslice_top(np.zeros(N1, dtype=complex), t2) for t2 in inv_terms]
            add(den * den2, T)


def solve_params(u, d, j, m1):
    """Rows i: R_i(alpha) = u[i] - sum_p alpha_p d[p][i] must be zero (j = 0) or a sum of j
    independent rays. Returns (i, alphas scaled by den2, invisible terms scaled by den2, den2)."""
    f = len(d)
    out = []
    K = len(u)
    if j == 0:
        if f == 1:
            good, num, dnm = proportional_exact(u, d[0])
            for i in np.flatnonzero(good):
                a = num[i] * np.conj(dnm[i])
                den2 = int(round((dnm[i] * np.conj(dnm[i])).real))
                out.append((int(i), [a], [], den2))
            return out
        Mf = np.stack([d[p] for p in range(f)], axis=2)              # (K, N, f)
        G = np.einsum("knp,knq->kpq", np.conj(Mf), Mf)
        rhs = np.einsum("knp,kn->kp", np.conj(Mf), u)
        detG = np.linalg.det(G).real
        ok = detG > 0.5                                               # Gram determinant of independent Gaussian-integer vectors is a positive integer
        c = np.zeros((K, f), dtype=complex)
        if ok.any():
            c[ok] = np.linalg.solve(G[ok], rhs[ok][:, :, None])[:, :, 0]
        resid = np.max(np.abs(np.einsum("knp,kp->kn", Mf, c) - u), axis=1)
        for i in np.flatnonzero(ok & (resid < 1e-3)):
            sol = solve_exact([d[p][i] for p in range(f)], u[i])
            if sol is None or sol[1]:
                continue
            den2 = common_denominator(sol[0])
            out.append((i, list(frac_to_gint_scaled(sol[0], den2)), [], den2))
        return out
    if j == 1 and f == 1:
        return lemma7_batch(u, d[0], m1)
    if j == 1 and f == 2:
        return p2_batch(u, d[0], d[1], m1)
    if j == 2 and f == 1:
        return p1_batch(u, d[0], m1)
    raise NotImplementedError(f"(f, j) = ({f}, {j})")


# ----------------------------------------------------------------------------- Lemma 7, P1, P2

def lemma7_candidates(u, d):
    """Exact candidate set of Note 6e, Lemma 7, for u - alpha d a ray: (ar, ai, b) meaning
    alpha = (ar + i ai) / b with b a positive integer."""
    S = np.flatnonzero((np.abs(u) > 0.5) | (np.abs(d) > 0.5))
    cands = []
    for x in np.flatnonzero(np.abs(d) > 0.5):
        cands.append((u[x], d[x]))
    if len(S) >= 2:
        x0 = S[0]
        for y in S[1:]:
            for th in ROOTS:
                dnm = d[x0] - th * d[y]
                if abs(dnm) > 0.5:
                    cands.append((u[x0] - th * u[y], dnm))
    seen = {}
    for p, q in cands:
        a = p * np.conj(q)
        b = int(round((q * np.conj(q)).real))
        ar, ai = int(round(a.real)), int(round(a.imag))
        g = math.gcd(math.gcd(abs(ar), abs(ai)), b)
        seen[(ar // g, ai // g, b // g)] = True
    return list(seen.keys())


def lemma7_batch(u, d, m1, chunk=4000):
    """Rows i: all alpha with u_i - alpha d_i a nonzero stabilizer ray, alpha in the exact
    candidate set of Note 6e, Lemma 7 (ratios u_x/d_x on supp d and (u_x0 - theta u_y)/(d_x0
    - theta d_y)); the generic branch yields only dependent configurations and is skipped.
    Vectorized over rows. Returns (i, [alpha * den2], [R * den2], den2) with R = u - alpha d."""
    u = np.atleast_2d(u); d = np.atleast_2d(d)
    K, N = u.shape
    out = []
    seen = set()
    for c0 in range(0, K, chunk):
        U = u[c0:c0 + chunk]; D = d[c0:c0 + chunk]
        Kc = len(U)
        dnz = np.abs(D) > 0.5
        live = dnz.any(axis=1) & ~proportional_exact(U, D)[0]
        S = (np.abs(U) > 0.5) | dnz
        x0 = np.argmax(S, axis=1)
        rows = np.arange(Kc)
        u0, d0 = U[rows, x0], D[rows, x0]
        # candidate slots: N ratios, then 4 N pair relations
        P = np.zeros((Kc, 5 * N), dtype=complex); Q = np.zeros((Kc, 5 * N), dtype=complex)
        P[:, :N] = U; Q[:, :N] = D
        valid = np.zeros((Kc, 5 * N), dtype=bool)
        valid[:, :N] = dnz
        for ti, th in enumerate(ROOTS):
            sl = slice(N * (1 + ti), N * (2 + ti))
            P[:, sl] = u0[:, None] - th * U
            Q[:, sl] = d0[:, None] - th * D
            valid[:, sl] = S & (np.arange(N)[None, :] != x0[:, None]) & (np.abs(Q[:, sl]) > 0.5)
        valid &= live[:, None]
        if not valid.any():
            continue
        ki, mi = np.nonzero(valid)
        p = P[ki, mi]; q = Q[ki, mi]
        a = p * np.conj(q)
        b = np.rint((q * np.conj(q)).real)
        R = gint(b[:, None] * U[ki] - a[:, None] * D[ki])
        good = is_ray(R, m1)
        for t in np.flatnonzero(good):
            i = int(ki[t]) + c0
            key = (i, vec_key(np.array([a[t], b[t]])))
            # canonical alpha = a / b ; reduce by gcd for the dedupe key
            g = math.gcd(math.gcd(int(abs(np.rint(a[t].real))), int(abs(np.rint(a[t].imag)))), int(b[t]))
            key = (i, int(np.rint(a[t].real)) // g, int(np.rint(a[t].imag)) // g, int(b[t]) // g)
            if key in seen:
                continue
            seen.add(key)
            out.append((i, [a[t]], [R[t]], int(b[t])))
    return out


def p2_batch(u, d1, d2, m1, chunk=2000):
    """Rows i: all (alpha, beta) with R = u - alpha d1 - beta d2 a nonzero stabilizer ray
    (primitive P2). Let S = supp u u supp d1 u supp d2 and x0 its first point. A ray R with
    first support point x1 satisfies the vanishing lines L0_x (u_x = alpha d1_x + beta d2_x)
    for x in S, x < x1, and for every y in S, y > x1, either L0_y or a phase line
    L^theta_{x1,y}: u_x1 - theta u_y = alpha (d1_x1 - theta d1_y) + beta (d2_x1 - theta d2_y).
    Hence (alpha, beta) is an intersection point of two non-parallel lines among: the lines of
    the pivot-x0 system (L0_y and L^theta_{x0,y}, y != x0) when x1 = x0, or L0_{x0} with any
    line L0_x or L^theta_{x,y} (x < y in S) when x1 > x0; a solution lying on a line all of
    whose points satisfy the constraints belongs to a continuum of rays of one direction, a
    dependent configuration, and is skipped. Vectorized over rows; returns (i, [alpha, beta]
    scaled by den2, [R scaled], den2)."""
    u = np.atleast_2d(u); d1 = np.atleast_2d(d1); d2 = np.atleast_2d(d2)
    K, N = u.shape
    # line slots: A_x = L0_x (N slots); B_{x,y,theta} for x < y (C(N,2) * 4 slots)
    pairs_xy = list(itertools.combinations(range(N), 2))
    nA, nB = N, 4 * len(pairs_xy)
    L = nA + nB
    # candidate pairs of slots: (i) pivot-x0 system: both slots among {A_y (y != x0)} u {B_{x0,y,theta}};
    # (ii) A_{x0} with any slot. x0 varies per row, so take all slot pairs whose validity is
    # decided per row by masks.
    slot_pairs = np.array(list(itertools.combinations(range(L), 2)), dtype=np.int64)
    bx = np.array([x for (x, y) in pairs_xy for _ in range(4)]); by = np.array([y for (x, y) in pairs_xy for _ in range(4)])
    bth = np.array([th for _ in pairs_xy for th in ROOTS])
    out = []
    seen = set()
    for c0 in range(0, K, chunk):
        U = u[c0:c0 + chunk]; D1 = d1[c0:c0 + chunk]; D2 = d2[c0:c0 + chunk]
        Kc = len(U)
        S = (np.abs(U) > 0.5) | (np.abs(D1) > 0.5) | (np.abs(D2) > 0.5)
        live = S.any(axis=1)
        x0 = np.argmax(S, axis=1)
        # lines: a alpha + b beta = c
        La = np.zeros((Kc, L), dtype=complex); Lb = np.zeros((Kc, L), dtype=complex); Lc = np.zeros((Kc, L), dtype=complex)
        Lvalid = np.zeros((Kc, L), dtype=bool)
        La[:, :nA] = D1; Lb[:, :nA] = D2; Lc[:, :nA] = U
        Lvalid[:, :nA] = S
        La[:, nA:] = D1[:, bx] - bth[None, :] * D1[:, by]
        Lb[:, nA:] = D2[:, bx] - bth[None, :] * D2[:, by]
        Lc[:, nA:] = U[:, bx] - bth[None, :] * U[:, by]
        Lvalid[:, nA:] = S[:, bx] & S[:, by]
        Lvalid &= (np.abs(La) > 0.5) | (np.abs(Lb) > 0.5)
        # which slots belong to the pivot-x0 system: A_y (y != x0) and B_{x0, y, theta}
        inpiv = np.zeros((Kc, L), dtype=bool)
        inpiv[:, :nA] = np.arange(N)[None, :] != x0[:, None]
        inpiv[:, nA:] = bx[None, :] == x0[:, None]
        isA0 = np.zeros((Kc, L), dtype=bool)
        isA0[np.arange(Kc), x0] = True
        s1, s2 = slot_pairs[:, 0], slot_pairs[:, 1]
        allowed = (inpiv[:, s1] & inpiv[:, s2]) | isA0[:, s1] | isA0[:, s2]
        allowed &= Lvalid[:, s1] & Lvalid[:, s2] & live[:, None]
        det = La[:, s1] * Lb[:, s2] - Lb[:, s1] * La[:, s2]
        allowed &= np.abs(det) > 0.5
        ki, pi_ = np.nonzero(allowed)
        if len(ki) == 0:
            continue
        a1, b1, c1 = La[ki, s1[pi_]], Lb[ki, s1[pi_]], Lc[ki, s1[pi_]]
        a2, b2, c2 = La[ki, s2[pi_]], Lb[ki, s2[pi_]], Lc[ki, s2[pi_]]
        dt = det[ki, pi_]
        al = c1 * b2 - b1 * c2
        be = a1 * c2 - c1 * a2
        den2 = np.rint((dt * np.conj(dt)).real)
        A = al * np.conj(dt); B = be * np.conj(dt)
        # dedupe candidates per row before the ray test
        cand = {}
        for t in range(len(ki)):
            g = math.gcd(math.gcd(math.gcd(int(abs(np.rint(A[t].real))), int(abs(np.rint(A[t].imag)))),
                                  math.gcd(int(abs(np.rint(B[t].real))), int(abs(np.rint(B[t].imag))))), int(den2[t]))
            key = (int(ki[t]), int(np.rint(A[t].real)) // g, int(np.rint(A[t].imag)) // g,
                   int(np.rint(B[t].real)) // g, int(np.rint(B[t].imag)) // g, int(den2[t]) // g)
            cand.setdefault(key, t)
        ts = np.array(sorted(cand.values()))
        for t0 in range(0, len(ts), 20000):
            tt = ts[t0:t0 + 20000]
            R = gint(den2[tt][:, None] * U[ki[tt]] - A[tt][:, None] * D1[ki[tt]] - B[tt][:, None] * D2[ki[tt]])
            good = is_ray(R, m1)
            for q in np.flatnonzero(good):
                t = tt[q]
                key = (int(ki[t]) + c0, vec_key(np.array([A[t], B[t], den2[t]])))
                if key in seen:
                    continue
                seen.add(key)
                out.append((int(ki[t]) + c0, [A[t], B[t]], [R[q]], int(den2[t])))
    return out


def p1_batch(u, d, m1):
    """Rows i: all alpha with R(alpha) = u - alpha d a sum of two independent rays (P1), with
    the two-term decompositions. By Note 6e, Lemma 6, R(alpha) = r + t has a Hermitian Pauli
    Q' (any X-part) and a sign with Pi' R(alpha) a ray different from 0 and R(alpha) and t in
    its fiber; Pi' R(alpha) = Pi' u - alpha Pi' d is a ray for finitely many alpha (Lemma 7)
    unless Pi' u, Pi' d are both multiples of one ray r_0, in which case t = (a - alpha b) t_0
    for t_0 in the fiber of r_0 and r = (u - a t_0) - alpha (d - b t_0) is a ray for finitely
    many alpha (Lemma 7 again) or for all alpha (a continuum, dependent, skipped). Every
    candidate alpha is then checked by the complete two-term enumeration of R(alpha)."""
    out = []
    P = get_paulis(m1)
    N1 = 1 << m1
    R3 = get_rank3(m1)
    for i in range(len(u)):
        if not (np.abs(d[i]) > 0.5).any() or proportional_exact(u[i][None, :], d[i][None, :])[0][0]:
            continue
        alphas = {}
        for a in range(N1):
            for b in range(N1):
                if a == 0 and b == 0:
                    continue
                su = gint(P.sigma(a, b, u[i])); sd = gint(P.sigma(a, b, d[i]))
                for eps in (1, -1):
                    pu = gint(u[i] + eps * su); pd = gint(d[i] + eps * sd)       # 2 Pi' u, 2 Pi' d
                    if not (np.abs(pd) > 0.5).any():
                        continue
                    if not proportional_exact(pu[None, :], pd[None, :])[0][0]:
                        for c in lemma7_candidates(pu, pd):
                            alphas[c] = True
                    else:
                        if not is_ray(pd[None, :], m1)[0]:
                            continue            # Pi' R(alpha) is a multiple of a non-ray: never a ray
                        f0 = int(np.flatnonzero(np.abs(pd) > 0.5)[0])
                        r0 = normalize_ray(pd)
                        A = pu[f0] / r0[f0]; B = pd[f0] / r0[f0]
                        for t0 in R3.T(r0 / 2, a, b, eps) * 2:
                            t0 = gint(t0)
                            uu = gint(2 * u[i] - A * t0); dd = gint(2 * d[i] - B * t0)
                            if not (np.abs(dd) > 0.5).any() or proportional_exact(uu[None, :], dd[None, :])[0][0]:
                                continue
                            for c in lemma7_candidates(uu, dd):
                                alphas[c] = True
        for (ar, ai, bq) in alphas:
            a = complex(ar, ai)
            R = gint(bq * u[i] - a * d[i])
            if not (np.abs(R) > 0.5).any():
                continue
            for den2, T2 in alldec(R, 2, m1):
                out.append((i, [a * den2], T2, bq * den2))
    return out


# ----------------------------------------------------------------------------- un-merging

def split_dec(T, n):
    N1 = 1 << (n - 1)
    out = []
    for t in T:
        t0, t1 = t[:N1], t[N1:]
        out.append((normalize_ray(t0) if (np.abs(t0) > 0.5).any() else None, t0, t1))
    return out


_U2CACHE = {}


def unmerge_U2_one(den, T, phi, n, add):
    """U2 on one decomposition: every invisible term c_d d is replaced by -c s_1 + c s_2 with
    s_i = |0> e + |1> v_i, v_2 - v_1 = kappa d, over all rays e and lift pairs."""
    parts = split_dec(T, n)
    m1 = n - 1
    for idx, (u, t0, t1) in enumerate(parts):
        if u is not None:
            continue
        dvec = t1
        key = ray_key(dvec)
        if key not in _U2CACHE:
            _U2CACHE[key] = u2_candidates(normalize_ray(dvec), m1)
        others = [T[q] for q in range(len(T)) if q != idx]
        for (e, v1, v2) in _U2CACHE[key]:
            diff = gint(v2 - v1)
            good, num, dnm = proportional_exact(dvec[None, :], diff[None, :])
            if not good[0]:
                continue
            cnum = num[0] * np.conj(dnm[0])
            den2 = int(round((dnm[0] * np.conj(dnm[0])).real))
            add(den * den2, [den2 * t for t in others] + [-cnum * unslice_top(e, v1), cnum * unslice_top(e, v2)])


def u2_candidates(d0, m1):
    """All (e, v1, v2): e a normalized ray on m1 qubits, v1 != v2 in Lifts(e), v2 - v1
    proportional to d0. Candidate first lifts f (as rays): d0; the fibers T(d0, Q, eps) for Q
    in Lag(d0) (second lift +-Q f); (1 +- iQ) d0 for Hermitian Q not in Lag(d0) (second lift
    +-iQ f); plus the pairs with v1 = 0 or v2 = 0. In each case e ranges over the Pauli orbit
    of f, and all lift pairs of f proportional to d0 are taken."""
    P = get_paulis(m1)
    N1 = 1 << m1
    R3 = get_rank3(m1)
    out = {}

    def push(e, v1, v2):
        out.setdefault((ray_key(e), vec_key(v1), vec_key(v2)), (e, gint(v1), gint(v2)))

    for e in pauli_orbit(d0, m1):
        for mu in ROOTS:
            v = gint(mu * d0)
            push(e, np.zeros(N1, dtype=complex), v)
            push(e, v, np.zeros(N1, dtype=complex))
    fs = {ray_key(d0): d0}
    for a in range(N1):
        for b in range(N1):
            if a == 0 and b == 0:
                continue
            sd = gint(P.sigma(a, b, d0))
            if np.max(np.abs(sd - d0)) < 0.5 or np.max(np.abs(sd + d0)) < 0.5:
                eps = 1 if np.max(np.abs(sd - d0)) < 0.5 else -1
                for t in R3.T(d0 / 2, a, b, eps) * 2:
                    t = normalize_ray(gint(t))
                    fs.setdefault(ray_key(t), t)
            else:
                for sgn in (1, -1):
                    t = normalize_ray(gint(d0 + sgn * 1j * sd))
                    fs.setdefault(ray_key(t), t)
    for f in fs.values():
        Lf = lifts(f, m1)
        orb = pauli_orbit(f, m1)
        for i1 in range(1, len(Lf)):
            diff = Lf - Lf[i1][None, :]
            good, _, _ = proportional_exact(np.broadcast_to(d0, diff.shape), diff)
            for i2 in np.flatnonzero(good):
                if i2 != i1:
                    for e in orb:
                        push(e, Lf[i1], Lf[i2])
    return list(out.values())


def closure_U1(col, phi, n):
    """U1 closure of the collector: for every decomposition with an invisible term c_d d and a
    visible ray u with lift v_u, every v' in Lifts(u) with v' - v_u = kappa d gives the terms
    (mu_u - c) s_u and c s_u', c = c_d / kappa, when mu_u - c != 0; iterated to a fixed point."""
    m1 = n - 1
    queue = list(col.found.values())
    while queue:
        den, T = queue.pop()
        parts = split_dec(T, n)
        inv = [q for q, (u, t0, t1) in enumerate(parts) if u is None]
        vis = [q for q, (u, t0, t1) in enumerate(parts) if u is not None]
        for qi in inv:
            dvec = parts[qi][2]
            for qv in vis:
                u, t0, t1 = parts[qv]
                f = int(np.flatnonzero(np.abs(u) > TOL)[0])
                mu = t0[f] / u[f]
                vu = gint(t1 / mu)
                L = lifts(u, m1)
                diff = L - vu[None, :]
                good, num, dnm = proportional_exact(np.broadcast_to(dvec, diff.shape), diff)
                for i2 in np.flatnonzero(good):
                    cnum = num[i2] * np.conj(dnm[i2])
                    den2 = int(round((dnm[i2] * np.conj(dnm[i2])).real))
                    new_mu = den2 * mu - cnum
                    if abs(new_mu) < 0.5:
                        continue
                    others = [den2 * T[q] for q in range(len(T)) if q not in (qi, qv)]
                    Tn = others + [new_mu * unslice_top(u, vu), cnum * unslice_top(u, L[i2])]
                    if col.add(den * den2, Tn):
                        queue.append(col.found[dec_key([gint(t) for t in Tn])])


# ----------------------------------------------------------------------------- records

def record(decs):
    out = []
    for den, T in decs:
        terms, coeffs = [], []
        for t in T:
            u = normalize_ray(t)
            f = int(np.flatnonzero(np.abs(u) > TOL)[0])
            c = t[f] / u[f] / den
            cf = (Fraction(c.real).limit_denominator(1 << 30), Fraction(c.imag).limit_denominator(1 << 30))
            assert abs(complex(float(cf[0]), float(cf[1])) - c) < 1e-9
            terms.append([u.real.astype(int).tolist(), u.imag.astype(int).tolist()])
            coeffs.append([str(cf[0]), str(cf[1])])
        out.append({"terms": terms, "coefficients": coeffs})
    return out


def ray_index(V, n):
    """Dictionary row index of each normalized ray in V (K, N); exact."""
    V = np.atleast_2d(V)
    D = get_dict(n)
    codes, ok, zero = normalize_codes_exact(V)
    assert ok.all() and not zero.any()
    hi, lo = encode_codes(codes)
    h = hash_pair(hi, lo)
    idx = np.searchsorted(D.h, h)
    idx = np.minimum(idx, len(D.h) - 1)
    out = np.full(len(V), -1, dtype=np.int64)
    for off in range(4):
        j = np.minimum(idx + off, len(D.h) - 1)
        hit = (D.h[j] == h) & (D.hi[j] == hi) & (D.lo[j] == lo) & (out < 0)
        out[hit] = j[hit]
    assert (out >= 0).all()
    return out


def compact_arrays(decs, n):
    """Compact exact form of a list of (den, T): term indices into the dictionary (count, k),
    scaled coefficients den c_j as Gaussian integers (count, k) and den (count,)."""
    k = len(decs[0][1])
    cnt = len(decs)
    idx = np.zeros((cnt, k), dtype=np.int64)
    cre = np.zeros((cnt, k), dtype=np.int64); cim = np.zeros((cnt, k), dtype=np.int64)
    dens = np.zeros(cnt, dtype=np.int64)
    for q, (den, T) in enumerate(decs):
        U = np.array([normalize_ray(t) for t in T])
        idx[q] = ray_index(U, n)
        for j, (t, u) in enumerate(zip(T, U)):
            f = int(np.flatnonzero(np.abs(u) > TOL)[0])
            c = t[f] / u[f]
            cre[q, j] = int(np.rint(c.real)); cim[q, j] = int(np.rint(c.imag))
        dens[q] = den
    return idx, cre, cim, dens


def expand_arrays(idx, cre, cim, dens, n):
    re, im = states(n)
    out = []
    for q in range(len(idx)):
        T = [(re[i].astype(float) + 1j * im[i].astype(float)) * complex(cre[q, j], cim[q, j]) for j, i in enumerate(idx[q])]
        out.append((int(dens[q]), T))
    return out


COMPACT_THRESHOLD = 200000


def load_record(path):
    """A slicedec record (JSON, or JSON header plus .npz payload when large), a one-up record,
    or an AllDec/chain record -> (header dict, list of (den, terms))."""
    rec = json.load(open(path))
    out = []
    if rec.get("payload"):
        z = np.load(os.path.join(os.path.dirname(path), rec["payload"]))
        assert rec["payload_sha256"] == hashlib.sha256(open(os.path.join(os.path.dirname(path), rec["payload"]), "rb").read()).hexdigest()
        return rec, expand_arrays(z["idx"], z["cre"], z["cim"], z["den"], rec["n"])
    for d in rec["decompositions"]:
        if isinstance(d, dict):
            fr = [(Fraction(cr), Fraction(ci)) for cr, ci in d["coefficients"]]
            den = common_denominator(fr)
            terms = [gint(complex(a * den, b * den) * (np.array(re_, dtype=float) + 1j * np.array(im_, dtype=float)))
                     for (re_, im_), (a, b) in zip(d["terms"], fr)]
            out.append((den, terms))
        else:
            vs = [g3b.vec_from_record(t) for t in d]
            out.append(exact_reconstruct(vs, sum(vs)))
    return rec, out


def write_record(name, k, n, decs, seconds, extra=None, path=None):
    out = {"target": name, "k": k, "n": n, "count": len(decs), "complete": True, "method": "slicedec",
           "seconds": round(seconds, 1)}
    if extra:
        out.update(extra)
    os.makedirs(RESULTS, exist_ok=True)
    fn = path or record_path(name, k)
    if len(decs) > COMPACT_THRESHOLD:
        idx, cre, cim, dens = compact_arrays(decs, n)
        pz = fn.replace(".json", ".npz")
        np.savez_compressed(pz, idx=idx, cre=cre, cim=cim, den=dens)
        out["payload"] = os.path.basename(pz)
        out["payload_sha256"] = hashlib.sha256(open(pz, "rb").read()).hexdigest()
        out["decompositions"] = []
    else:
        out["decompositions"] = record(decs)
    out["sha256"] = sr.sha(out)
    with open(fn, "w") as f:
        json.dump(out, f)
    return fn, out


# ----------------------------------------------------------------------------- controls

def cmd_planted(name, k, seed, count=3):
    """Planted controls at the slice level of NAME: random k-term decompositions whose base
    slice is the base slice of NAME (so that the same base lists serve) and whose other slice
    is random, of every configuration type reachable at this level: repeat-free bases with
    invisible terms, repeats of a visible ray (U1), a ray with two lifts of opposite
    coefficients (U2), and extra rays in the span (free parameters). Each planted
    decomposition must be listed by alldec on the planted vector."""
    rng = np.random.default_rng(seed)
    phi, n = g3b.target(name)
    phi = gint(phi)
    phi0, phi1 = top_slices(phi, n)
    m1 = n - 1
    N1 = 1 << m1
    blabel = base_name(name)
    re, im = states(m1)
    nstates = len(re)
    ok_all = True
    done = 0
    attempts = 0
    while done < count and attempts < 50 * count:
        attempts += 1
        kind = ["invisible", "U1", "U2", "extra"][attempts % 4]
        rho_p = int(rng.integers(1, k + 1))
        base = alldec(phi0, rho_p, m1, blabel)
        if not base:
            continue
        den0, T0 = base[int(rng.integers(len(base)))]
        U0 = [ray_coeff(T)[0] for T in T0]
        terms = []
        for T, u in zip(T0, U0):
            L = lifts(u, m1)
            v = L[int(rng.integers(len(L)))]
            f = int(np.flatnonzero(np.abs(u) > TOL)[0])
            c = T[f] / u[f]
            terms.append(c * unslice_top(u, v))
        nfree = k - rho_p
        if kind == "invisible" or nfree == 0:
            for _ in range(nfree):
                y = state_vec(m1, int(rng.integers(nstates)))
                terms.append(complex(rng.integers(1, 4), rng.integers(-2, 3)) * unslice_top(np.zeros(N1, complex), y))
        elif kind == "U1":
            # duplicate a visible ray with another lift; split its coefficient c = c1 + c2
            q = int(rng.integers(len(terms)))
            u = U0[q]
            L = lifts(u, m1)
            v2 = L[int(rng.integers(len(L)))]
            c = terms[q][int(np.flatnonzero(np.abs(u) > TOL)[0])] / u[int(np.flatnonzero(np.abs(u) > TOL)[0])]
            c2 = complex(rng.integers(1, 3), rng.integers(0, 2))
            if abs(c - c2) < 0.5:
                c2 += 1
            terms[q] = terms[q] * ((c - c2) / c)
            terms.append(c2 * unslice_top(u, v2))
            for _ in range(nfree - 1):
                y = state_vec(m1, int(rng.integers(nstates)))
                terms.append(complex(rng.integers(1, 4), rng.integers(-2, 3)) * unslice_top(np.zeros(N1, complex), y))
        elif kind == "U2":
            if nfree < 2:
                continue
            e = state_vec(m1, int(rng.integers(nstates)))
            L = lifts(e, m1)
            i1, i2 = rng.choice(len(L), size=2, replace=False)
            c = complex(rng.integers(1, 3), rng.integers(0, 2))
            terms.append(-c * unslice_top(e, L[i1])); terms.append(c * unslice_top(e, L[i2]))
            for _ in range(nfree - 2):
                y = state_vec(m1, int(rng.integers(nstates)))
                terms.append(complex(rng.integers(1, 4), rng.integers(-2, 3)) * unslice_top(np.zeros(N1, complex), y))
        else:
            # an extra ray w in span(U0): coefficients c_u - c beta_u on U0, c on w
            K = annihilator(U0)
            Pr, inspan = project_states(m1, K)
            keys0 = set(ray_key(u) for u in U0)
            extras = [state_vec(m1, i) for i in np.flatnonzero(inspan)]
            extras = [w for w in extras if ray_key(w) not in keys0]
            if not extras or nfree < 1:
                continue
            w = extras[int(rng.integers(len(extras)))]
            sol = solve_exact(U0, w)
            beta = [complex(float(a), float(b)) for a, b in sol[0]]
            c = complex(rng.integers(1, 3), rng.integers(0, 2))
            new = []
            for q, (T, u) in enumerate(zip(T0, U0)):
                f = int(np.flatnonzero(np.abs(u) > TOL)[0])
                cu = T[f] / u[f]
                lam = cu - c * beta[q]
                if abs(lam) < 1e-9:
                    break
                new.append(lam / cu * terms[q])
            else:
                Lw = lifts(w, m1)
                new.append(c * unslice_top(w, Lw[int(rng.integers(len(Lw)))]))
                terms = new
                for _ in range(nfree - 1):
                    y = state_vec(m1, int(rng.integers(nstates)))
                    terms.append(complex(rng.integers(1, 4), rng.integers(-2, 3)) * unslice_top(np.zeros(N1, complex), y))
            if len(terms) != k:
                continue
        if len(terms) != k:
            continue
        # make everything Gaussian-integer and check validity of the plant
        fr = [[(Fraction(x.real).limit_denominator(1 << 20), Fraction(x.imag).limit_denominator(1 << 20)) for x in t] for t in terms]
        den = 1
        for ft in fr:
            dd = common_denominator(ft); den = den * dd // math.gcd(den, dd)
        T = [frac_to_gint_scaled(ft, den) for ft in fr]
        psi = sum(T)
        if not is_ray(np.array(T), n).all() or not independent(T):
            continue
        # the planted vector psi has base slice den * phi0 by construction
        assert np.max(np.abs(psi[:N1] - den * phi0)) < 0.5
        # alldec on psi / den is not integral in general; use psi itself (scaled target): the
        # recursion needs base-slice decompositions of den*phi0, which are those of phi0 scaled
        t0 = time.time()
        decs = alldec(psi, k, n, "")
        keys = set(dec_key(TT) for _, TT in decs)
        hit = dec_key(T) in keys
        ok_all &= hit
        print(f"  planted {kind} control {done} (seed {seed}, rho'={rho_p}, {len(decs)} decompositions of the planted "
              f"vector, {time.time() - t0:.0f}s): planted recovered: {hit}", flush=True)
        done += 1
    print(f"planted controls for {name} k={k}: {done} planted, all recovered: {ok_all}")
    return 0 if ok_all and done == count else 1


def cmd_selftest():
    """Exact ray test against the dictionary test; lifts count; lift-difference lemma on random
    pairs of lifts; hash join; P2 on planted two-parameter rows; Lemma 7 on planted rows."""
    rng = np.random.default_rng(5)
    for n in (3, 4, 5):
        re, im = states(n)
        idx = rng.integers(0, len(re), size=500)
        V = (re[idx].astype(float) + 1j * im[idx].astype(float)) * (2 - 1j)
        assert is_ray(V, n).all()
        W = V.copy()
        for r in range(len(W)):
            j = int(rng.choice(np.flatnonzero(np.abs(W[r]) > TOL)))
            W[r, j] *= (1 + 1j)
        D = get_dict(n)
        assert (is_ray(W, n) == D.is_stab(W)).all()
        print(f"n={n}: exact ray test agrees with the dictionary test on 500 states and 500 perturbations")
    n = 4
    re, im = states(n)
    bad = 0
    for _ in range(300):
        u = state_vec(n, int(rng.integers(len(re))))
        L = lifts(u, n)
        i1, i2 = rng.choice(len(L), size=2, replace=False)
        d = gint(L[i2] - L[i1])
        if (np.abs(d) > 0.5).any() and not is_ray(d[None, :], n)[0]:
            bad += 1
    print(f"lift-difference lemma on 300 random lift pairs (n=4): {bad} violations")
    assert bad == 0
    # Lemma 7 planted
    bad = 0
    for _ in range(200):
        t = state_vec(n, int(rng.integers(len(re)))) * complex(rng.integers(1, 4), rng.integers(0, 3))
        d = state_vec(n, int(rng.integers(len(re)))) - state_vec(n, int(rng.integers(len(re)))) * 2
        al = complex(rng.integers(-3, 4), rng.integers(-2, 3)) / 2
        u = gint(2 * (t + al * d)); dd = gint(2 * d)
        if not (np.abs(dd) > 0.5).any() or proportional_exact(u[None, :], dd[None, :])[0][0]:
            continue
        sols = lemma7_batch(u[None, :], dd[None, :], n)
        hit = any(abs(a[0] / den2 - al) < 1e-9 for _, a, _, den2 in sols)
        bad += 0 if hit else 1
    print(f"Lemma 7 recovers the planted parameter on planted rows: {bad} misses")
    assert bad == 0
    # P2 planted
    bad = 0
    for _ in range(100):
        t = state_vec(n, int(rng.integers(len(re)))) * complex(rng.integers(1, 3), rng.integers(0, 2))
        d1 = state_vec(n, int(rng.integers(len(re)))) + state_vec(n, int(rng.integers(len(re))))
        d2 = state_vec(n, int(rng.integers(len(re)))) - 2 * state_vec(n, int(rng.integers(len(re))))
        al = complex(rng.integers(-2, 3), rng.integers(-1, 2)); be = complex(rng.integers(-2, 3), rng.integers(-1, 2))
        if rank_exact([d1, d2]) < 2:
            continue
        u = gint(t + al * d1 + be * d2)
        sols = p2_batch(u[None, :], gint(d1)[None, :], gint(d2)[None, :], n)
        hit = any(abs(a[0] / den2 - al) < 1e-9 and abs(a[1] / den2 - be) < 1e-9 for _, a, _, den2 in sols)
        if not hit:
            # the planted point may lie on a continuum (dependent); check that case explicitly
            cont = rank_exact([t, d1, d2]) < 3
            bad += 0 if cont else 1
    print(f"P2 recovers the planted parameters on planted rows: {bad} misses")
    assert bad == 0
    # P1 planted on 3 qubits
    n = 3
    re, im = states(n)
    bad = 0
    for _ in range(40):
        r = state_vec(n, int(rng.integers(len(re)))) * complex(rng.integers(1, 3), 0)
        s = state_vec(n, int(rng.integers(len(re)))) * complex(1, rng.integers(0, 2))
        d = state_vec(n, int(rng.integers(len(re)))) + 1j * state_vec(n, int(rng.integers(len(re))))
        al = complex(rng.integers(-2, 3), rng.integers(-1, 2))
        if rank_exact([r, s]) < 2 or not (np.abs(d) > 0.5).any():
            continue
        u = gint(r + s + al * d)
        if proportional_exact(u[None, :], gint(d)[None, :])[0][0]:
            continue
        sols = p1_batch(u[None, :], gint(d)[None, :], n)
        hit = any(abs(a[0] / den2 - al) < 1e-9 for _, a, _, den2 in sols)
        if not hit:
            cont = rank_exact([r, s, d]) < 3
            bad += 0 if cont else 1
    print(f"P1 recovers the planted parameter on planted rows (n=3): {bad} misses")
    assert bad == 0
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1]
    args = [a for a in sys.argv[2:] if not a.startswith("--")]
    for a in sys.argv[2:]:
        if a.startswith("--workers="):
            _WORKERS = int(a.split("=")[1])
        if a.startswith("--shard="):
            i, kk = a.split("=")[1].split("/")
            _SHARD = (int(i), int(kk))
        if a == "--sym":
            _SYM = True
    if cmd == "run":
        name, k = args[0], int(args[1])
        phi, n = g3b.target(name)
        t0 = time.time()
        _NO_RECORD = (name, k)
        decs = alldec(gint(phi), k, n, name) if not _SHARD else alldec_shard(gint(phi), k, n, name)
        extra = {"shard": list(_SHARD)} if _SHARD else None
        path = os.path.join(RESULTS, f"slicedec_{name}_k{k}_shard_{_SHARD[0]}_of_{_SHARD[1]}.json") if _SHARD else None
        fn, out = write_record(name, k, n, decs, time.time() - t0, extra, path)
        if _SHARD:
            out["complete"] = False
        print(f"{name} k={k}: {len(decs)} decompositions; written {os.path.basename(fn)} sha256 {out['sha256'][:16]} "
              f"({time.time() - t0:.1f}s)")
    elif cmd == "merge":
        name, k, kk = args[0], int(args[1]), int(args[2])
        phi, n = g3b.target(name)
        phi = gint(phi)
        col = Collector(phi, n)
        shas = []
        secs = 0.0
        for i in range(kk):
            p = os.path.join(RESULTS, f"slicedec_{name}_k{k}_shard_{i}_of_{kk}.json")
            rec, decs = load_record(p)
            assert rec["shard"] == [i, kk]
            shas.append(rec["sha256"]); secs += rec["seconds"]
            for den, T in decs:
                col.add(den, T)
        before = len(col.found)
        closure_U1(col, phi, n)
        decs = list(col.found.values())
        fn, out = write_record(name, k, n, decs, secs, {"shards": shas, "u1_closure_added": len(decs) - before})
        print(f"{name} k={k}: merged {kk} shards, {before} -> {len(decs)} after the U1 closure; written "
              f"{os.path.basename(fn)} sha256 {out['sha256'][:16]}; {secs / 3600:.2f} CPU-h in the shards")
    elif cmd == "compare":
        a = load_record(args[0])[1]
        b = load_record(args[1])[1]
        ka = set(dec_key(T) for _, T in a)
        kb = set(dec_key(T) for _, T in b)
        print(f"{os.path.basename(args[0])}: {len(ka)}; {os.path.basename(args[1])}: {len(kb)}; "
              f"common {len(ka & kb)}, only first {len(ka - kb)}, only second {len(kb - ka)}")
        raise SystemExit(0 if ka == kb else 1)
    elif cmd == "planted":
        raise SystemExit(cmd_planted(args[0], int(args[1]), int(args[2]), int(args[3]) if len(args) > 3 else 3))
    elif cmd == "selftest":
        raise SystemExit(cmd_selftest())
    else:
        raise SystemExit(f"unknown command {cmd}")
