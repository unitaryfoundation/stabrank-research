"""Profiles (phased weight enumerators) of all n-qubit stabilizer states, n <= 5.
v_s(j) = sum_{x in A, |x| = j} i^{l.y} (-1)^{q(y)}.  Reports, per dimension d, the
number of distinct profiles, and for each k the least number of profiles of states
of dimension >= dmin whose span contains e_k (exact for values 1, 2; '>2' otherwise,
with a full search for 3 when the candidate set is small)."""
import itertools, sys, time
import numpy as np

def rref_subspaces(n, d):
    for pivots in itertools.combinations(range(n), d):
        free = [[c for c in range(p + 1, n) if c not in pivots] for p in pivots]
        nfree = sum(len(f) for f in free)
        for bits in itertools.product((0, 1), repeat=nfree):
            rows, t = [], 0
            for i, p in enumerate(pivots):
                v = 1 << p
                for c in free[i]:
                    if bits[t]: v |= 1 << c
                    t += 1
                rows.append(v)
            yield rows

def phase_table(d):
    """all quadratic phase functions on F_2^d as rows of a (#phases x 2^d) complex array, in chunks"""
    ys = np.array(list(itertools.product((0, 1), repeat=d)), dtype=np.int64).reshape(1 << d, d)
    pairs = list(itertools.combinations(range(d), 2))
    if pairs:
        Qs = np.array(list(itertools.product((0, 1), repeat=len(pairs))), dtype=np.int64).reshape(-1, len(pairs))
        yy = np.array([[y[a] * y[b] for (a, b) in pairs] for y in ys])
        quad = 2 * (Qs @ yy.T)
    else:
        quad = np.zeros((1, 1 << d), dtype=np.int64)
    Ls_all = list(itertools.product(range(4), repeat=d))
    CH = 256
    for i in range(0, len(Ls_all), CH):
        Ls = np.array(Ls_all[i:i + CH], dtype=np.int64).reshape(len(Ls_all[i:i + CH]), d)
        lin = Ls @ ys.T if d > 0 else np.zeros((1, 1), dtype=np.int64)
        expo = (lin[:, None, :] + quad[None, :, :]) % 4
        yield np.array([1, 1j, -1, -1j])[expo.reshape(-1, 1 << d)], ys

def profiles(n):
    out = {}
    N = 1 << n
    popc = np.array([bin(x).count("1") for x in range(N)])
    for d in range(n + 1):
        prof = set()
        for rows in rref_subspaces(n, d):
            V = [0]
            for v in rows: V = V + [x ^ v for x in V]
            seen = set()
            for x0 in range(N):
                key = min(x0 ^ v for v in V)
                if key in seen: continue
                seen.add(key)
                for phase, ys in phase_table(d):
                    pts = [x0 ^ (int(np.bitwise_xor.reduce(np.array([rows[j] for j in range(d) if y[j]] + [0])))) for y in ys]
                    w = popc[pts]
                    Mw = np.zeros((1 << d, n + 1)); Mw[np.arange(1 << d), w] = 1
                    P = phase @ Mw
                    P = np.round(P.real).astype(int) + 1j * np.round(P.imag).astype(int)
                    for row in P: prof.add(tuple(row))
        out[d] = prof
        print(f"n={n} d={d}: {len(prof)} distinct profiles", flush=True)
    return out

def normalize(v):
    """scale so first nonzero entry is 1 (over C, approximately -> use exact Gaussian rationals via complex rounding)"""
    for z in v:
        if z != 0:
            return tuple(complex(w / z) for w in v)
    return None

def rank_le2(vecs, k, n):
    """least r in {1,2} with e_k in span of r vectors, else None"""
    ek = np.zeros(n + 1, dtype=complex); ek[k] = 1
    groups = {}
    for v in vecs:
        v = np.array(v, dtype=complex)
        if np.count_nonzero(v) == np.count_nonzero(v[k]) and v[k] != 0 and np.count_nonzero(v) == 1:
            return 1
        off = np.delete(v, k)
        key = normalize(tuple(np.round(off, 6)))
        if key is None: continue   # v proportional to e_k handled above
        keyr = tuple(np.round(np.array(key), 6))
        groups.setdefault(keyr, []).append(v)
    for keyr, vs in groups.items():
        if len(vs) >= 2:
            # two vectors with proportional off-k parts; they span e_k unless proportional as full vectors
            base = vs[0]
            for u in vs[1:]:
                if np.linalg.matrix_rank(np.vstack([base, u]), tol=1e-8) == 2:
                    return 2
    return None

def rank3(vecs, k, n, limit=400):
    if len(vecs) > limit: return None
    ek = np.zeros(n + 1, dtype=complex); ek[k] = 1
    V = [np.array(v, dtype=complex) for v in vecs]
    for a, b, c in itertools.combinations(range(len(V)), 3):
        S = np.vstack([V[a], V[b], V[c]])
        if np.linalg.matrix_rank(S, tol=1e-8) == 3 and np.linalg.matrix_rank(np.vstack([S, ek]), tol=1e-8) == 3:
            return 3
    return None

if __name__ == "__main__":
    n = int(sys.argv[1])
    t0 = time.time()
    P = profiles(n)
    allp = set().union(*P.values())
    print(f"n={n}: total distinct profiles {len(allp)}  ({time.time()-t0:.1f}s)")
    for k in range(0, n + 1):
        row = []
        for dmin in range(0, n + 1):
            vecs = list(set().union(*[P[d] for d in range(dmin, n + 1)]))
            vecs = [v for v in vecs if any(z != 0 for z in v)]
            # dedup up to scalar
            ded = {}
            for v in vecs:
                key = tuple(np.round(np.array(normalize(v)), 6)); ded[key] = v
            vecs = list(ded.values())
            r = rank_le2(vecs, k, n)
            if r is None:
                r3 = rank3(vecs, k, n)
                r = 3 if r3 else (">3" if len(vecs) <= 400 else ">2")
            row.append(r)
        print(f"k={k}: least number of profiles spanning e_k, terms of dim >= d for d=0..{n}: {row}", flush=True)
    print(f"done {time.time()-t0:.1f}s")
