"""Export exact unit-ray keys for n = 2, 3, 4 (and the snapping set E) for the C++ chain engine.
Key of a ray: canonical form (first entry of modulus > 1e-8 scaled to 1), each entry snapped to its index in E.
Files (in $RANK_DATA_DIR): E.bin (complex128[57]), units{n}.bin (uint8[count, 2^n]).
Run from stabrank/: uv run python ../attacks/round13-pairs/cpp/export_tables.py"""
import sys, os, time, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import pairlib as P
SC = P.SC; w = P.w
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
E = np.array(sorted(E, key=lambda c: (round(abs(c), 9), round(np.angle(c), 9))))
assert abs(E[0]) < 1e-12
print(f'|E| = {len(E)}', flush=True)
E.astype(np.complex128).tofile(SC + 'E.bin')


def snap(v, tol=1e-6):
    nz = np.flatnonzero(np.abs(v) > 1e-8)
    assert len(nz)
    c = v / v[nz[0]]
    d = np.abs(c[:, None] - E[None, :]); idx = np.argmin(d, axis=1)
    assert d[np.arange(len(c)), idx].max() < tol
    return idx.astype(np.uint8)


for n in (2, 3, 4):
    S = np.load(SC + f'stab{n}.npy'); PT = P.PauliTables(n)
    keys = set(); t0 = time.time()
    for i, s in enumerate(S):
        t = P.exact_stab(s); keys.add(snap(t).tobytes())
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
                keys.append if False else keys.add(snap(t + np.conj(w) * lam * u).tobytes())
    arr = np.frombuffer(b''.join(sorted(keys)), dtype=np.uint8).reshape(len(keys), 2 ** n)
    arr.tofile(SC + f'units{n}.bin')
    print(f'n={n}: {len(keys)} unit keys ({time.time()-t0:.0f}s)', flush=True)
