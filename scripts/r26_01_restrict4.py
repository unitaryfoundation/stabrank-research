"""r26_01_restrict4.py -- lower bounds for chi(u (x) u), u = 1_{|y|<=1} on 3 qubits
(= t_2^{(x)2} at n0 = 4, Lemma 1.1), by restriction to all affine 4-flats F of
F_2^6: chi(u (x) u) >= chi(1_{(P x P) cap F}) computed on 4 qubits.

Steps: enumerate the 2604 affine 4-flats, take X = (P x P) cap F in flat
coordinates, canonicalise X under AGL(4,2) (all 322560 maps), and for each class
decide chi(1_X) <= 3 exactly with r26_01_stab.rank_le3, s1 running over orbit
representatives (under the affine stabiliser of X) of the stabilizer rays meeting X.

Usage: python3 scripts/r26_01_restrict4.py uu
       python3 scripts/r26_01_restrict4.py Q SEED   (S0170 at d=2, d'=6: a random
         pencil q1,q2 on F_2^6 with q1, q2, q1+q2 of alternating rank 6, chosen by SEED;
         target set Z = {q1 = q2 = 0})
"""
import sys, itertools, time
import numpy as np
sys.path.insert(0, 'scripts')
from r26_01_stab import enum_stab, rank_le3

mode = sys.argv[1] if len(sys.argv) > 1 else 'uu'
if mode == 'uu':
    P = [0, 1, 2, 4]
    PP = set(y + 8 * yp for y in P for yp in P)
else:
    rng = np.random.default_rng(int(sys.argv[2]))

    def f2rank(M):
        M = M.copy() % 2
        r = 0
        for c in range(M.shape[1]):
            piv = [i for i in range(r, M.shape[0]) if M[i, c]]
            if not piv:
                continue
            M[[r, piv[0]]] = M[[piv[0], r]]
            for i in range(M.shape[0]):
                if i != r and M[i, c]:
                    M[i] ^= M[r]
            r += 1
        return r

    while True:
        U1 = np.triu(rng.integers(0, 2, (6, 6)), 1)
        U2 = np.triu(rng.integers(0, 2, (6, 6)), 1)
        A1, A2 = U1 + U1.T, U2 + U2.T
        if min(f2rank(A1), f2rank(A2), f2rank(A1 + A2)) == 6:
            break
    l1, l2 = rng.integers(0, 2, 6), rng.integers(0, 2, 6)
    c1, c2 = rng.integers(0, 2), rng.integers(0, 2)

    def qv(U, l, c, x):
        b = np.array([(x >> j) & 1 for j in range(6)])
        return int((b @ U @ b + l @ b + c) % 2)

    PP = set(x for x in range(64) if qv(U1, l1, c1, x) == 0 and qv(U2, l2, c2, x) == 0)
    print("pencil: U1 =", U1.tolist(), "l1 =", l1.tolist(), "c1 =", int(c1))
    print("        U2 =", U2.tolist(), "l2 =", l2.tolist(), "c2 =", int(c2))
    print("Z =", sorted(PP), "|Z| =", len(PP), flush=True)


def vec_to_int(bits):
    return sum(b << j for j, b in enumerate(bits))


# all affine 4-flats of F_2^6: linear 4-subspaces via RREF bases, then cosets
def subspaces(n, k):
    out = set()
    for cols in itertools.combinations(range(n), k):
        free = [c for c in range(n) if c not in cols]
        # RREF: row i has 1 at pivot cols[i], zeros at other pivots, free entries
        # only in free columns to the right of the pivot
        slots = [(i, f) for i in range(k) for f in free if f > cols[i]]
        for vals in itertools.product([0, 1], repeat=len(slots)):
            rows = [[0] * n for _ in range(k)]
            for i in range(k):
                rows[i][cols[i]] = 1
            for (i, f), v in zip(slots, vals):
                rows[i][f] = v
            out.add(tuple(vec_to_int(r) for r in rows))
    return list(out)


def span_pts(gens):
    pts = [0]
    for g in gens:
        pts = pts + [p ^ g for p in pts]
    return pts


flats = []
seen = set()
for gens in subspaces(6, 4):
    L = span_pts(list(gens))
    for c in range(64):
        key = frozenset(p ^ c for p in L)
        if key in seen:
            continue
        seen.add(key)
        flats.append((c, gens))
print("affine 4-flats:", len(flats), flush=True)

# AGL(4,2) as permutations of 16 points
mats = []
for cols in itertools.product(range(1, 16), repeat=4):
    if len(set(span_pts(list(cols)))) == 16:
        mats.append(cols)
perms = []
for cols in mats:
    lin = [0] * 16
    for z in range(16):
        v = 0
        for j in range(4):
            if (z >> j) & 1:
                v ^= cols[j]
        lin[z] = v
    for b in range(16):
        perms.append([l ^ b for l in lin])
perms = np.array(perms, dtype=np.int64)
print("AGL(4,2) size:", len(perms), flush=True)


def canon_set(X):
    acc = np.zeros(len(perms), dtype=np.int64)
    for z in X:
        acc += np.int64(1) << perms[:, z]
    return int(acc.min())


classes = {}
for c, gens in flats:
    X = []
    for z in range(16):
        x = c
        for j in range(4):
            if (z >> j) & 1:
                x ^= gens[j]
        if x in PP:
            X.append(z)
    key = canon_set(X)
    classes.setdefault(key, (len(X), X, c, gens))
print("classes of restricted sets:", len(classes), "sizes:", sorted(v[0] for v in classes.values()), flush=True)

S = enum_stab(4)
index = {tuple(np.concatenate([r.real, r.imag]).astype(int)): k for k, r in enumerate(S)}


def ray_key(v):
    nz = np.nonzero(np.abs(v) > 0.5)[0][0]
    w = v / v[nz]
    w = np.round(w.real) + 1j * np.round(w.imag)
    return tuple(np.concatenate([w.real, w.imag]).astype(int))


def orbit_reps(Xset, cand):
    """Orbit representatives of rays in cand under affine maps preserving Xset."""
    mask = sum(1 << z for z in Xset)
    G = [p for p in perms if sum(1 << int(p[z]) for z in Xset) == mask]
    rep = {}
    reps = []
    for k in cand:
        if k in rep:
            continue
        reps.append(k)
        orb = []
        for p in G:
            v = np.zeros(16, complex)
            v[p] = S[k]          # v(p(z)) = s(z)
            orb.append(index[ray_key(v)])
        for o in orb:
            rep[o] = k
    return reps, len(G)


results = []
for key, (size, X, c, gens) in sorted(classes.items(), key=lambda kv: -kv[1][0]):
    t = np.zeros(16, complex)
    t[X] = 1
    meet = np.nonzero(np.abs(S[:, X]).sum(axis=1) > 0.5)[0]
    reps, gsize = orbit_reps(set(X), [int(k) for k in meet])
    t0 = time.time()
    w = rank_le3(t, S, s1_indices=reps, stop_first=True)
    verdict = ("chi<=%d" % len(w[0])) if w else ("chi=0 (empty)" if size == 0 else "chi>=4")
    print("class |X|=%d X=%s flat=(%d,%s) |Stab|=%d #s1=%d -> %s (%.0fs)"
          % (size, X, c, gens, gsize, len(reps), verdict, time.time() - t0), flush=True)
    results.append((size, X, verdict))
print("SUMMARY:", [(r[0], r[2]) for r in results])
