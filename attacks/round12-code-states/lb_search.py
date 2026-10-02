"""Step 4: exhaustive search for psi in the span of <= 5 vocabulary states (5-qubit stabilizer states whose whole
signed group is allowed).  For every triple (i<j<k) all pairs (l<m), l>k, are tested at once through the 3x3 Gram
determinant of (r3, w_l, w_m) in the orthogonal complement of span(v_i, v_j, v_k).
usage: lb_search.py a b c mode [selftest]"""
import sys, os, pickle, time, itertools, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
from codestates import code_state
a, b, c = map(int, sys.argv[1:4]); mode = sys.argv[4]; n = 5; D = 32
pc = [bin(i).count('1') for i in range(D)]
def state_of(group):
    for x0 in range(D):
        v = np.zeros(D, dtype=complex); v[x0] = 1
        for (x, z, s) in group:
            if (x, z) == (0, 0): continue
            w = np.zeros(D, dtype=complex)
            for y in range(D): w[y ^ x] += (1j) ** pc[x & z] * (-1) ** pc[z & y] * v[y]
            v = (v + s * w) / 2
        if np.linalg.norm(v) > 1e-9: return v / np.linalg.norm(v)
V = None; PSI = None
def init(Vv, psi):
    global V, PSI; V, PSI = Vv, psi
def work(i):
    N = len(V); hits = []
    for j in range(i + 1, N):
        for k in range(j + 1, N):
            Q, R_ = np.linalg.qr(np.array([V[i], V[j], V[k]]).T)
            if min(abs(np.diag(R_))) < 1e-8: continue
            r3 = PSI - Q @ (Q.conj().T @ PSI); Rn = np.vdot(r3, r3).real
            if Rn < 1e-16: hits.append((i, j, k)); continue
            Wm = V[k + 1:] - (V[k + 1:] @ Q.conj()) @ Q.T                  # rows w_l
            if len(Wm) == 0: continue
            al = Wm.conj() @ r3; G = Wm.conj() @ Wm.T; g = np.diag(G).real
            one = np.abs(Rn * g - np.abs(al) ** 2) < 1e-10               # r3 parallel to a single w_l
            for l in np.nonzero(one & (g > 1e-10))[0]: hits.append((i, j, k, k + 1 + int(l)))
            detG = np.outer(g, g) - np.abs(G) ** 2
            quad = np.outer(np.abs(al) ** 2, g) + np.outer(g, np.abs(al) ** 2) - 2 * (np.conj(al)[:, None] * G * al[None, :]).real
            det3 = Rn * detG - quad
            ok = (np.abs(det3) < 1e-10) & (detG > 1e-8); ok = np.triu(ok, 1)
            for l, m in zip(*np.nonzero(ok)): hits.append((i, j, k, k + 1 + int(l), k + 1 + int(m)))
    return hits
if __name__ == '__main__':
    groups = pickle.load(open(os.path.join(HERE, f"lb_{a}{b}{c}_vocab_{mode}.pkl"), 'rb'))
    Vv = np.array([state_of(g) for g in groups]); psi = code_state(a, b, c); N = len(Vv)
    rk = np.linalg.matrix_rank(Vv, 1e-8); Qv = np.linalg.qr(Vv.T)[0][:, :rk]
    inspan = np.linalg.norm(psi - Qv @ (Qv.conj().T @ psi)) < 1e-8
    print(f"vocabulary {N} states, span dimension {rk}, psi in span: {inspan}", flush=True)
    if len(sys.argv) > 5:                                                 # planted self-test
        rng = np.random.default_rng(1); idx = sorted(rng.choice(N, 5, replace=False)); psi = (rng.normal(size=5) + 1j * rng.normal(size=5)) @ Vv[idx]
        psi /= np.linalg.norm(psi); print("self-test: planted", idx, flush=True)
    t0 = time.time()
    with Pool(10, initializer=init, initargs=(Vv, psi)) as pool: res = pool.map(work, range(N), chunksize=1)
    hits = [h for r in res for h in r]; good = []
    for h in hits:
        M = Vv[list(h)].T; cf = np.linalg.lstsq(M, psi, rcond=None)[0]
        if np.linalg.norm(M @ cf - psi) < 1e-8: good.append(h)
    print(f"search over all subsets of size <= 5 of the {N} vocabulary states: {len(good)} spanning subsets ({time.time()-t0:.0f}s)", flush=True)
    for h in good[:10]: print("   ", h)
