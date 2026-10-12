"""r29_22_lib.py -- round 29 route 22: slice-lemma lift machinery (S0373(4)) for S0588.

States: complex128 numpy vectors with Gaussian-integer entries (exact for small ints).
Index convention of r26_01_stab: bit j of the index is qubit j; the sliced (new) qubit is
the highest bit, |0>a + |1>b = concatenate([a, b]).
A decomposition is (states, Dc, D): t = sum_j (Dc_j / D) states_j, Dc_j, D Gaussian ints.
Lifting: all (v_j) with v_j in {0} u {mu X^alpha Z^z u_j} and sum Dc_j v_j = D b, found by
meet-in-the-middle on linear hashes modulo two primes p = 1 mod 4 (i -> sqrt(-1) mod p);
every match is re-verified exactly, so hashes can only cost time, never correctness
(a linear hash of an exact solution always matches: no false negatives).
"""
import itertools
import numpy as np

P1, P2 = 2013265921, 1004535809          # primes = 1 mod 4, < 2^31


def sqrtm1(p):
    for g in range(2, 100):
        r = pow(g, (p - 1) // 4, p)
        if r * r % p == p - 1:
            return r
    raise ValueError


I1, I2 = sqrtm1(P1), sqrtm1(P2)


def gi(z):
    return (int(round(z.real)), int(round(z.imag)))


def flat_basis(pts):
    """pts: support (list of ints, an affine flat). Returns (x0, basis of direction space)."""
    x0 = pts[0]
    lead = {}
    for x in pts:
        d = x ^ x0
        while d:
            hb = d.bit_length() - 1
            if hb in lead:
                d ^= lead[hb]
            else:
                lead[hb] = d
                break
    return x0, list(lead.values())


def dual_vectors(basis, n):
    """z_1..z_d in F_2^n with popcount(z_i & l_k) = delta_ik (l = basis)."""
    d = len(basis)
    # solve over F2: rows = basis vectors, find z with B z = e_i
    out = []
    for i in range(d):
        # brute force over a pivot set: Gaussian elimination
        rows = [(basis[k], 1 if k == i else 0) for k in range(d)]
        z = 0
        piv = []
        R = [list(r) for r in rows]
        cols = []
        for r in R:
            for (pc, pr) in cols:
                if (r[0] >> pc) & 1:
                    r[0] ^= pr[0]
                    r[1] ^= pr[1]
            if r[0] == 0:
                assert r[1] == 0
                continue
            pc = r[0].bit_length() - 1
            for (qc, qr) in cols:
                if (qr[0] >> pc) & 1:
                    qr[0] ^= r[0]
                    qr[1] ^= r[1]
            cols.append((pc, r))
        for (pc, r) in cols:
            if r[1]:
                z |= 1 << pc
        out.append(z)
    for i, z in enumerate(out):
        for k, l in enumerate(basis):
            assert bin(z & l).count('1') % 2 == (1 if i == k else 0)
    return out


def pauli_orbit(u):
    """The 2^n distinct rays X^alpha Z^z u (v(y) = (-1)^{z.y} u(y ^ alpha)), as a complex
    array (2^n, 2^n); together with the four phases mu they give the whole Pauli orbit."""
    N = len(u)
    n = N.bit_length() - 1
    pts = [int(x) for x in np.nonzero(np.abs(u) > 0.5)[0]]
    x0, L = flat_basis(pts)
    d = len(L)
    span = [0]
    for l in L:
        span = span + [s ^ l for s in span]
    # coset representatives of span(L): greedy
    seen = np.zeros(N, bool)
    reps = []
    for a in range(N):
        if not seen[a]:
            reps.append(a)
            for s in span:
                seen[a ^ s] = True
    zs = dual_vectors(L, n)
    zall = [0]
    for z in zs:
        zall = zall + [y ^ z for y in zall]
    y = np.arange(N)
    pct = np.array([bin(i).count('1') & 1 for i in range(N)])
    out = np.zeros((len(reps) * len(zall), N), complex)
    k = 0
    for a in reps:
        ua = u[y ^ a]
        for z in zall:
            out[k] = ua * (1 - 2 * pct[z & y])
            k += 1
    assert k == N
    return out


def hash_vecs(V, r1, r2):
    """linear hashes of rows of V (Gaussian ints) modulo P1 and P2 (int64 arrays)."""
    re = np.rint(V.real).astype(np.int64)
    im = np.rint(V.imag).astype(np.int64)
    h1 = ((re @ r1) % P1 + I1 * ((im @ r1) % P1)) % P1
    h2 = ((re @ r2) % P2 + I2 * ((im @ r2) % P2)) % P2
    return h1, h2


def gmod(c, p, ip):
    a, b = gi(c)
    return (a + ip * b) % p


def orbit_value(O, idx):
    """vector for with_mu index idx of orbit array O (index 0 = zero vector)."""
    if idx == 0:
        return np.zeros(O.shape[1], complex)
    k, m = divmod(idx - 1, 4)
    return (1j ** m) * O[k]


def _keys(parts, coefs, sign, base1=0, base2=0):
    """combined keys of base + sign * sum_j coef_j * part_j over the product of index sets."""
    a1 = np.array([base1 % P1], np.int64)
    a2 = np.array([base2 % P2], np.int64)
    for (h1, h2), (g1, g2) in zip(parts, coefs):
        t1 = (sign * g1 * h1) % P1
        t2 = (sign * g2 * h2) % P2
        a1 = ((a1[:, None] + t1[None, :]) % P1).ravel()
        a2 = ((a2[:, None] + t2[None, :]) % P2).ravel()
    return a1 * P2 + a2


def lift(us, Dc, D, b, seed=11, orbits=None):
    """All (v_1..v_r), v_j in {0} u PauliOrbit(u_j), with sum Dc_j v_j = D b, exactly.
    Returns list of lists of vectors."""
    r = len(us)
    N = len(b)
    rng = np.random.default_rng(seed)
    r1 = rng.integers(1, P1, size=N, dtype=np.int64)
    r2 = rng.integers(1, P2, size=N, dtype=np.int64)
    if orbits is None:
        orbits = [pauli_orbit(u) for u in us]
    parts = []
    for O in orbits:
        h1, h2 = hash_vecs(O, r1, r2)
        parts.append((with_mu(h1, P1, I1), with_mu(h2, P2, I2)))
    coefs = [(gmod(c, P1, I1), gmod(c, P2, I2)) for c in Dc]
    hb1, hb2 = hash_vecs((D * b)[None, :], r1, r2)
    kl = (r + 1) // 2
    KL = _keys(parts[:kl], coefs[:kl], 1)
    KR = _keys(parts[kl:], coefs[kl:], -1, int(hb1[0]), int(hb2[0]))
    order = np.argsort(KL, kind='stable')
    KLs = KL[order]
    pos = np.searchsorted(KLs, KR)
    pos[pos >= len(KLs)] = len(KLs) - 1
    hit = np.nonzero(KLs[pos] == KR)[0]
    sizes = [len(p[0]) for p in parts]
    sols = []
    target = D * b
    for jr in hit:
        lo = np.searchsorted(KLs, KR[jr], 'left')
        hi = np.searchsorted(KLs, KR[jr], 'right')
        ridx = np.unravel_index(int(jr), sizes[kl:]) if r > kl else ()
        for q in order[lo:hi]:
            lidx = np.unravel_index(int(q), sizes[:kl])
            idx = list(lidx) + list(ridx)
            vs = [orbit_value(O, int(i)) for O, i in zip(orbits, idx)]
            tot = sum(c * v for c, v in zip(Dc, vs))
            if np.array_equal(np.rint(tot.real) + 1j * np.rint(tot.imag), target):
                sols.append(vs)
    return sols


def wvec(fac, ks=None):
    """target prod_f w(bits of factor f), w = 1_{e2 = 0} = 1_{|x| mod 4 in {0,1}};
    fac[j] = factor label of bit j."""
    n = len(fac)
    out = np.ones(2 ** n, complex)
    labels = sorted(set(fac))
    for x in range(2 ** n):
        for f in labels:
            wt = sum((x >> j) & 1 for j in range(n) if fac[j] == f)
            if wt % 4 not in (0, 1):
                out[x] = 0
                break
    return out


def ray_norm(v):
    k = int(np.argmax(np.abs(v) > 0.5))
    return v / v[k], v[k]


def rkey(v):
    return np.concatenate([np.rint(v.real), np.rint(v.imag)]).astype(np.int8).tobytes()


def to_code(v):
    """complex unit/zero vector -> r26_04 int code (-1 off support, k for i^k)."""
    out = np.full(len(v), -1, np.int64)
    for k, z in enumerate((1, 1j, -1, -1j)):
        out[np.abs(v - z) < 1e-9] = k
    assert ((out >= 0) == (np.abs(v) > 0.5)).all()
    return out


def depth(states, t):
    """(|Sigma(V)|, a_max(V), e_min(V,t), exps) for V = span(states) (r26_04 routines)."""
    from r26_04_amax import sigma_and_amax, smith_exponents
    codes = [to_code(s) for s in states]
    out = sigma_and_amax(codes, return_sigma=True)
    atom, sigma = out['atom'], out['sigma']
    K = max(atom) + 1
    tv = [None] * K
    for x, a in enumerate(atom):
        g = gi(t[x])
        assert tv[a] is None or tv[a] == g
        tv[a] = g
    ex = smith_exponents(sigma)
    ext = smith_exponents(sigma + [tv])
    return out['nsigma'], max(ex), sum(ex) - sum(ext), ex, sigma, atom


def sigma_vectors(sigma, atom):
    """Sigma(V) as normalised point vectors (complex arrays)."""
    atom = np.array(atom)
    out = []
    for col in sigma:
        vals = np.array([complex(a, b) for a, b in col])
        out.append(ray_norm(vals[atom])[0])
    return out


def span_key(sigma, atom):
    return frozenset(rkey(v) for v in sigma_vectors(sigma, atom))


def with_mu(h, p, ip):
    """values {0} u {mu h}: array of length 1 + 4 len(h); index 0 = zero, 1 + 4k + m = i^m h_k."""
    out = np.zeros(1 + 4 * len(h), np.int64)
    cur = h.copy()
    for m in range(4):
        out[1 + m::4] = cur
        cur = (cur * ip) % p
    return out
