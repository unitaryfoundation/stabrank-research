"""Exact decision of nu(T^6) <= 4 (four units).  The chain (nu_chain 6 4) leaves 13 admissible classes; here
1. the true cheap set C = {(Q,sigma): nu(Pi_{-sigma Q} T^6) <= 3} is computed with the exact k=3 solver per class,
2. the vocabulary V (pair rays whose agreement subgroup lies in C, stabilizer rays whose Lagrangian does),
3. an exact search for T^6 in the span of 4 rays of V: for v1 over symmetry-orbit representatives and every v2,
   project out span(T^6, v1, v2) and look for two remaining rays with parallel images (KD-tree), verify by lstsq.
Run from stabrank/: uv run python ../attacks/round13-pairs/t6_k4.py"""
import sys, os, time, pickle, numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pairlib as P
SC = P.SC; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
tabs = {n: np.load(SC + f'pairtable{n}.npy') for n in (3, 4)}
proj = {4: P.Projector(4), 5: P.Projector(5)}
solver = P.PairSolver(tabs, proj, verbose=False)
n = 6; psi = P.Tn(n)
sym = P.TSymmetry(n); orbits = sym.pauli_orbits()
t0 = time.time()
C = set(); table = []
for orb in orbits:
    x, z, s = orb[0]; nm = P.pauli_name(x, z, n)
    U, sigma = P.clifford_to_Zlast(nm)
    A, B, beta = P.slices(psi, n, U, -s, sigma)
    ok, wit = solver.le_pairs(A, n - 1, 3)
    print(f'class {"+" if s>0 else "-"}{nm} (orbit {len(orb)}): nu(projection) <= 3: {ok}  ({time.time()-t0:.0f}s)', flush=True)
    table.append((s, nm, len(orb), ok))
    if ok:
        C |= set(orb)
print(f'true cheap set: {len(C)} signed Paulis', flush=True)
V, info = solver.vocabulary(C, n)
ns = sum(1 for i in info if i[0] == 'single')
print(f'vocabulary: {len(V)} rays ({ns} singletons)  ({time.time()-t0:.0f}s)', flush=True)
np.save(os.path.join(OUT, 't6_k4_vocab.npy'), V)
pickle.dump(dict(C=C, table=table), open(os.path.join(OUT, 't6_k4_cheap.pkl'), 'wb'))
if len(V) == 0:
    print('RESULT: nu(T^6) <= 4 is False (empty vocabulary)'); sys.exit()
N = len(V)
psi_n = psi / np.linalg.norm(psi)
M = np.eye(2 ** n) - np.outer(psi_n, psi_n.conj())
reps = sym.orbit_reps_on_rays(V)
print(f'{len(reps)} orbit representatives for v1 out of {N}', flush=True)
found = None
W0 = V @ M.T                     # rows: M v
for cnt, j1 in enumerate(reps):
    w1 = W0[j1]
    if np.linalg.norm(w1) < 1e-7:
        continue
    w1 = w1 / np.linalg.norm(w1)
    M1 = M - np.outer(w1, w1.conj())
    W1 = V @ M1.T
    for j2 in range(N):
        if j2 == j1:
            continue
        w2 = W1[j2]
        if np.linalg.norm(w2) < 1e-7:      # T^6 in span(v1, v2): would be <= 2 units
            A = np.stack([V[j1], V[j2]], axis=1); c, *_ = np.linalg.lstsq(A, psi, rcond=None)
            if np.linalg.norm(A @ c - psi) < 1e-6:
                found = [(c[0], j1), (c[1], j2)]; break
            continue
        w2 = w2 / np.linalg.norm(w2)
        M2 = M1 - np.outer(w2, w2.conj())
        W2 = V @ M2.T
        Wn, ok = P.unit_ray(W2)
        zero = np.flatnonzero(~ok)
        for j in zero:
            if j in (j1, j2):
                continue
            A = np.stack([V[j1], V[j2], V[j]], axis=1); c, *_ = np.linalg.lstsq(A, psi, rcond=None)
            if np.linalg.norm(A @ c - psi) < 1e-6:
                found = [(c[0], j1), (c[1], j2), (c[2], j)]; break
        if found:
            break
        idx = np.flatnonzero(ok)
        tree = cKDTree(P.real_embed(Wn[ok]))
        for a, b in tree.query_pairs(1e-5):
            ja, jb = idx[a], idx[b]
            A = np.stack([V[j1], V[j2], V[ja], V[jb]], axis=1); c, *_ = np.linalg.lstsq(A, psi, rcond=None)
            if np.linalg.norm(A @ c - psi) < 1e-6:
                found = [(c[0], j1), (c[1], j2), (c[2], ja), (c[3], jb)]; break
        if found:
            break
    if found:
        break
    if (cnt + 1) % 10 == 0:
        print(f'  v1 {cnt+1}/{len(reps)} ({time.time()-t0:.0f}s)', flush=True)
print(f'RESULT: nu(T^6) <= 4 is {found is not None}  ({time.time()-t0:.0f}s)', flush=True)
if found:
    for c, j in found:
        print(c, info[j])
pickle.dump(dict(found=found, info=info), open(os.path.join(OUT, 't6_k4_result.pkl'), 'wb'))
