"""Exact stabilizer-state tools for the slice-and-lift chain certificate.

Vectors on m qubits are Gaussian-integer arrays of shape (2**m, 2) (real,
imaginary parts, int64).  Qubit j (1-based) is bit j-1 of the index, so
qubit 1 is the least significant bit.  Everything in a decision path is
exact: modular arithmetic is used only to generate candidates, which are
then confirmed over Q(i) with Fractions.
"""
import itertools, hashlib, json, sys, time
from fractions import Fraction
import numpy as np

# ----------------------------------------------------------------- basics
def ipow(k):
    return [(1, 0), (0, 1), (-1, 0), (0, -1)][k % 4]

def N_formula(n):
    r = 2 ** n
    for j in range(1, n + 1):
        r *= 2 ** j + 1
    return r

def gen_stab(n):
    """All stabilizer states on n qubits, canonical form of Equation
    (canonical): affine support x0 + W F_2^d, phase i^{<l,y>} (-1)^{q(y)}.
    Rows of W are enumerated as reduced echelon bases, x0 with zeros at
    the pivot positions, so every (subspace, coset) appears once; for a
    fixed basis distinct (l, q) give distinct phase functions.  The count
    is checked against N_n by the caller."""
    N = 2 ** n
    out = []
    for d in range(0, n + 1):
        for pivots in itertools.combinations(range(n), d):
            free_pos = [[c for c in range(n) if c > pivots[r] and c not in pivots]
                        for r in range(d)]
            nfree = sum(len(f) for f in free_pos)
            for bits in itertools.product((0, 1), repeat=nfree):
                rows = []
                k = 0
                for r in range(d):
                    v = 1 << pivots[r]
                    for c in free_pos[r]:
                        if bits[k]:
                            v |= 1 << c
                        k += 1
                    rows.append(v)
                nonpiv = [c for c in range(n) if c not in pivots]
                for xb in itertools.product((0, 1), repeat=len(nonpiv)):
                    x0 = 0
                    for c, bb in zip(nonpiv, xb):
                        if bb:
                            x0 |= 1 << c
                    pts = []
                    for y in range(2 ** d):
                        x = x0
                        for r in range(d):
                            if (y >> r) & 1:
                                x ^= rows[r]
                        pts.append(x)
                    pairs = list(itertools.combinations(range(d), 2))
                    for l in itertools.product(range(4), repeat=d):
                        for q in itertools.product((0, 1), repeat=len(pairs)):
                            v = np.zeros((N, 2), dtype=np.int64)
                            for y in range(2 ** d):
                                ph = sum(l[r] for r in range(d) if (y >> r) & 1)
                                ph += 2 * sum(q[t] for t, (i, j) in enumerate(pairs)
                                              if (y >> i) & 1 and (y >> j) & 1)
                                v[pts[y]] = ipow(ph)
                            out.append(v)
    arr = np.array(out, dtype=np.int64)
    return arr

