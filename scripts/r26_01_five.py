"""r26_01_five.py -- exact chi <= 3 test on 5 qubits, with symmetry reduction and
multiprocessing.  Target 'upu': u' (x) u, u' = 1_{00,10,01} on qubits 0,1 and
u = 1_{|y|<=1} on qubits 2,3,4.  u' (x) u is the restriction of u (x) u to the
hyperplane {y_1 = 0} of the first factor, so chi(u' (x) u) = 4 implies
chi(u (x) u) = 4, i.e. chi(t_2^{(x)2}) = 4 for every n0 >= 4 (route file Lemma 1.1).

Completeness of the s1 range: every decomposition has a piece meeting supp(t); the
symmetry group G of t (affine maps and diagonal sign changes fixing t) maps
decompositions to decompositions, so s1 may run over G-orbit representatives of the
rays meeting supp(t).

Usage: python3 scripts/r26_01_five.py upu NPROC
"""
import sys, time, itertools
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, 'scripts')
import r26_01_stab as st


def enum_stab_fast(n):
    """All n-qubit stabilizer rays, complex64 (N, 2^n), normalised so that the
    entry at the smallest support index is 1."""
    out = []
    for A in st.flats(n):
        x0, gens = st.basis_of(A)
        k = len(gens)
        ys = np.array(list(itertools.product([0, 1], repeat=k)), dtype=np.int64).reshape(-1 if k else 1, k)
        pts = np.full(len(ys), x0, dtype=np.int64)
        for j in range(k):
            pts ^= ys[:, j] * gens[j]
        pairs = [(a, b) for a in range(k) for b in range(a + 1, k)]
        mono = np.concatenate([ys] + [ (ys[:, a] * ys[:, b])[:, None] for a, b in pairs], axis=1) \
            if pairs else ys
        lin = np.array(list(itertools.product(range(4), repeat=k)), dtype=np.int64).reshape(-1 if k else 1, k)
        quad = 2 * np.array(list(itertools.product([0, 1], repeat=len(pairs))), dtype=np.int64).reshape(2 ** len(pairs), len(pairs))
        coef = np.concatenate([np.repeat(lin, len(quad), axis=0), np.tile(quad, (len(lin), 1))], axis=1)
        E = (coef @ mono.T) % 4 if k > 0 else np.zeros((1, 1), np.int64)
        V = np.zeros((len(coef), 2 ** n), dtype=np.complex64)
        V[:, pts] = (1j ** E).astype(np.complex64)
        out.append(V)
    S = np.concatenate(out)
    first = np.argmax(np.abs(S) > 0.5, axis=1)
    S = S / S[np.arange(len(S)), first][:, None]
    return np.round(S.real) + 1j * np.round(S.imag)


CODE = {(0, 0): 0, (1, 0): 1, (0, 1): 2, (-1, 0): 3, (0, -1): 4}


def keys(S):
    re = np.rint(S.real).astype(np.int64)
    im = np.rint(S.imag).astype(np.int64)
    code = np.zeros(re.shape, np.int64)
    code[(re == 1)] = 1
    code[(im == 1)] = 2
    code[(re == -1)] = 3
    code[(im == -1)] = 4
    half = S.shape[1] // 2
    w = 5 ** np.arange(half, dtype=np.int64)
    return code[:, :half] @ w, code[:, half:] @ w


def normalise(S):
    first = np.argmax(np.abs(S) > 0.5, axis=1)
    S = S / S[np.arange(len(S)), first][:, None]
    return np.round(S.real) + 1j * np.round(S.imag)


def affine_perms(n, keep):
    """Permutations of F_2^n induced by affine bijections preserving the set keep."""
    out = []
    keep = set(keep)
    for cols in itertools.product(range(1, 2 ** n), repeat=n):
        span = {0}
        for c in cols:
            span |= {s ^ c for s in span}
        if len(span) != 2 ** n:
            continue
        lin = []
        for z in range(2 ** n):
            v = 0
            for j in range(n):
                if (z >> j) & 1:
                    v ^= cols[j]
            lin.append(v)
        for b in range(2 ** n):
            p = [l ^ b for l in lin]
            if set(p[z] for z in keep) == keep:
                out.append(p)
    return out


