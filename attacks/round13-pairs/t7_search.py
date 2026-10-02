"""Exact decision: is T^7 in the span of 5 units of the top vocabulary (13056 pair rays)?   (needs t7_top.py outputs)

Necessary conditions used (unit-projection lemma + exact class verdicts):
  pairs   : G_i cap G_j \\ {I}  inside C3 = {P : nu(A_P) <= 3}   (140 signed Paulis)   -> adjacency matrix
  triples : G_i cap G_j cap G_k = {I}                              (C2 = {P : nu(A_P) <= 2} is empty)
Search: M = I - psi psi^dag.  psi in span(u_1..u_5)  <=>  M u_1, .., M u_5 linearly dependent (or the u_i are dependent,
which is caught as well since a dependent 5-set spans <= 4 dims and is reported through the zero-row / collision tests).
u_1 runs over S_7-orbit representatives (orbits processed by ascending degree and deleted afterwards), u_2 < u_3 over
compatible triangles, and (u_4, u_5), both > u_3, are found as collinear rows after projecting out M u_1, M u_2, M u_3.
Every candidate is verified by least squares on the original vectors.

usage (from stabrank/): uv run python ../attacks/round13-pairs/t7_search.py [K r]     (worker r of K: orbits with index = r mod K)
       PLANT=seed ...  positive control (plants a random admissible 5-set as the target and must recover it)
"""
import os, sys, time, itertools, numpy as np
D = os.environ.get('RANK_DATA_DIR', os.path.expanduser('~/.cache/analytic_rank/rankdata')).rstrip('/') + '/'
n = 7; d = 1 << n; w = np.exp(1j * np.pi / 4); t0 = time.time()
V = np.fromfile(D + 't7_topvocab.bin', dtype=np.complex128).reshape(-1, d); N = len(V)
V = V / np.linalg.norm(V, axis=1)[:, None]
pcnt = np.array([bin(x).count('1') for x in range(d)]); psi = w ** pcnt / np.sqrt(d)
adj = np.unpackbits(np.load(D + 't7_top_adj.npy'), axis=1)[:, :N].astype(bool)
groups = np.load(D + 't7_top_groups.npy')
C3 = np.flatnonzero(np.fromfile(D + 't7_C3.cheap', dtype=np.uint8)); pos = -np.ones(2 << (2 * n), dtype=np.int64); pos[C3] = np.arange(len(C3))
T = np.zeros((N, len(C3)), dtype=bool)                      # T[u] = G_u cap C3
gp = pos[groups]; rows = np.repeat(np.arange(N), 63)[gp.ravel() >= 0]; T[rows, gp.ravel()[gp.ravel() >= 0]] = True
T = np.packbits(T, axis=1)                                   # [N, 18]


def canon_key(v):
    i = np.argmax(np.abs(v) > 1e-6); v = v * (np.abs(v[i]) / v[i]); return (np.round(v, 6) + (0.0 + 0.0j)).tobytes()   # + 0 removes negative zeros


# ---- S_7 orbits of the vocabulary (qubit permutations act by permuting index bits)
keyidx = {canon_key(V[i]): i for i in range(N)}; assert len(keyidx) == N
parent = np.arange(N)
def find(a):
    while parent[a] != a: parent[a] = parent[parent[a]]; a = parent[a]
    return a
idx = np.arange(d)
for q in range(n - 1):
    a, b = q, q + 1; ba, bb = (idx >> a) & 1, (idx >> b) & 1
    perm = idx ^ ((ba ^ bb) << a) ^ ((ba ^ bb) << b)
    for i in range(N):
        j = keyidx.get(canon_key(V[i][perm]))
        assert j is not None, 'vocabulary not closed under S_7'
        ra, rb = find(i), find(j)
        if ra != rb: parent[ra] = rb
root = np.array([find(i) for i in range(N)]); orbs = {}
for i, r in enumerate(root): orbs.setdefault(r, []).append(i)
deg = adj.sum(1); orbits = sorted(orbs.values(), key=lambda o: (deg[o[0]], len(o)))
print(f'{len(orbits)} S_7-orbits; sizes {sorted(len(o) for o in orbits)[:5]}..{max(len(o) for o in orbits)}; degrees {deg[orbits[0][0]]}..{deg[orbits[-1][0]]}  ({time.time()-t0:.0f}s)', flush=True)

PLANT = os.environ.get('PLANT')                                # positive control: plant a random admissible 5-set as the target
if PLANT:
    prng = np.random.default_rng(int(PLANT)); Tb = np.unpackbits(T, axis=1).astype(bool)
    while True:
        ids = [int(prng.integers(N))]
        for _ in range(4):
            okc = adj[ids].all(axis=0)
            for i, j in itertools.combinations(ids, 2): okc &= ~(Tb & Tb[i] & Tb[j]).any(axis=1)
            cs = np.flatnonzero(okc)
            if len(cs) == 0: break
            ids.append(int(prng.choice(cs)))
        if len(ids) == 5: break
    cf = prng.normal(size=5) + 1j * prng.normal(size=5); psi = cf @ V[ids]; psi = psi / np.linalg.norm(psi)
    print(f'PLANTED target: units {sorted(ids)}', flush=True)
