"""rho_q = exact rank of P_q cat_10 inside class q (states of the G-dictionary stabilised by the fixed signed Pauli q)."""
import sys, os, pickle, time, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from ranksearch import rank_le, verify
g, qname, kmax = sys.argv[1], sys.argv[2], int(sys.argv[3])
S = np.load(f'{H}/dict_{g}.npy'); meta, orbs = pickle.load(open(f'{H}/dict_{g}.pkl', 'rb'))
oid = {x: i for i, o in enumerate(orbs) for x in o}; d = len(orbs)
rep = np.array([o[0] for o in orbs]); w = np.array([bin(x).count('1') for x in rep]); wc = np.array([bin(x & 31).count('1') for x in rep])
tgt = 1j ** (w // 2); ZC = np.diag((-1.0 + 0j) ** wc); X = np.zeros((d, d), complex)
for i, x in enumerate(rep): X[oid[x ^ 1023], i] = 1
Y = 1j * X @ ZC; QS = {'+Z': ZC, '-Z': -ZC, '+X': X, '-X': -X, '+Y': Y, '-Y': -Y}
Q = QS[qname]; cls = np.flatnonzero(np.linalg.norm(S @ Q.T - S, axis=1) < 1e-9); A = S[cls]; psi = (np.eye(d) + Q) / 2 @ tgt
# reduce coordinates to the span of A (orthonormal) to speed up
U, s, Vh = np.linalg.svd(A, full_matrices=False); r = (s > 1e-9).sum(); Bz = Vh[:r]; A2 = A @ Bz.conj().T; psi2 = Bz.conj() @ psi
assert np.linalg.norm(Bz.T @ psi2 - psi) < 1e-9
t0 = time.time()
def log(m): print(m, flush=True)
log(f'{g} class {qname}: {len(cls)} states, dim {r}')
if len(sys.argv) > 4:                                   # positive control: planted random combination of kk states
    kk = int(sys.argv[4]); rng = np.random.default_rng(7); pl = np.sort(rng.choice(len(cls), kk, replace=False))
    psi2 = (rng.normal(size=kk) + 1j * rng.normal(size=kk)) @ A2[pl]; log(f'PLANTED control: {pl.tolist()}')
for k in range(1, kmax + 1):
    sol = rank_le(psi2, A2, k, log=log, tag=f'{g}{qname}')
    log(f'  rank <= {k}: {sol is not None}   ({time.time()-t0:.0f}s)')
    if sol is not None:
        log(f'  solution: class idx {list(map(int, sol))} dict idx {cls[sol].tolist()} coeffs {np.round(verify(psi2, A2, sol)[1], 6).tolist()}'); break
