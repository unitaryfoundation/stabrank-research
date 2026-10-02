"""Common tools for the W-state computations (attacks/round3-W/04-computation.md).

Reduced problem: t_m = 1_{|y| <= 1} on F_2^m, support B = {0, e_1, ..., e_m}; chi(W_{m+1}) = chi(t_m).
Point y in F_2^m is encoded as the integer sum_i y_i 2^i; subsets of F_2^m as Python ints (bit y set <=> y in set)
and, for vectorised work, as packed uint64 arrays.

Stabilizer states: s = 2^{-d/2} 1_A i^{phi}, A = p + V affine of dim d, and in affine coordinates z in F_2^d
    phi(z) = alpha(z) + 2 Q(z) mod 4,  alpha in RM(1,d) (affine functional, value in {0,1}), Q in RM(2,d).
(The usual i^{l.z}(-1)^{q(z)} form: write l = l0 + 2 l1; the integer sum l0.z = (l0.z mod 2) + 2 e_2(l0 * z)
and e_2 is quadratic, so it is absorbed in Q.  Conversely every (alpha, Q) is a stabilizer phase.)
"""
import itertools
import numpy as np


# ---------------------------------------------------------------- bit tricks
def popcount(x):
    return bin(x).count("1")


def mask_to_points(mask, D):
    return [y for y in range(D) if (mask >> y) & 1]


def points_to_mask(pts):
    m = 0
    for y in pts:
        m |= 1 << int(y)
    return m


def mask_to_bool(mask, D):
    return np.array([(mask >> y) & 1 for y in range(D)], dtype=bool)


def bool_to_mask(b):
    return points_to_mask(np.nonzero(b)[0])


def masks_to_packed(masks, D):
    """list of ints -> (N, w) uint64 with w = ceil(D/64)."""
    w = (D + 63) // 64
    out = np.zeros((len(masks), w), dtype=np.uint64)
    for k, msk in enumerate(masks):
        for j in range(w):
            out[k, j] = np.uint64((msk >> (64 * j)) & ((1 << 64) - 1))
    return out


def int_to_packed(mask, D):
    return masks_to_packed([mask], D)[0]


# ---------------------------------------------------------------- F_2^m geometry
def B_mask(m):
    return 1 | sum(1 << (1 << i) for i in range(m))


def B_points(m):
    return [0] + [1 << i for i in range(m)]


def rref_bases(m, d):
    """All d-dim linear subspaces of F_2^m as lists of d basis ints (RREF, pivots = lowest set bit... we use
    pivot at column pivots[r]); returns list of (pivots, rows)."""
    out = []
    for pivots in itertools.combinations(range(m), d):
        free = [(r, c) for r in range(d) for c in range(m) if c > pivots[r] and c not in pivots]
        for bits in itertools.product([0, 1], repeat=len(free)):
            rows = [1 << p for p in pivots]
            for (r, c), b in zip(free, bits):
                if b:
                    rows[r] |= 1 << c
            out.append((list(pivots), rows))
    return out


class Affine:
    """Affine subspace p + span(rows) of F_2^m with RREF rows (pivot columns `pivots`), p has zero pivot bits."""
    __slots__ = ("m", "d", "p", "rows", "pivots", "mask", "pts", "idx")

    def __init__(self, m, p, rows, pivots):
        self.m, self.d, self.p, self.rows, self.pivots = m, len(rows), p, rows, pivots
        pts = []
        for zbits in range(1 << self.d):
            y = p
            for k in range(self.d):
                if (zbits >> k) & 1:
                    y ^= rows[k]
            pts.append(y)
        self.pts = np.array(pts, dtype=np.int64)          # pts[zbits] = point with local coords z
        self.mask = points_to_mask(pts)
        self.idx = {int(y): zb for zb, y in enumerate(pts)}

    def coords(self, y):
        """local coordinates z (as bit-int) of ambient point y in A."""
        return self.idx[int(y)]

    def Z(self):
        """(2^d, d) uint8 local coordinate matrix, row zbits."""
        zb = np.arange(1 << self.d)
        return ((zb[:, None] >> np.arange(self.d)[None, :]) & 1).astype(np.uint8)


