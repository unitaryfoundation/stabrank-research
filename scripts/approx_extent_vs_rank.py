"""Is xi(psi) <= chi(psi)?  Search rank-r states on n qubits for large extent.
Dual LP:  sqrt(xi) = max_y Re<y,psi>  s.t. |<s_k,y>| <= 1 for all stabilizer states s_k.
Polygonal outer relaxation with K angles gives an UPPER bound on sqrt(xi);
multiplying by cos(pi/K) gives a valid LOWER bound."""
import sys, numpy as np
from scipy.optimize import linprog
sys.path.insert(0, "/Users/farrokhlabib/Documents/github/analytic_rank/scripts")
from dtop_common import all_stab

def make_lp(S, K=48):
    N, D = S.shape
    th = 2*np.pi*np.arange(K)/K
    E = np.exp(-1j*th)                       # K
    M = (E[None,:,None] * S.conj()[:,None,:]).reshape(N*K, D)   # rows: e^{-i th} conj(s)
    A = np.concatenate([M.real, -M.imag], axis=1)               # Re( e^{-ith} <s,y> ), y=(yr,yi)
    b = np.ones(N*K)
    return A, b

def xi_of(psi, A, b, K=48):
    D = psi.shape[0]
    c = -np.concatenate([psi.real, psi.imag])   # maximise Re<y,psi> = yr.pr + yi.pi
    r = linprog(c, A_ub=A, b_ub=b, bounds=[(None,None)]*(2*D), method="highs")
    up = -r.fun
    return (up*np.cos(np.pi/K))**2, up**2       # (lower bound, upper bound) on xi

if __name__ == "__main__":
    n = int(sys.argv[1]); rmax = int(sys.argv[2]); trials = int(sys.argv[3])
    S, _ = all_stab(n); S = S.astype(np.complex128)
    print(f"n={n}: {S.shape[0]} stabilizer states", flush=True)
    A, b = make_lp(S)
    rng = np.random.default_rng(7)
    for r in range(2, rmax+1):
        best = 0.0; arg=None
        for t in range(trials):
            idx = rng.choice(S.shape[0], size=r, replace=False)
            cc = rng.normal(size=r) + 1j*rng.normal(size=r)
            v = cc @ S[idx]
            nv = np.linalg.norm(v)
            if nv < 1e-6: continue
            v = v/nv
            lo, up = xi_of(v, A, b)
            if lo > best: best, arg = lo, (idx.tolist(), cc)
        print(f"  n={n} r={r}: max xi found = {best:.5f}  (r = {r})", flush=True)