def setup(target):
    assert target == 'upu'
    up = np.array([1, 1, 1, 0], complex)
    u = np.zeros(8, complex); u[[0, 1, 2, 4]] = 1
    t = np.kron(u, up)       # u' on qubits 0,1 ; u on qubits 2,3,4 ; x = x01 + 4 y
    gens = []                # (perm on 32, sign vector on 32): new[sigma(x)] = d[sigma(x)] * s[x]
    for p in affine_perms(2, [0, 1, 2]):
        gens.append((np.array([p[x % 4] + 4 * (x // 4) for x in range(32)]), np.ones(32)))
    d = np.array([(-1) ** ((x & 1) * ((x >> 1) & 1)) for x in range(32)], float)
    gens.append((np.arange(32), d))
    for p in affine_perms(3, [0, 1, 2, 4]):
        gens.append((np.array([x % 4 + 4 * p[x // 4] for x in range(32)]), np.ones(32)))
    for a, b in [(2, 3), (2, 4), (3, 4)]:
        d = np.array([(-1) ** (((x >> a) & 1) * ((x >> b) & 1)) for x in range(32)], float)
        gens.append((np.arange(32), d))
    for sig, d in gens:       # check they fix t
        new = np.zeros(32, complex); new[sig] = t
        assert np.allclose(d * new, t)
    return t, gens


S = None
T = None


def work(chunk):
    w = st.rank_le3(T, S, s1_indices=chunk, stop_first=True)
    return chunk[0], len(chunk), w


if __name__ == '__main__':
    target = sys.argv[1]
    nproc = int(sys.argv[2])
    t0 = time.time()
    T, gens = setup(target)
    S = enum_stab_fast(5)
    print("rays:", len(S), "time %.0fs" % (time.time() - t0), flush=True)
    k1, k2 = keys(S)
    h = k1 * np.int64(1000003) + k2
    order = np.argsort(h)
    hs = h[order]
    assert len(np.unique(hs)) == len(hs), "hash collision in ray keys"
    labels = np.arange(len(S))
    perms = []
    for sig, d in gens:
        new = np.zeros_like(S)
        new[:, sig] = S * d[sig][None, :].astype(np.complex64)
        new = normalise(new)
        a1, a2 = keys(new)
        hh = a1 * np.int64(1000003) + a2
        pos = np.searchsorted(hs, hh)
        ids = order[pos]
        assert (k1[ids] == a1).all() and (k2[ids] == a2).all()
        perms.append(ids)
    print("generators:", len(perms), flush=True)
    while True:
        old = labels.copy()
        for P in perms:
            m = np.minimum(labels, labels[P])
            labels = np.minimum(m, labels)
            np.minimum.at(labels, P, m)
        # compress
        labels = labels[labels]
        if (labels == old).all():
            break
    meet = np.abs(S[:, np.abs(T) > 0.5]).sum(axis=1) > 0.5
    reps = np.nonzero((labels == np.arange(len(S))) & meet)[0]
    print("orbits:", len(np.unique(labels)), "reps meeting supp t:", len(reps),
          "time %.0fs" % (time.time() - t0), flush=True)
    chunks = [list(map(int, reps[i:i + 10])) for i in range(0, len(reps), 10)]
    done = 0
    found = []
    with Pool(nproc) as pool:
        for first, ln, w in pool.imap_unordered(work, chunks):
            done += ln
            if w:
                found.extend(w)
                print("WITNESS", w, flush=True)
                for wit in w:
                    B = np.array([S[i] for i in wit]).T.astype(complex)
                    c = np.linalg.lstsq(B, T, rcond=None)[0]
                    print("  pieces:", [S[i].tolist() for i in wit], "coeffs", c.round(6), flush=True)
                pool.terminate()
                break
            if done % 200 < 10:
                print("  done", done, "/", len(reps), "time %.0fs" % (time.time() - t0), flush=True)
    print("RESULT:", "chi<=3 witness found" if found else "no witness: chi(t) >= 4",
          "time %.0fs" % (time.time() - t0), flush=True)
