"""r26_01_stab.py -- exact stabilizer-rank <= 3 tests on few qubits (round 26 route 01).

Stabilizer states are unnormalised vectors tau*1_A with entries in {0, +-1, +-i},
one representative per ray (first nonzero entry = 1).  Index convention:
x = sum_j x_j 2^j (bit j = qubit j); tensor product a (x) b on qubits [a | b] is
np.kron(b, a).

Exactness: all arithmetic is on Gaussian integers stored in complex128 with
|entries| << 2^53 (checked), rays are canonicalised exactly (primitive integer
vectors), hashes are used only to group candidates; every 'no' answer is an exact
comparison, every 'yes' answer is re-verified by fraction-free elimination over
Python integers.
"""
import itertools
import numpy as np


def flats(n):
    """All affine flats of F_2^n as sorted tuples of indices (x as int)."""
    seen = set()
    out = []
    pts = range(2 ** n)
    # linear subspaces via spanning sets in RREF-free way: grow by closure
    subspaces = {frozenset([0])}
    frontier = [frozenset([0])]
    while frontier:
        new = []
        for S in frontier:
            for v in pts:
                if v in S:
                    continue
                T = frozenset(list(S) + [s ^ v for s in S])
                if T not in subspaces:
                    subspaces.add(T)
                    new.append(T)
        frontier = new
    for S in subspaces:
        for c in pts:
            A = tuple(sorted(s ^ c for s in S))
            if A not in seen:
                seen.add(A)
                out.append(A)
    return out


def basis_of(A):
    """Return (x0, generators) with A = x0 + span(gens)."""
    x0 = A[0]
    S = [a ^ x0 for a in A]
    gens = []
    span = {0}
    for v in S:
        if v not in span:
            gens.append(v)
            span = span | {s ^ v for s in span}
    return x0, gens


def enum_stab(n):
    """Array (N, 2^n) complex128 of all n-qubit stabilizer rays (first nonzero = 1)."""
    vecs = []
    for A in flats(n):
        x0, gens = basis_of(A)
        k = len(gens)
        ys = list(itertools.product([0, 1], repeat=k))
        pts = []
        for y in ys:
            x = x0
            for j in range(k):
                if y[j]:
                    x ^= gens[j]
            pts.append(x)
        pairs = [(a, b) for a in range(k) for b in range(a + 1, k)]
        for l in itertools.product([0, 1], repeat=k):
            for bl in itertools.product([0, 1], repeat=k):
                for Q in itertools.product([0, 1], repeat=len(pairs)):
                    v = np.zeros(2 ** n, dtype=complex)
                    for y, x in zip(ys, pts):
                        e = 0
                        for j in range(k):
                            e += l[j] * y[j] + 2 * bl[j] * y[j]
                        for (a, b), qq in zip(pairs, Q):
                            e += 2 * qq * y[a] * y[b]
                        v[x] = 1j ** (e % 4)
                    vecs.append(v)
    S = np.array(vecs)
    # normalise ray: first nonzero entry = 1 (it already is, value at y=0 is 1,
    # but x0 need not be the first index) -> divide by first nonzero
    first = np.argmax(np.abs(S) > 0.5, axis=1)
    S = S / S[np.arange(len(S)), first][:, None]
    S = np.round(S.real) + 1j * np.round(S.imag)
    # dedupe
    keys = {}
    for r in range(len(S)):
        key = tuple(np.concatenate([S[r].real, S[r].imag]).astype(int))
        keys.setdefault(key, r)
    return S[sorted(keys.values())]


def canon(V):
    """Exact canonical ray representatives of rows of a Gaussian-integer matrix V
    (complex128 with integral parts).  Returns int64 array (rows, 2*cols);
    zero rows map to zero rows."""
    re = np.rint(V.real).astype(np.int64)
    im = np.rint(V.imag).astype(np.int64)
    assert np.abs(re).max(initial=0) < 2 ** 30 and np.abs(im).max(initial=0) < 2 ** 30
    nz = (re != 0) | (im != 0)
    has = nz.any(axis=1)
    p = np.argmax(nz, axis=1)
    pr = re[np.arange(len(re)), p][:, None]
    pi = im[np.arange(len(im)), p][:, None]
    # w = v * conj(v_p)
    wr = re * pr + im * pi
    wi = im * pr - re * pi
    W = np.concatenate([wr, wi], axis=1)
    g = np.gcd.reduce(np.abs(W), axis=1)
    g[g == 0] = 1
    W = W // g[:, None]
    W[~has] = 0
    return W


def quotient(V, B):
    """Exact image (scaled by a nonzero constant) of rows of V in C^N / span(B),
    B a list of independent Gaussian-integer vectors (len 1 or 2), by
    fraction-free elimination on pivot coordinates.  Returns complex matrix."""
    if len(B) == 1:
        s = B[0]
        a = int(np.argmax(np.abs(s) > 0.5))
        return s[a] * V - V[:, a][:, None] * s[None, :]
    t, s = B
    N = len(t)
    for a in range(N):
        for b in range(a + 1, N):
            D = t[a] * s[b] - t[b] * s[a]
            if abs(D) > 0.5:
                va = V[:, a][:, None]
                vb = V[:, b][:, None]
                return D * V - (va * s[b] - vb * s[a]) * t[None, :] - (t[a] * vb - t[b] * va) * s[None, :]
    raise ValueError("dependent")


