"""Xi(r) = max stabilizer extent of a rank-r state.
 Xi(r) = max over spans V of r stabilizer states of  max_{y in D} ||P_V y||^2,
 D = {y : |<s,y>| <= 1 for all stabilizer s}.  Alternating maximisation."""
import sys, numpy as np
from scipy.optimize import linprog
sys.path.insert(0, "/Users/farrokhlabib/Documents/github/analytic_rank/scripts")
from dtop_common import all_stab

def make_lp(S, K=48):
    N, D = S.shape
    E = np.exp(-1j*2*np.pi*np.arange(K)/K)
    M = (E[None,:,None] * S.conj()[:,None,:]).reshape(N*K, D)
    return np.concatenate([M.real, -M.imag], axis=1), np.ones(N*K), K

def dual(psi, A, b):
    D = psi.shape[0]
    c = -np.concatenate([psi.real, psi.imag])
    r = linprog(c, A_ub=A, b_ub=b, bounds=[(None,None)]*(2*D), method="highs")
    y = r.x[:D] + 1j*r.x[D:]
    return -r.fun, y

if __name__ == "__main__":
    n = int(sys.argv[1]); rmax = int(sys.argv[2]); trials = int(sys.argv[3])
    S, _ = all_stab(n); S = S.astype(np.complex128)
    A, b, K = make_lp(S)
    fac = np.cos(np.pi/K)**2
    print(f"n={n}: {S.shape[0]} stabilizer states, K={K}", flush=True)
    rng = np.random.default_rng(11)
    for r in range(1, rmax+1):
        best = 0.0
        for t in range(trials):
            idx = rng.choice(S.shape[0], size=r, replace=False)
            Q = np.linalg.qr(S[idx].conj().T)[0]
            cc = rng.normal(size=Q.shape[1]) + 1j*rng.normal(size=Q.shape[1])
            psi = Q @ cc; psi /= np.linalg.norm(psi)
            for _ in range(8):
                val, y = dual(psi, A, b)
                py = Q @ (Q.conj().T @ y)
                npy = np.linalg.norm(py)
                if npy < 1e-9: break
                newpsi = py/npy
                if np.linalg.norm(newpsi-psi) < 1e-10: break
                psi = newpsi
            val, _ = dual(psi, A, b)
            if val**2*fac > best: best = val**2*fac
        print(f"  Xi({r}) >= {best:.5f}   [r = {r}]", flush=True)
