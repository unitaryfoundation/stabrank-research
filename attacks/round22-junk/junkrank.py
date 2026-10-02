"""Round 22, step 1: junk-relaxed rank of T^{(x)m}.

For a set W of Hamming weights, the junk space is V_W = functions supported on {x : |x| in W}.
chi(T^m mod V_W) = min r with T^m - sum_{i<=r} c_i s_i in V_W
                 = rank of the restriction of T^m to U = {x : |x| not in W}
over the dictionary of stabilizer states restricted to U.

Exact tests (projective hashing, entries of restricted stabilizer states are in {0,+-1,+-i}):
  r <= 1 : t_U parallel to some d.
  r <= 2 : q(d) = d projected off t; collision q(d1) || q(d2).
  r <= 3 : for d1 over S_m-orbit representatives, project off span(t, d1), collision.
Every hit is re-verified by least squares.
Run: uv run python attacks/round22-junk/junkrank.py M [RMAX]
"""
import sys, itertools, time
import numpy as np

W8 = np.exp(1j * np.pi / 4)


def stabilizer_states(n):
    """All n-qubit stabilizer states (up to phase) as int8 codes: 0 -> 0, 1..4 -> i^(c-1)."""
    out = set()
    N = 1 << n
    for k in range(n + 1):
        # subspaces of dim k via RREF bases
        for pivots in itertools.combinations(range(n), k):
            free = [[j for j in range(n) if j > p and j not in pivots] for p in pivots]
            nfree = sum(len(f) for f in free)
            for bits in range(1 << nfree):
                G = []
                b = bits
                for p, f in zip(pivots, free):
                    v = 1 << p
                    for j in f:
                        if b & 1:
                            v |= 1 << j
                        b >>= 1
                    G.append(v)
                span = [0] * (1 << k)
                for y in range(1, 1 << k):
                    low = (y & -y).bit_length() - 1
                    span[y] = span[y ^ (1 << low)] ^ G[low]
                # coset reps: vectors with zero at pivot positions
                nonpiv = [j for j in range(n) if j not in pivots]
                pairs = [(a, b2) for a in range(k) for b2 in range(a + 1, k)]
                for sh in range(1 << len(nonpiv)):
                    x0 = 0
                    for t, j in enumerate(nonpiv):
                        if sh >> t & 1:
                            x0 |= 1 << j
                    for c in itertools.product(range(4), repeat=k):
                        for qb in range(1 << len(pairs)):
                            v = np.zeros(N, dtype=np.int8)
                            for y in range(1 << k):
                                e = sum(c[a] for a in range(k) if y >> a & 1)
                                for t, (a, b2) in enumerate(pairs):
                                    if qb >> t & 1 and y >> a & 1 and y >> b2 & 1:
                                        e += 2
                                v[x0 ^ span[y]] = 1 + (e % 4)
                            out.add(v.tobytes())
    return np.array([np.frombuffer(s, dtype=np.int8) for s in sorted(out)])


def decode(codes):
    lut = np.array([0, 1, 1j, -1, -1j], dtype=complex)
    return lut[codes]


def canon_int(codes):
    """Projective canonical form of int codes (multiply by phase making first nonzero = 1)."""
    out = codes.copy()
    nzmask = out != 0
    first = np.argmax(nzmask, axis=1)
    f = out[np.arange(len(out)), first].astype(np.int16) - 1
    o = out.astype(np.int16)
    o = np.where(nzmask, ((o - 1 - f[:, None]) % 4) + 1, 0)
    return o.astype(np.int8)


def proj_keys(Q, tol=1e-7):
    """Projective hash keys of complex rows; zero rows get key None."""
    mags = np.abs(Q)
    nz = mags > tol
    has = nz.any(axis=1)
    first = np.argmax(nz, axis=1)
    piv = Q[np.arange(len(Q)), first]
    piv[~has] = 1
    R = Q / piv[:, None]
    R = np.round(R * 1e5) / 1e5 + 0.0  # kill -0
    return has, R


def collisions(Q, tol=1e-7):
    """Yield all pairs (i, j) of nonzero rows of Q that are projectively equal."""
    has, R = proj_keys(Q, tol)
    idx = np.flatnonzero(has)
    if len(idx) < 2:
        return
    Rr = np.concatenate([R[idx].real, R[idx].imag], axis=1)
    _, inv, cnt = np.unique(Rr, axis=0, return_inverse=True, return_counts=True)
    inv = inv.ravel()
    for g in np.flatnonzero(cnt > 1):
        hits = idx[inv == g]
        for a, b in itertools.combinations(hits, 2):
            yield a, b


def find_collision(Q, tol=1e-7):
    return next(collisions(Q, tol), None)


def residual(t, cols):
    A = np.stack(cols, axis=1)
    c, *_ = np.linalg.lstsq(A, t, rcond=None)
    return np.linalg.norm(A @ c - t)


def junk_rank(m, W, S, rmax=3):
    N = 1 << m
    wt = np.array([bin(x).count('1') for x in range(N)])
    U = np.flatnonzero(~np.isin(wt, list(W)))
    t = W8 ** wt[U]
    D = canon_int(S[:, U])
    D = D[(D != 0).any(axis=1)]
    D = np.unique(D, axis=0)
    Dc = decode(D)
    # r = 1
    tn = t / t[0]
    hit = np.flatnonzero(np.abs(Dc - tn).max(axis=1) < 1e-9)
    if len(hit):
        return 1, [hit[0]], len(D)
    e1 = t / np.linalg.norm(t)
    Q = Dc - np.outer(Dc @ e1.conj(), e1)
    c = find_collision(Q)
    if c is not None:
        assert residual(t, [Dc[c[0]], Dc[c[1]]]) < 1e-8
        return 2, list(c), len(D)
    if rmax < 3:
        return '>2', None, len(D)
    # orbit reps of rows under S_m acting on the U-coordinates
    perms = []
    for p in itertools.permutations(range(m)):
        img = np.array([sum(((x >> i) & 1) << p[i] for i in range(m)) for x in range(N)])
        pos = {x: j for j, x in enumerate(U)}
        perms.append(np.array([pos[img[x]] for x in U]))
    keys = {D[i].tobytes(): i for i in range(len(D))}
    seen = np.zeros(len(D), bool)
    reps = []
    for i in range(len(D)):
        if seen[i]:
            continue
        reps.append(i)
        for pm in perms:
            img = np.empty_like(D[i]); img[pm] = D[i]
            j = keys.get(canon_int(img[None])[0].tobytes())
            if j is not None:
                seen[j] = True
    Qn = np.linalg.norm(Q, axis=1)
    for i in reps:
        if Qn[i] < 1e-9:
            continue
        e2 = Q[i] / Qn[i]
        Q2 = Q - np.outer(Q @ e2.conj(), e2)
        for a, b in collisions(Q2):
            if residual(t, [Dc[i], Dc[a], Dc[b]]) < 1e-8:
                return 3, [i, a, b], len(D)
    return '>3', None, len(D)


if __name__ == '__main__':
    m = int(sys.argv[1])
    rmax = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    t0 = time.time()
    S = stabilizer_states(m)
    print(f'm={m}: {len(S)} stabilizer states ({time.time()-t0:.1f}s)', flush=True)
    for size in range(0, m + 1):
        for W in itertools.combinations(range(m + 1), size):
            t1 = time.time()
            r, wit, nd = junk_rank(m, set(W), S, rmax)
            print(f'  W={set(W) or "{}"}: rank {r}  (dict {nd}, {time.time()-t1:.1f}s)', flush=True)
