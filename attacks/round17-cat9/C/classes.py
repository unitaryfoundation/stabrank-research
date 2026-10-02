import sys, pickle, numpy as np
g = sys.argv[1]; import os; H = os.path.dirname(os.path.abspath(__file__))
S = np.load(f'{H}/dict_{g}.npy'); meta, orbs = pickle.load(open(f'{H}/dict_{g}.pkl', 'rb'))
oid = {x: i for i, o in enumerate(orbs) for x in o}; d = len(orbs)
rep = np.array([o[0] for o in orbs]); w = np.array([bin(x).count('1') for x in rep]); wc = np.array([bin(x & 31).count('1') for x in rep])
tgt = 1j ** (w // 2)
ZC = np.diag((-1.0 + 0j) ** wc); X = np.zeros((d, d), complex)
for i, x in enumerate(rep): X[oid[x ^ 1023], i] = 1
Y = 1j * X @ ZC
QS = {'+Z': ZC, '-Z': -ZC, '+X': X, '-X': -X, '+Y': Y, '-Y': -Y}
cls = {}
for nm, Q in QS.items():
    cls[nm] = np.flatnonzero(np.linalg.norm(S @ Q.T - S, axis=1) < 1e-9)
print(g, 'N', len(S), {k: len(v) for k, v in cls.items()}, 'total', sum(len(v) for v in cls.values()))
for nm, Q in QS.items():
    P = (np.eye(d) + Q) / 2; pt = P @ tgt; A = S[cls[nm]]
    c = np.linalg.lstsq(A.T, pt, rcond=None)[0]
    print(nm, 'norm of projection', np.linalg.norm(pt), 'rank of class span', np.linalg.matrix_rank(A), 'proj in span resid', np.linalg.norm(A.T @ c - pt))
