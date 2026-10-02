"""Xi(2) = max stabilizer extent of a rank-2 state.
Any two stabilizer states are Clifford-equivalent to |0^m> tensor (|0^k>, |+^k>),
and xi is multiplicative against a stabilizer factor, so
   Xi(2) = sup_k max_{a,b} xi( a|0^k> + b|+^k> )."""
import sys, numpy as np
from scipy.optimize import linprog
sys.path.insert(0, "/Users/farrokhlabib/Documents/github/analytic_rank/scripts")
from dtop_common import all_stab

def make_lp(S, K):
    N, D = S.shape
    E = np.exp(-1j*2*np.pi*np.arange(K)/K)
    M = (E[None,:,None] * S.conj()[:,None,:]).reshape(N*K, D)
    return np.concatenate([M.real, -M.imag], axis=1), np.ones(N*K)

def sqrt_xi(psi, A, b):
    D = psi.shape[0]
    c = -np.concatenate([psi.real, psi.imag])
    r = linprog(c, A_ub=A, b_ub=b, bounds=[(None,None)]*(2*D), method="highs")
    return -r.fun

if __name__ == "__main__":
    K = 64
    import time
    for k in [1, 2, 3]:
        t0=time.time()
        S, _ = all_stab(k); S = S.astype(np.complex128)
        A, b = make_lp(S, K)
        D = 1 << k
        z = np.zeros(D, complex); z[0] = 1.0          # |0^k>
        p = np.ones(D, complex)/np.sqrt(D)            # |+^k>
        best = (0, None)
        for t in np.linspace(0, np.pi, 61)[:-1]:
            for ph in np.linspace(0, 2*np.pi, 9)[:-1]:
                v = np.cos(t)*z + np.sin(t)*np.exp(1j*ph)*p
                nv = np.linalg.norm(v)
                if nv < 1e-8: continue
                x = sqrt_xi(v/nv, A, b)**2 * np.cos(np.pi/K)**2
                if x > best[0]: best = (x, (t, ph))
        print(f"k={k}: max xi over span(|0^k>,|+^k>) = {best[0]:.5f}   at t={best[1][0]:.4f}  [{time.time()-t0:.0f}s]", flush=True)