def exact_rank(vectors):
    """Rank over Q(i) of a list of Gaussian-integer vectors (complex), exact."""
    rows = [[(int(round(z.real)), int(round(z.imag))) for z in v] for v in vectors]

    def mul(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    def sub(a, b):
        return (a[0] - b[0], a[1] - b[1])

    rank = 0
    ncol = len(rows[0])
    for c in range(ncol):
        piv = None
        for r in range(rank, len(rows)):
            if rows[r][c] != (0, 0):
                piv = r
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        P = rows[rank]
        for r in range(rank + 1, len(rows)):
            f = rows[r][c]
            if f != (0, 0):
                rows[r] = [sub(mul(P[c], rows[r][j]), mul(f, P[j])) for j in range(ncol)]
        rank += 1
    return rank


def hash_rows(W, seed):
    rng = np.random.default_rng(seed)
    r = rng.integers(1, 2 ** 62, size=W.shape[1], dtype=np.int64)
    with np.errstate(over='ignore'):
        return (W * r[None, :]).sum(axis=1)


def rank_le3(t, S, s1_indices=None, verbose=False, stop_first=True):
    """Exact test whether chi(t) <= 3 with all pieces in S (rows).
    Returns list of witnesses (i1, i2[, i3]).  s1 ranges over s1_indices
    (default: all); this is complete if every decomposition has a piece in
    s1_indices (e.g. all states whose support contains a given point of supp t)."""
    if s1_indices is None:
        s1_indices = range(len(S))
    found = []
    for cnt, i1 in enumerate(s1_indices):
        s1 = S[i1]
        if exact_rank([t, s1]) < 2:
            found.append((i1,))
            if stop_first:
                return found
            continue
        N = len(S)
        z1 = np.zeros(N, bool)
        hK1 = np.zeros(N, np.int64)
        CH = 200000
        for a0 in range(0, N, CH):
            K1c = canon(quotient(S[a0:a0 + CH], [t, s1]))
            z1[a0:a0 + CH] = ~K1c.any(axis=1)
            hK1[a0:a0 + CH] = hash_rows(K1c, 1)
            del K1c
        # K2 (image mod span(s1)) is needed only on candidate rows: compute lazily
        K2 = {}

        def k2rows(rows):
            need = [r for r in rows if r not in K2]
            if need:
                vals = canon(quotient(S[need], [s1]))
                for r, v in zip(need, vals):
                    K2[r] = v
            return np.array([K2[r] for r in rows])

        zr = [int(r) for r in np.nonzero(z1)[0]]
        z2r = ~k2rows(zr).any(axis=1) if zr else np.zeros(0, bool)
        # rank 2: s2 in span(t,s1) but not parallel to s1
        r2 = [r for r, zz in zip(zr, z2r) if not zz]
        for i2 in r2:
            if exact_rank([s1, S[i2]]) == 2 and exact_rank([s1, S[i2], t]) == 2:
                found.append((i1, int(i2)))
                if stop_first:
                    return found
        idx = np.nonzero(~z1)[0]
        h = hK1[idx]
        order = np.argsort(h, kind='stable')
        hs = h[order]
        ids = idx[order]
        # group boundaries
        brk = np.nonzero(np.diff(hs) != 0)[0] + 1
        starts = np.concatenate([[0], brk])
        ends = np.concatenate([brk, [len(hs)]])
        big = np.nonzero(ends - starts >= 2)[0]
        if len(big):
            allm = np.concatenate([ids[starts[g]:ends[g]] for g in big])
            k2rows([int(r) for r in allm])
        for g in big:
            members = [int(r) for r in ids[starts[g]:ends[g]]]
            K2m = k2rows(members)
            same = (K2m == K2m[0][None, :]).all(axis=1)
            if same.all():
                continue
            # candidate: verify exactly over pairs with different K2
            for a in range(len(members)):
                for b in range(a + 1, len(members)):
                    if (K2m[a] == K2m[b]).all():
                        continue
                    i2, i3 = int(members[a]), int(members[b])
                    base = [s1, S[i2], S[i3]]
                    rb = exact_rank(base)
                    if exact_rank(base + [t]) == rb:
                        found.append((i1, i2, i3))
                        if stop_first:
                            return found
        if verbose and cnt % 500 == 0:
            print("  s1 progress", cnt, flush=True)
    return found


def rank2_spans(t, S):
    """All optimal 2-dim spans of t (assumes chi(t) = 2): list of frozensets of ray
    indices of S lying in span(t, s1), over s1 covering a fixed support point."""
    x0 = int(np.nonzero(np.abs(t) > 0.5)[0][0])
    cand = np.nonzero(np.abs(S[:, x0]) > 0.5)[0]
    spans = set()
    for i1 in cand:
        s1 = S[i1]
        if exact_rank([t, s1]) < 2:
            raise ValueError("t is a stabilizer state")
        K1 = canon(quotient(S, [t, s1]))
        z = np.nonzero(~K1.any(axis=1))[0]
        if len(z) >= 2:
            spans.add(frozenset(int(j) for j in z))
    return spans