def affine_subspaces(m):
    """All affine subspaces of F_2^m (all dimensions), as Affine objects."""
    out = []
    for d in range(m + 1):
        bases = rref_bases(m, d) if d > 0 else [([], [])]
        for pivots, rows in bases:
            nonpiv = [c for c in range(m) if c not in pivots]
            for abits in itertools.product([0, 1], repeat=len(nonpiv)):
                p = 0
                for c, b in zip(nonpiv, abits):
                    if b:
                        p |= 1 << c
                out.append(Affine(m, p, rows, pivots))
    return out


def affine_hull_mask(pts, m):
    """mask of the affine hull of a list of points."""
    pts = list(pts)
    if not pts:
        return 0
    p = pts[0]
    basis = []  # row-reduced over F_2
    for y in pts[1:]:
        v = y ^ p
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    hull = [p]
    for b in basis:
        hull = hull + [h ^ b for h in hull]
    return points_to_mask(hull)


# ---------------------------------------------------------------- symmetry group S_{m+1} of B
def symmetry_generators(m):
    """Point permutations (arrays of length 2^m) generating the affine symmetry group of B (~ S_{m+1})."""
    D = 1 << m
    ys = np.arange(D)
    gens = []
    for i in range(m - 1):  # swap coordinates i, i+1
        bi = (ys >> i) & 1
        bj = (ys >> (i + 1)) & 1
        gens.append(ys ^ (bi << i) ^ (bj << (i + 1)) ^ (bj << i) ^ (bi << (i + 1)))
    # tau: y -> y xor e_0 * (1 xor parity(y_1..y_{m-1}))   swaps 0 <-> e_0
    par = np.zeros(D, dtype=np.int64)
    for j in range(1, m):
        par ^= (ys >> j) & 1
    gens.append(ys ^ ((1 ^ par) << 0))
    return gens


def orbits_under(gens, masks, D):
    """Union-find orbits of subsets (list of int masks, must be closed under gens) -> orbit id per element."""
    index = {msk: k for k, msk in enumerate(masks)}
    N = len(masks)
    parent = list(range(N))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    B = np.zeros((N, D), dtype=bool)
    for k, msk in enumerate(masks):
        B[k] = mask_to_bool(msk, D)
    for g in gens:
        # image of set S under permutation g: {g[y] : y in S}
        img = np.zeros_like(B)
        img[:, g] = B
        for k in range(N):
            j = index[bool_to_mask(img[k])]
            ra, rb = find(k), find(j)
            if ra != rb:
                parent[ra] = rb
    roots = [find(k) for k in range(N)]
    ids = {}
    out = np.zeros(N, dtype=np.int64)
    for k, r in enumerate(roots):
        out[k] = ids.setdefault(r, len(ids))
    return out


# ---------------------------------------------------------------- GF(2) linear algebra
def gf2_solve(A, b):
    """Solve A x = b over GF(2). A: (n_eq, n_var) uint8, b: (n_eq,) uint8.
    Returns (x0, K) with x0 a particular solution and K (k, n_var) a kernel basis, or None if inconsistent."""
    A = np.array(A, dtype=np.uint8) % 2
    b = np.array(b, dtype=np.uint8) % 2
    n_eq, n_var = A.shape
    M = np.concatenate([A, b[:, None]], axis=1)
    pivcols = []
    r = 0
    for c in range(n_var):
        if r >= n_eq:
            break
        rows = np.nonzero(M[r:, c])[0]
        if len(rows) == 0:
            continue
        pr = r + rows[0]
        if pr != r:
            M[[r, pr]] = M[[pr, r]]
        others = np.nonzero(M[:, c])[0]
        others = others[others != r]
        M[others] ^= M[r]
        pivcols.append(c)
        r += 1
    # inconsistency: zero row with rhs 1
    if r < n_eq and M[r:, n_var].any():
        return None
    x0 = np.zeros(n_var, dtype=np.uint8)
    for i, c in enumerate(pivcols):
        x0[c] = M[i, n_var]
    free = [c for c in range(n_var) if c not in set(pivcols)]
    K = np.zeros((len(free), n_var), dtype=np.uint8)
    for t, f in enumerate(free):
        K[t, f] = 1
        for i, c in enumerate(pivcols):
            K[t, c] = M[i, f]
    return x0, K


