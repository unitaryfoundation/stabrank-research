"""positive control: QPG's 9-term decomposition of cat_10 (gluing of two cat_6 over blocks C|P) lies in the G-dictionary."""
import sys, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from export import load
g = sys.argv[1]; S, meta, orbs, tgt, QS, cls = load(g)
def key(v):
    nz = np.flatnonzero(np.abs(v) > 1e-9); v = v / v[nz[0]]; return (np.round(v, 6) + (0.0 + 0.0j)).tobytes()
DK = {key(v): i for i, v in enumerate(S)}
w6 = np.array([bin(x).count('1') for x in range(64)])
E6 = (w6 % 2 == 0).astype(complex); K6 = E6 * (-1.0) ** (w6 // 2); GHZ = np.zeros(64, complex); GHZ[0] = 1; GHZ[63] = -1j
cat6 = (-1 + 1j) / 2 * E6 + (-1 - 1j) / 2 * K6 + 2 * GHZ; assert np.allclose(cat6, np.where(w6 % 2 == 0, 1j ** (w6 // 2), 0))
terms6 = [((-1 + 1j) / 2, E6), ((-1 - 1j) / 2, K6), (2, GHZ)]
full = np.zeros(1024, complex); idx = []; cf = []
for c1, a in terms6:
    for c2, b in terms6:
        A = a.reshape(2, 32); B = b.reshape(2, 32)          # bit 5 (glue qubit) is the high bit
        v = np.kron(B[0], A[0]) - 1j * np.kron(B[1], A[1])  # index = xP*32 + xC
        full += c1 * c2 * v
        f = np.array([v[o[0]] for o in orbs]); assert all(np.allclose(v[o], v[o[0]]) for o in orbs), 'term not invariant'
        idx.append(DK[key(f)]); cf.append(c1 * c2 * f[np.flatnonzero(np.abs(f) > 1e-9)[0]])
wt = np.array([bin(x).count('1') for x in range(1024)]); assert np.allclose(full, np.where(wt % 2 == 0, 1j ** (wt // 2), 0))
print(g, 'QPG 9 terms are dictionary elements', idx)
c = np.linalg.lstsq(S[idx].T, tgt, rcond=None)[0]; print(' residual', np.linalg.norm(S[idx].T @ c - tgt))
inv = {i: nm for nm, ii in cls.items() for i in ii}; print(' classes', [inv[i] for i in idx])