M = np.eye(d) - np.outer(psi, psi.conj()); W0 = V @ M.T       # rows M v_i
rng = np.random.default_rng(1); r1 = rng.normal(size=d) + 1j * rng.normal(size=d); r2 = rng.normal(size=d) + 1j * rng.normal(size=d)
solutions = []


def verify(ids):
    A = V[list(ids)].T; c, *_ = np.linalg.lstsq(A, psi, rcond=None); res = np.linalg.norm(A @ c - psi)
    if res < 1e-9:
        solutions.append((sorted(ids), c)); print(f'*** SOLUTION {sorted(ids)} residual {res:.1e} coef {np.round(c, 5)}', flush=True)
    return res < 1e-9


def search_u1(u1, alive):
    ntri = ncand = 0
    w1 = W0[u1]; n1 = np.linalg.norm(w1)
    if n1 < 1e-9: verify([u1]); return 0, 0
    w1 = w1 / n1
    S1 = np.flatnonzero(adj[u1] & alive)
    X1 = W0[S1] - np.outer(W0[S1] @ w1.conj(), w1)           # rows orthogonal to w1
    A1 = adj[np.ix_(S1, S1)]; T1 = T[S1] & T[u1]              # T1[c] = G_1 cap G_c cap C3
    for a, u2 in enumerate(S1):
        x2 = X1[a]; n2 = np.linalg.norm(x2)
        if n2 < 1e-9: verify([u1, u2]); continue
        w2 = x2 / n2
        ok = A1[a] & (S1 > u2) & ~(T1 & T[u2]).any(axis=1)   # compatible with u2, larger index, triple (1,2,c) trivial
        loc = np.flatnonzero(ok)
        if len(loc) < 3: continue
        S12 = S1[loc]; X2 = X1[loc] - np.outer(X1[loc] @ w2.conj(), w2)
        A12 = A1[np.ix_(loc, loc)]; T12a = T1[loc]; T12b = T[S12] & T[u2]
        nr2 = np.linalg.norm(X2, axis=1)
        for z in np.flatnonzero(nr2 < 1e-9): verify([u1, u2, S12[z]])
        for b in range(len(loc) - 2):
            u3 = S12[b]
            if nr2[b] < 1e-9: continue
            c = np.flatnonzero(A12[b, b + 1:] & ~(T12a[b + 1:] & T[u3]).any(axis=1) & ~(T12b[b + 1:] & T[u3]).any(axis=1)) + b + 1
            if len(c) < 2: continue
            ntri += 1; ncand += len(c)
            w3 = X2[b] / nr2[b]; R = X2[c] - np.outer(X2[c] @ w3.conj(), w3); nr = np.linalg.norm(R, axis=1)
            for z in np.flatnonzero(nr < 1e-9): verify([u1, u2, u3, S12[c[z]]])
            g = nr >= 1e-9
            if g.sum() < 2: continue
            c = c[g]; R = R[g] / nr[g][:, None]; k1 = np.abs(R @ r1); o = np.argsort(k1); dk = np.diff(k1[o])
            for e in np.flatnonzero(dk < 1e-8):
                # collinear candidates: equal phase-invariant signatures (check the run of near-equal keys around e)
                f = e + 1
                while f < len(o) and k1[o[f]] - k1[o[e]] < 1e-8:
                    i4, i5 = o[e], o[f]
                    if abs(abs(R[i4] @ R[i5].conj()) - 1) < 1e-8: verify([u1, u2, u3, S12[c[i4]], S12[c[i5]]])
                    f += 1
    return ntri, ncand


if PLANT:
    t1 = time.time(); ntri, ncand = search_u1(min(ids), np.ones(N, dtype=bool))
    found = any(sol[0] == sorted(ids) for sol in solutions)
    print(f'CONTROL: u1 = {min(ids)}: {ntri} triangles, {ncand} candidates; planted set recovered: {found}  [{time.time()-t1:.0f}s]'); sys.exit(0 if found else 1)
lo, hi = 0, len(orbits); K = int(sys.argv[1]) if len(sys.argv) > 1 else 1; rr = int(sys.argv[2]) if len(sys.argv) > 2 else 0   # worker rr of K (stride)
alive = np.ones(N, dtype=bool)
for oi, O in enumerate(orbits):
    if oi >= hi: break
    if oi % K == rr:
        t1 = time.time(); ntri, ncand = search_u1(O[0], alive)
        print(f'orbit {oi}/{len(orbits)} (size {len(O)}, rep {O[0]}, deg {int((adj[O[0]] & alive).sum())}): {ntri} triangles, {ncand} candidates, {len(solutions)} solutions  [{time.time()-t1:.0f}s, total {time.time()-t0:.0f}s]', flush=True)
    alive[O] = False
print(f'DONE worker {rr}/{K}: {len(solutions)} solutions  [{time.time()-t0:.0f}s]')