def gf2_rank(A):
    A = np.array(A, dtype=np.uint8) % 2
    n_eq, n_var = A.shape
    r = 0
    for c in range(n_var):
        if r >= n_eq:
            break
        rows = np.nonzero(A[r:, c])[0]
        if len(rows) == 0:
            continue
        pr = r + rows[0]
        if pr != r:
            A[[r, pr]] = A[[pr, r]]
        others = np.nonzero(A[:, c])[0]
        others = others[others != r]
        A[others] ^= A[r]
        r += 1
    return r


def gf2_all_solutions(x0, K, cap=None):
    """All x0 + span(K) as (2^k, n_var) uint8 (k = rows of K). cap: return None if 2^k > cap."""
    k = K.shape[0]
    if cap is not None and (1 << k) > cap:
        return None
    if k == 0:
        return x0[None, :].copy()
    combos = ((np.arange(1 << k)[:, None] >> np.arange(k)[None, :]) & 1).astype(np.uint8)
    return (x0[None, :] + combos @ K) % 2


# ---------------------------------------------------------------- stabilizer phases on an affine subspace
class PhaseSpace:
    """Feature matrices for RM(1,d) and RM(2,d) on the points of an Affine A (rows in local-coordinate order)."""

    def __init__(self, A):
        self.A = A
        d = A.d
        Z = A.Z()
        n = Z.shape[0]
        self.F1 = np.concatenate([np.ones((n, 1), np.uint8), Z], axis=1)          # (2^d, 1+d)
        pairs = list(itertools.combinations(range(d), 2))
        quad = np.stack([Z[:, i] * Z[:, j] for (i, j) in pairs], axis=1) if pairs else np.zeros((n, 0), np.uint8)
        self.F2 = np.concatenate([self.F1, quad], axis=1)                        # (2^d, 1+d+C(d,2))
        self.n1, self.n2 = self.F1.shape[1], self.F2.shape[1]

    def phi_from(self, alpha, Q):
        """alpha: (n1,) uint8 coefficients, Q: (n2,) -> phi values (2^d,) int8 in Z_4 (local order)."""
        a = (self.F1 @ alpha.astype(np.int64)) % 2
        q = (self.F2 @ Q.astype(np.int64)) % 2
        return ((a + 2 * q) % 4).astype(np.int8)

    def solve_prescribed(self, zidx, v, cap=None):
        """All phi in Q(A) with phi(z) = v (Z_4) at local indices zidx. Returns (K, phis) list of value arrays (2^d,)
        or None (if > cap solutions). Empty zidx -> all phases (with cap)."""
        zidx = np.asarray(zidx, dtype=np.int64)
        v = np.asarray(v, dtype=np.int64) % 4
        sol1 = gf2_solve(self.F1[zidx], v % 2) if len(zidx) else (np.zeros(self.n1, np.uint8), np.eye(self.n1, dtype=np.uint8))
        if sol1 is None:
            return []
        alphas = gf2_all_solutions(*sol1, cap=cap)
        if alphas is None:
            return None
        out = []
        F2z = self.F2[zidx]
        for alpha in alphas:
            a_all = (self.F1 @ alpha.astype(np.int64)) % 2
            rhs = ((v - a_all[zidx]) % 4)
            assert (rhs % 2 == 0).all()
            sol2 = gf2_solve(F2z, rhs // 2) if len(zidx) else (np.zeros(self.n2, np.uint8), np.eye(self.n2, dtype=np.uint8))
            if sol2 is None:
                continue
            Qs = gf2_all_solutions(*sol2, cap=None if cap is None else cap)
            if Qs is None:
                return None
            q_all = (Qs.astype(np.int64) @ self.F2.T.astype(np.int64)) % 2      # (nQ, 2^d)
            phis = ((a_all[None, :] + 2 * q_all) % 4).astype(np.int8)
            out.append(phis)
            if cap is not None and sum(o.shape[0] for o in out) > cap:
                return None
        return np.concatenate(out) if out else []

    def quadratic_form_restrictions(self):
        """(C(m,2), 2^d) uint8: values on A (local order) of the ambient quadratic forms y_i y_j (the diagonal
        Clifford symmetries of t_m), i.e. the subspace V_A of RM(2,d) to quotient by for the root term."""
        A = self.A
        m = A.m
        pts = A.pts
        rows = []
        for i in range(m):
            for j in range(i + 1, m):
                rows.append((((pts >> i) & 1) * ((pts >> j) & 1)).astype(np.uint8))
        return np.array(rows, dtype=np.uint8) if rows else np.zeros((0, len(pts)), np.uint8)

    def root_phases(self, use_symmetry=True):
        """Representatives of Q(A) modulo global constant and (if use_symmetry) modulo the ambient quadratic
        forms (-1)^{q(y)}; returns (N, 2^d) int8 phase arrays with phi(z=0) = 0."""
        d = self.A.d
        # alpha with alpha(0)=0: coefficients (0, a)
        alphas = np.zeros(((1 << d), self.n1), np.uint8)
        alphas[:, 1:] = ((np.arange(1 << d)[:, None] >> np.arange(d)[None, :]) & 1)
        # Q modulo constants and modulo V_A: work with value vectors on A
        F2 = self.F2  # columns are basis value-vectors of RM(2,d): const, z_i, z_i z_j
        basisQ = F2[:, 1:].T.astype(np.uint8)   # (d + C(d,2), 2^d), all vanish at z=0
        if use_symmetry:
            V = self.quadratic_form_restrictions()
            # make them vanish at z=0 (subtract constant): v -> v xor v[0]
            V = V ^ V[:, [0]]
        else:
            V = np.zeros((0, basisQ.shape[1]), np.uint8)
        # complement of span(V) in span(basisQ): greedily add basis vectors that increase rank
        cur = [v for v in V if v.any()]
        comp = []
        rk = gf2_rank(np.array(cur)) if cur else 0
        for b in basisQ:
            r2 = gf2_rank(np.array(cur + [b]))
            if r2 > rk:
                cur.append(b)
                comp.append(b)
                rk = r2
        comp = np.array(comp, dtype=np.uint8) if comp else np.zeros((0, basisQ.shape[1]), np.uint8)
        k = comp.shape[0]
        combos = ((np.arange(1 << k)[:, None] >> np.arange(k)[None, :]) & 1).astype(np.uint8)
        q_vals = (combos @ comp) % 2 if k else np.zeros((1, basisQ.shape[1]), np.uint8)   # (2^k, 2^d)
        a_vals = (alphas @ self.F1.T) % 2                                                 # (2^d, 2^d)
        phis = (a_vals[:, None, :].astype(np.int64) + 2 * q_vals[None, :, :]) % 4
        return phis.reshape(-1, phis.shape[-1]).astype(np.int8)


# ---------------------------------------------------------------- state vectors
def state_vector(A, phi, D):
    """Full vector in C^D of 2^{-d/2} 1_A i^{phi} (phi in local order)."""
    v = np.zeros(D, dtype=np.complex128)
    v[A.pts] = (1j) ** phi.astype(np.int64) / np.sqrt(2.0 ** A.d)
    return v


def is_stabilizer_vector(v, m, tol=1e-9):
    """Check that v is proportional to a stabilizer state: support affine, constant modulus, phase in Q(A)."""
    D = 1 << m
    supp = np.nonzero(np.abs(v) > tol)[0]
    if len(supp) == 0:
        return False
    hull = affine_hull_mask(supp, m)
    if popcount(hull) != len(supp):
        return False
    mod = np.abs(v[supp])
    if np.abs(mod - mod[0]).max() > tol:
        return False
    ph = v[supp] / v[supp[0]]
    # phases must be 4th roots of unity
    ang = np.angle(ph) / (np.pi / 2)
    if np.abs(ang - np.round(ang)).max() > 1e-7:
        return False
    return True
