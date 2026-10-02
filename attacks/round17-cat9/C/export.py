"""export class problem (G, q) to rs binary format.  usage: export.py G q out.bin [plant k]"""
import sys, os, pickle, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
def load(g):
    S = np.load(f'{H}/dict_{g}.npy'); meta, orbs = pickle.load(open(f'{H}/dict_{g}.pkl', 'rb'))
    oid = {x: i for i, o in enumerate(orbs) for x in o}; d = len(orbs)
    rep = np.array([o[0] for o in orbs]); w = np.array([bin(x).count('1') for x in rep]); wc = np.array([bin(x & 31).count('1') for x in rep])
    tgt = 1j ** (w // 2); ZC = np.diag((-1.0 + 0j) ** wc); X = np.zeros((d, d), complex)
    for i, x in enumerate(rep): X[oid[x ^ 1023], i] = 1
    Y = 1j * X @ ZC; QS = {'+Z': ZC, '-Z': -ZC, '+X': X, '-X': -X, '+Y': Y, '-Y': -Y}
    cls = {nm: np.flatnonzero(np.linalg.norm(S @ Q.T - S, axis=1) < 1e-9) for nm, Q in QS.items()}
    return S, meta, orbs, tgt, QS, cls
def write(fn, A, psi):
    Vh = np.linalg.svd(A, full_matrices=False)[2]; s = np.linalg.svd(A, compute_uv=False); Bz = Vh[:(s > 1e-9).sum()]
    assert np.linalg.norm(Bz.T @ (Bz.conj() @ psi) - psi) < 1e-9, 'psi not in span'
    A2 = (A @ Bz.conj().T).astype(np.complex128); p2 = (Bz.conj() @ psi).astype(np.complex128)
    with open(fn, 'wb') as f:
        np.array([A2.shape[0], A2.shape[1]], np.int32).tofile(f); A2.tofile(f); p2.tofile(f)
    return A2, p2
if __name__ == '__main__':
    g, q, out = sys.argv[1:4]; S, meta, orbs, tgt, QS, cls = load(g); d = len(orbs)
    A = S[cls[q]]; psi = (np.eye(d) + QS[q]) / 2 @ tgt
    if len(sys.argv) > 4:
        kk = int(sys.argv[5]); rng = np.random.default_rng(11); pl = np.sort(rng.choice(len(A), kk, replace=False)); psi = (rng.normal(size=kk) + 1j * rng.normal(size=kk)) @ A[pl]; print('planted', pl.tolist())
    A2, p2 = write(out, A, psi); print(g, q, A2.shape)