def normalize(V):
    """Projective normalization of Gaussian-integer vectors (rows of V,
    shape (M, N, 2)): divide by the first nonzero entry.  Exact only when
    every entry is a unit multiple of that entry; returns (normalized,
    ok mask) where ok says every entry is 0 or has the same modulus and
    the division is exact."""
    V = np.asarray(V, dtype=np.int64)
    M, N, _ = V.shape
    nz = (V[..., 0] != 0) | (V[..., 1] != 0)
    first = np.argmax(nz, axis=1)
    hasnz = nz.any(axis=1)
    f = V[np.arange(M), first]            # (M, 2)
    fr, fi = f[:, 0:1], f[:, 1:2]
    mod2 = fr * fr + fi * fi              # (M, 1)
    e2 = V[..., 0] ** 2 + V[..., 1] ** 2  # (M, N)
    ok = hasnz & (((e2 == 0) | (e2 == mod2)).all(axis=1))
    # entry / f = entry * conj(f) / |f|^2
    re = V[..., 0] * fr + V[..., 1] * fi
    im = V[..., 1] * fr - V[..., 0] * fi
    safe = np.where(mod2 == 0, 1, mod2)
    exact = ((re % safe) == 0).all(axis=1) & ((im % safe) == 0).all(axis=1)
    ok &= exact
    out = np.stack([re // safe, im // safe], axis=-1)
    return out, ok

def keys_of(V):
    """Byte keys of exactly normalized rows."""
    V = np.ascontiguousarray(V.astype(np.int16))
    return [r.tobytes() for r in V.reshape(V.shape[0], -1)]

class Dict:
    def __init__(self, n):
        self.n = n
        self.S = gen_stab(n)
        assert self.S.shape[0] == N_formula(n), (self.S.shape, N_formula(n))
        Sn, ok = normalize(self.S)
        assert ok.all()
        self.S = Sn
        self.keys = keys_of(self.S)
        assert len(set(self.keys)) == len(self.keys), "duplicate states"
        self.index = {k: i for i, k in enumerate(self.keys)}

    def lookup(self, v):
        """Index of the stabilizer state proportional to v, or -1."""
        vn, ok = normalize(v[None])
        if not ok[0]:
            return -1
        return self.index.get(keys_of(vn)[0], -1)

# ------------------------------------------------- exact Q(i) arithmetic
class QI:
    __slots__ = ("r", "i")
    def __init__(self, r, i=0):
        self.r = Fraction(r); self.i = Fraction(i)
    def __add__(s, o): return QI(s.r + o.r, s.i + o.i)
    def __sub__(s, o): return QI(s.r - o.r, s.i - o.i)
    def __neg__(s): return QI(-s.r, -s.i)
    def __mul__(s, o): return QI(s.r * o.r - s.i * o.i, s.r * o.i + s.i * o.r)
    def inv(s):
        d = s.r * s.r + s.i * s.i
        return QI(s.r / d, -s.i / d)
    def __truediv__(s, o): return s * o.inv()
    def iszero(s): return s.r == 0 and s.i == 0
    def __eq__(s, o): return s.r == o.r and s.i == o.i
    def __hash__(s): return hash((s.r, s.i))
    def __repr__(s): return f"({s.r}+{s.i}i)"

def to_qi_rows(V):
    return [[QI(int(a), int(b)) for a, b in row] for row in V]

def solve_exact(cols, target):
    """Solve target = sum_j c_j cols[j] over Q(i).  cols: list of vectors
    (lists of QI) ; returns (coeffs, independent) with coeffs None if
    inconsistent.  independent tells whether the cols are independent."""
    k = len(cols); N = len(target)
    # augmented matrix N x (k+1)
    A = [[cols[j][x] for j in range(k)] + [target[x]] for x in range(N)]
    piv_cols = []
    row = 0
    for c in range(k):
        p = None
        for rr in range(row, N):
            if not A[rr][c].iszero():
                p = rr; break
        if p is None:
            continue
        A[row], A[p] = A[p], A[row]
        inv = A[row][c].inv()
        A[row] = [a * inv for a in A[row]]
        for rr in range(N):
            if rr != row and not A[rr][c].iszero():
                f = A[rr][c]
                A[rr] = [a - f * b for a, b in zip(A[rr], A[row])]
        piv_cols.append(c)
        row += 1
    independent = (len(piv_cols) == k)
    # consistency: rows beyond rank must have zero target
    for rr in range(row, N):
        if not A[rr][k].iszero():
            return None, independent
    coeffs = [QI(0)] * k
    for r_, c in enumerate(piv_cols):
        coeffs[c] = A[r_][k]
    return coeffs, independent

# ------------------------------------------------- modular quotient method
P = 1000000009          # prime, 1 mod 4
def find_iota(p):
    for g in range(2, 100):
        x = pow(g, (p - 1) // 4, p)
        if (x * x) % p == p - 1:
            return x
    raise RuntimeError
IOTA = find_iota(P)

def to_fp(V):
    """Gaussian integers -> F_p via i -> IOTA."""
    return (V[..., 0] % P + (V[..., 1] % P) * IOTA) % P

def rref_mod(M):
    """RREF of a small matrix over F_p (Python ints).  Returns (R, pivots)."""
    M = [[int(x) % P for x in row] for row in M]
    rows, cols = len(M), len(M[0])
    piv = []
    r = 0
    for c in range(cols):
        p = None
        for rr in range(r, rows):
            if M[rr][c]:
                p = rr; break
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = pow(M[r][c], P - 2, P)
        M[r] = [(x * inv) % P for x in M[r]]
        for rr in range(rows):
            if rr != r and M[rr][c]:
                f = M[rr][c]
                M[rr] = [(x - f * y) % P for x, y in zip(M[rr], M[r])]
        piv.append(c)
        r += 1
        if r == rows:
            break
    return M[:r], piv

def modinv_vec(a):
    """Vectorized modular inverse by Fermat (a nonzero)."""
    a = a.astype(np.int64) % P
    res = np.ones_like(a)
    e = P - 2
    base = a.copy()
    while e:
        if e & 1:
            res = (res * base) % P
        base = (base * base) % P
        e >>= 1
    return res

def quotient_candidates(Dp, Wrows):
    """Images of the dictionary rows Dp (M x N over F_p) modulo the row
    space of Wrows (list of F_p rows).  Returns (zero_idx, groups) where
    groups is a list of index arrays with proportional nonzero images."""
    R, piv = rref_mod(Wrows)
    k = len(piv)
    Rm = np.array(R, dtype=np.int64)              # k x N
    coef = Dp[:, piv]                             # M x k
    img = Dp.copy()
    for t in range(k):
        img = (img - (coef[:, t:t + 1] * Rm[t:t + 1, :]) % P) % P
    keep = [c for c in range(Dp.shape[1]) if c not in piv]
    img = img[:, keep]
    nz = img != 0
    hasnz = nz.any(axis=1)
    zero_idx = np.nonzero(~hasnz)[0]
    idx = np.nonzero(hasnz)[0]
    img = img[idx]
    first = np.argmax(img != 0, axis=1)
    f = img[np.arange(len(idx)), first]
    img = (img * modinv_vec(f)[:, None]) % P
    # exact grouping by full row bytes
    kb = [r.tobytes() for r in np.ascontiguousarray(img.astype(np.int64))]
    d = {}
    for i, kk in zip(idx, kb):
        d.setdefault(kk, []).append(int(i))
    groups = [g for g in d.values() if len(g) >= 2]
    return zero_idx, groups, len(piv)

def enumerate_decs(D, phi, k, log=None, subsets=None):
    """All decompositions of phi into k independent stabilizer states of
    the dictionary D with nonzero coefficients, as a dict
    sorted-index-tuple -> exact coefficient list.  Complete by the
    quotient argument: for every (k-2)-subset S of a decomposition,
    S u {phi} is independent and the two remaining terms have
    proportional (possibly both zero) images modulo span(S u {phi})."""
    S = D.S
    Sp = to_fp(S)
    phip = to_fp(phi[None])[0]
    M = S.shape[0]
    Sq = [None] * M
    def qrow(i):
        if Sq[i] is None:
            Sq[i] = [QI(int(a), int(b)) for a, b in S[i]]
        return Sq[i]
    phiq = [QI(int(a), int(b)) for a, b in phi]
    found = {}
    cand = set()
    if k == 1:
        j = D.lookup(phi)
        if j >= 0:
            c, ind = solve_exact([qrow(j)], phiq)
            found[(j,)] = c
        return found
    if subsets is None:
        subsets = itertools.combinations(range(M), k - 2)
    t0 = time.time()
    nsub = 0
    for Sidx in subsets:
        nsub += 1
        W = [list(phip)] + [list(Sp[i]) for i in Sidx]
        zero_idx, groups, rank = quotient_candidates(Sp, W)
        if rank < k - 1:
            # dependent mod p: must be dependent over Q(i); check exactly
            c, ind = solve_exact([qrow(i) for i in Sidx], phiq)
            assert not (c is None and ind), "modular rank drop on an independent set"
            continue
        pairs = []
        if len(zero_idx) >= 2:
            pairs.extend(itertools.combinations([int(i) for i in zero_idx], 2))
        for g in groups:
            pairs.extend(itertools.combinations(g, 2))
        for (a, b) in pairs:
            if a in Sidx or b in Sidx:
                continue
            key = tuple(sorted(Sidx + (a, b)))
            if key in cand:
                continue
            cand.add(key)
            c, ind = solve_exact([qrow(i) for i in key], phiq)
            if c is not None and ind and all(not x.iszero() for x in c):
                found[key] = c
        if log and nsub % 20000 == 0:
            print(f"  {nsub} subsets, {len(cand)} candidates, {len(found)} found, {time.time()-t0:.0f}s", file=log, flush=True)
    return found

# ------------------------------------------------------------ slices etc
def slice_vec(v, q, bit):
    """Slice of an n-qubit vector along qubit q (1-based) at value bit."""
    n = int(np.log2(v.shape[0]))
    idx = [x for x in range(2 ** n) if (x >> (q - 1)) & 1 == bit]
    return v[idx]

def apply_1q(v, q, G):
    """Apply the 2x2 Gaussian-integer matrix G (as [[a,b],[c,d]] of QI or
    int pairs) to qubit q of v, exactly (no normalization)."""
    n = int(np.log2(v.shape[0]))
    out = np.zeros_like(v)
    for x in range(2 ** n):
        b = (x >> (q - 1)) & 1
        for b2 in (0, 1):
            # amplitude at x' (with bit b2) gets G[b2][b] * v[x]
            x2 = (x & ~(1 << (q - 1))) | (b2 << (q - 1))
            g = G[b2][b]
            re = g[0] * v[x][0] - g[1] * v[x][1]
            im = g[0] * v[x][1] + g[1] * v[x][0]
            out[x2][0] += re; out[x2][1] += im
    return out

# C = H S^dagger (unnormalized H): C^dagger|0> = S H |0> = |+i>
H_ = [[(1, 0), (1, 0)], [(1, 0), (-1, 0)]]
Sdg = [[(1, 0), (0, 0)], [(0, 0), (0, -1)]]
S_ = [[(1, 0), (0, 0)], [(0, 0), (0, 1)]]
def apply_C(v, q):      # H S^dagger on qubit q
    return apply_1q(apply_1q(v, q, Sdg), q, H_)
def apply_Cdg(v, q):    # S H on qubit q
    return apply_1q(apply_1q(v, q, H_), q, S_)

def g_vec(m):
    N = 2 ** m
    v = np.zeros((N, 2), dtype=np.int64)
    for x in range(N):
        if bin(x).count("1") <= 1:
            v[x] = (1, 0)
    return v

def tensor(u, v):
    """u on the low qubits, v on the high qubits: (u (x) v)[x_low + 2^a x_high]."""
    a = u.shape[0]; out = []
    for xh in range(v.shape[0]):
        for xl in range(a):
            re = u[xl][0] * v[xh][0] - u[xl][1] * v[xh][1]
            im = u[xl][0] * v[xh][1] + u[xl][1] * v[xh][0]
            out.append((re, im))
    return np.array(out, dtype=np.int64)

def paulis_images(u, m):
    """All distinct vectors mu X^a Z^z u (mu fourth root of unity), plus 0."""
    N = 2 ** m
    outs = {}
    for a in range(N):
        for z in range(N):
            w = np.zeros_like(u)
            for x in range(N):
                sgn = -1 if bin(z & (x ^ a)).count("1") % 2 else 1
                w[x] = sgn * u[x ^ a]      # (X^a Z^z u)(x) = (-1)^{<z, x+a>} u(x+a)
            for k in range(4):
                mu = ipow(k)
                re = mu[0] * w[:, 0] - mu[1] * w[:, 1]
                im = mu[0] * w[:, 1] + mu[1] * w[:, 0]
                vv = np.stack([re, im], axis=-1)
                outs[vv.astype(np.int16).tobytes()] = vv
    res = [np.zeros_like(u)] + list(outs.values())
    return np.array(res, dtype=np.int64)

def sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()

# ------------------------------------------------ batched rank-4 version
def _norm_keys(img, h1, h2):
    """Projective keys of the rows of img (K, M, N) over F_p: zero rows
    get key 0; nonzero rows are scaled so that their first nonzero entry
    is 1 and hashed by two fixed linear functionals."""
    K, M, N = img.shape
    nz = img != 0
    first = np.argmax(nz, axis=2)
    f = np.take_along_axis(img, first[:, :, None], axis=2)[:, :, 0]
    finv = modinv_vec(f.reshape(-1)).reshape(K, M)
    img = (img * finv[:, :, None]) % P
    k1 = (img * h1[None, None, :] % P).sum(axis=2) % P
    k2 = (img * h2[None, None, :] % P).sum(axis=2) % P
    return k1 * (1 << 30) + k2

def enumerate_decs4_fast(D, phi, log=None, i1_range=None):
    """Same output as enumerate_decs(D, phi, 4), batched.  For each first
    state u_1 the dictionary is reduced modulo u_1 once; for all u_2 at
    once a rank-one update gives the images modulo W' = span(u_1, u_2),
    and one more gives the images modulo W = W' + span(phi).  A pair
    (u, u') is a candidate when its images modulo W are proportional
    (equal keys) and its images modulo W' are not (so that the relation
    involves phi), or when both images modulo W vanish.  Candidates are
    confirmed exactly over Q(i).  No decomposition is lost: every minor
    deciding a rank or a proportionality here has norm below p."""
    S = D.S; Sp = to_fp(S); phip = to_fp(phi[None])[0]
    M, N = Sp.shape
    rng = np.random.default_rng(20261004)
    h1 = rng.integers(1, P, size=N, dtype=np.int64)
    h2 = rng.integers(1, P, size=N, dtype=np.int64)
    Sq = [None] * M
    def qrow(i):
        if Sq[i] is None:
            Sq[i] = [QI(int(a), int(b)) for a, b in S[i]]
        return Sq[i]
    phiq = [QI(int(a), int(b)) for a, b in phi]
    found, cand = {}, set()
    t0 = time.time()
    def rank1(img, V, idx):
        """Reduce img (K, M, N) by the row V[k] (K, N) for each k; the
        pivot column of V[k] becomes zero."""
        j = np.argmax(V != 0, axis=1)
        pv = V[np.arange(V.shape[0]), j]
        inv = modinv_vec(pv)
        Cf = np.take_along_axis(img, j[:, None, None].repeat(img.shape[1], axis=1), axis=2)[:, :, 0]
        fac = (Cf * inv[:, None]) % P
        return (img - (fac[:, :, None] * V[:, None, :]) % P) % P
    for i1 in (i1_range if i1_range is not None else range(M)):
        # reduce everything modulo u_1
        R, piv = rref_mod([list(Sp[i1])])
        Rm = np.array(R, dtype=np.int64)
        img1 = (Sp - (Sp[:, piv[0]:piv[0] + 1] * Rm[0:1, :]) % P) % P      # (M, N)
        ph1 = (phip - (phip[piv[0]] * Rm[0]) % P) % P                        # (N,)
        assert ph1.any(), "phi proportional to a stabilizer state"
        idx2 = np.nonzero((img1 != 0).any(axis=1))[0]
        idx2 = idx2[idx2 > i1]
        if len(idx2) == 0:
            continue
        K = len(idx2)
        V2 = img1[idx2]                                                       # (K, N)
        imgWp = rank1(np.broadcast_to(img1, (K, M, N)).copy(), V2, idx2)      # mod span(u1,u2)
        phWp = rank1(np.broadcast_to(ph1, (K, 1, N)).copy(), V2, idx2)[:, 0, :]  # phi mod span(u1,u2), (K, N)
        okphi = (phWp != 0).any(axis=1)      # phi notin span(u1,u2) (else a two-term decomposition)
        if not okphi.all():
            # exact check: phi in span(u1, u2) over Q(i) would give chi <= 2; must be dependent exactly
            for kk in np.nonzero(~okphi)[0]:
                c, ind = solve_exact([qrow(i1), qrow(int(idx2[kk]))], phiq)
                assert c is not None or not ind, "modular rank drop on an independent set"
        keyWp = _norm_keys(imgWp, h1, h2)                                     # (K, M)
        imgW = rank1(imgWp, np.where(okphi[:, None], phWp, 1), idx2)
        keyW = _norm_keys(imgW, h1, h2)
        order = np.argsort(keyW, axis=1, kind="stable")
        ks = np.take_along_axis(keyW, order, axis=1)
        eq = ks[:, 1:] == ks[:, :-1]
        rows, cols = np.nonzero(eq)
        if len(rows) == 0:
            continue
        splits = np.flatnonzero(np.diff(rows)) + 1
        for kk, cc in zip(np.unique(rows), np.split(cols, splits)):
            if not okphi[kk]:
                continue
            i2 = int(idx2[kk])
            cc = cc.tolist()
            start = 0
            while start < len(cc):
                end = start
                while end + 1 < len(cc) and cc[end + 1] == cc[end] + 1:
                    end += 1
                members = [int(order[kk, t]) for t in range(cc[start], cc[end] + 2)]
                members = [m for m in members if m != i1 and m != i2]
                zero_class = (ks[kk, cc[start]] == 0)
                if zero_class:
                    pairs = itertools.combinations(members, 2)
                else:
                    pairs = [(a, b) for a, b in itertools.combinations(members, 2)
                             if keyWp[kk, a] != keyWp[kk, b]]
                for (a, b) in pairs:
                    keyt = tuple(sorted((i1, i2, a, b)))
                    if keyt in cand:
                        continue
                    cand.add(keyt)
                    c, ind = solve_exact([qrow(i) for i in keyt], phiq)
                    if c is not None and ind and all(not x.iszero() for x in c):
                        found[keyt] = c
                start = end + 1
        if log and (i1 % 50 == 0):
            print(f"  i1={i1}: {len(cand)} candidates, {len(found)} found, {time.time()-t0:.0f}s", file=log, flush=True)
    return found
