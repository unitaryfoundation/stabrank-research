"""Half-symmetric Pauli pairs: a in a G-invariant 7-qubit vocabulary, u = P a any Pauli translate, pair-vector a + omega*mu*u.
Search k pair-vectors whose span contains T^7 (a hit gives chi(T^{n+6}) <= k chi(T^n)).
usage: pairhalf.py GROUP k restarts kicks seed"""
import numpy as np, sys, time, itertools
import pairsym as P
spec, k, restarts, kicks, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
P.FOLD = 0; P.init(7); gens = P.parse_group(spec)
Q, voc = P.vocabulary(gens)
D = 128; idx = np.arange(D); pc = np.array([bin(i).count('1') for i in range(D)]); w = P.W8
def pauli(v, x, z): return ((1j ** pc[x & z]) * np.where(pc[z & idx] & 1, -1, 1) * v)[idx ^ x]
def canon_key(v):
    j = np.argmax(np.abs(v) > 1e-9); c = v / v[j]; return tuple(np.round(c, 5).view(float))
t0 = time.time(); vecs = []; meta = []
for ai, a in enumerate(voc):
    seen = {canon_key(a)}
    for x in range(D):
        for z in range(D):
            if x == 0 and z == 0: continue
            u = pauli(a, x, z); key = canon_key(u)
            if key in seen: continue
            seen.add(key)
            for mu in (1, 1j, -1, -1j):
                vecs.append(a + w * mu * u); meta.append((ai, x, z, mu))
    if len(seen) != D: print("warning: eigenbasis size", len(seen), "for a", ai)
Wm = np.array(vecs); tau = np.array([w ** pc[x] for x in range(D)]) / np.sqrt(D)
print(f"[{spec}] {len(voc)} symmetric a's -> {len(vecs)} pair-vectors ({time.time()-t0:.0f}s); T^7 in span: {np.linalg.norm(np.linalg.lstsq(Wm.T, tau, rcond=None)[0] @ Wm - tau) < 1e-8}", flush=True)
t0 = time.time(); (E, S), hit = P.local_search(Wm, tau, k, restarts, kicks, seed)
print(f"[{spec}] k={k}: {'HIT' if hit else 'no hit'}; best residual^2 {E:.3e} ({time.time()-t0:.0f}s)", flush=True)
if hit:
    np.save(f"pairhalf_hit_{spec}_k{k}.npy", np.array([vecs[i] for i in S])); print("  meta:", [meta[i] for i in S], flush=True)
