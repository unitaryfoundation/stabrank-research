"""Exact re-verification of the T^4 and T^6 results, independent of the rounded hash keys of pairlib.

Every unit ray (stabilizer ray or pair ray t + conj(w) lam u, entries of t,u in {0,+-1,+-i}) has entries in
    A = {z1 + w^odd z2 : z1, z2 in {0,+-1,+-i}},
so after dividing by its first nonzero entry every entry lies in the finite set E = {a/b : a, b in A, b != 0} u {0}
(16th roots of unity times one of 7 moduli; min separation ~0.05).  Snapping each entry of a canonical form to the
nearest element of E with tolerance 1e-6 gives an exact key; a vector with an entry farther than 1e-6 from E is
provably not a unit ray (float error here is ~1e-13).

For every signed 6-qubit Pauli class (Q,sigma) and every signed 5-qubit Pauli (Q',sigma') the 4-qubit vector
Pi_{-sigma' Q'} Pi_{-sigma Q} T^6 is tested for being a unit ray; the theorem needs < 15 hits per class (a pair's
agreement subgroup on 5 qubits has 15 non-identity elements; a singleton's signed Lagrangian 31).
For T^4 the 3-qubit projections are tested; the theorem needs < 7 hits (agreement subgroup on 4 qubits)."""
import sys, os, time, hashlib, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pairlib as P
SC = P.SC
w = P.w

zs = [0, 1, -1, 1j, -1j]
Aset = {}
for z1 in zs:
    for z2 in zs:
        for o in (1, 3, 5, 7):
            val = z1 + w ** o * z2
            Aset[complex(np.round(val, 9))] = val
Avals = np.array(list(Aset.values()))
E = [0]
for a in Avals:
    for b in Avals:
        if abs(b) > 1e-9:
            E.append(a / b)
E = np.array(E)
E = E[np.unique(np.round(E, 9), return_index=True)[1]]
sep = min(abs(E[i] - E[j]) for i in range(len(E)) for j in range(i))
print(f'|E| = {len(E)}, min separation {sep:.4f}', flush=True)


def snap_key(v, tol=1e-6):
    """exact key of the ray of v, or None if v is provably not a unit ray. 0 -> b'zero'."""
    nz = np.flatnonzero(np.abs(v) > 1e-8)
    if len(nz) == 0:
        return b'zero'
    c = v / v[nz[0]]
    d = np.abs(c[:, None] - E[None, :])
    idx = np.argmin(d, axis=1)
    if d[np.arange(len(c)), idx].max() > tol:
        return None
    return idx.astype(np.uint8).tobytes()


def unit_keys(n):
    S = np.load(SC + f'stab{n}.npy'); PT = P.PauliTables(n)
    keys = {b'zero'}
    t0 = time.time()
    for i, s in enumerate(S):
        t = P.exact_stab(s)
        k = snap_key(t); assert k is not None; keys.add(k)
        allv = PT.apply_all(t); seen = {}
        for Pi in range(4 ** n):
            kk = P.key(allv[Pi])
            if kk not in seen:
                seen[kk] = allv[Pi]
        assert len(seen) == 2 ** n
        for kk, u in seen.items():
            if kk == P.key(t):
                continue
            for lam in P.LAMS:
                k = snap_key(t + np.conj(w) * lam * u); assert k is not None; keys.add(k)
        if i % 10000 == 0:
            print(f'  n={n}: {i}/{len(S)} ({time.time()-t0:.0f}s)', flush=True)
    return keys


def is_unit(v, keys):
    k = snap_key(v)
    return k is not None and k in keys


t0 = time.time()
K3 = unit_keys(3); print(f'3-qubit unit keys: {len(K3)} (expect 16201) ({time.time()-t0:.0f}s)', flush=True)
assert len(K3) == 16201
K4 = unit_keys(4); print(f'4-qubit unit keys: {len(K4)} (expect 1138321) ({time.time()-t0:.0f}s)', flush=True)
assert len(K4) == 1138321

# T^4
proj4 = P.Projector(4); T4 = P.Tn(4); cnt = 0
for (x, z) in proj4.U:
    for s in (1, -1):
        A, _ = proj4.project(T4, x, z, -s)
        cnt += is_unit(A, K3)
print(f'T^4: signed 4-qubit Paulis whose projection is a unit: {cnt} of 510  (a 2-unit decomposition needs >= 7)', flush=True)

# T^6
proj5 = P.Projector(5); T6 = P.Tn(6); sym = P.TSymmetry(6); orbits = sym.pauli_orbits()
if os.environ.get('ALL'):   # no symmetry: every signed Pauli is its own class
    orbits = [[p] for orb in orbits for p in orb]
worst = 0; total = 0
for orb in orbits:
    x, z, s = orb[0]; nm = P.pauli_name(x, z, 6)
    U, sigma = P.clifford_to_Zlast(nm)
    A, B, beta = P.slices(T6, 6, U, -s, sigma)
    cnt = 0
    for (x2, z2) in proj5.U:
        for s2 in (1, -1):
            A2, _ = proj5.project(A, x2, z2, -s2)
            cnt += is_unit(A2, K4); total += 1
    worst = max(worst, cnt)
    print(f'class {"+" if s>0 else "-"}{nm} (orbit {len(orb)}): 5-qubit signed Paulis whose projection is a unit: {cnt} of 2046', flush=True)
print(f'{total} projections tested; max hits per class: {worst}  (a 2-unit decomposition of the projection needs >= 15)  ({time.time()-t0:.0f}s)', flush=True)
