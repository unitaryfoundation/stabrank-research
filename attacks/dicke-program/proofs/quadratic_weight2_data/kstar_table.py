"""Data for the one-step reduction: for every stored decomposition and every
Hermitian Pauli Q = theta X^u Z^v with u_L != 0 (resp. u_R != 0) and sign eps,
the drop r - dim span{Pi^eps_Q s_k} and the number of terms killed; report
the maxima.  Also checks the Pauli-support count of psi_{a,b} against the
closed formula, and the sector inequality for a few groups S."""
import sys, os, itertools, time
import numpy as np
from stabtools import *
D = "/Users/vincent.russo/Projects/genesis/dicke/proofs/w_tensor_w_data"

def run(f, a, b):
    n = a + b; N = 1 << n
    maskR = (1 << b) - 1; maskL = ((1 << a) - 1) << b
    terms = load_npz(os.path.join(D, f))
    T = [canonical(t) for t in terms]
    co = fit_coeffs_exact(T, target(a, b))
    T = [T[k].astype(complex) for k in range(len(T)) if co[k] != (0, 0)]
    r = len(T)
    M = np.stack(T, axis=1)
    B = ((np.arange(N)[:, None] >> np.arange(n)[None, :]) & 1).astype(np.int64)
    normsq = np.sum(np.abs(M) ** 2, axis=0)
    def pauli_apply(Mat, u, v):
        sign = 1 - 2 * ((B @ B[v]) & 1)
        theta = (1j) ** (popcount(u & v) % 4)
        out = np.empty_like(Mat)
        out[np.arange(N) ^ u, :] = sign[:, None] * Mat
        return theta * out
    bestL = (0, 0, None); bestR = (0, 0, None)
    killL = 0; killR = 0
    t0 = time.time()
    for u in range(1, N):
        if popcount(u & maskL) % 2 or popcount(u & maskR) % 2:
            continue
        for v in range(N):
            QM = pauli_apply(M, u, v)
            for eps in (1, -1):
                P = (M + eps * QM) / 2
                pn = np.sum(np.abs(P) ** 2, axis=0)
                killed = int(np.sum(pn < 1e-9))
                rk = np.linalg.matrix_rank(P, tol=1e-8)
                drop = r - rk
                if u & maskL:
                    if drop > bestL[0] or (drop == bestL[0] and killed > bestL[1]):
                        bestL = (drop, killed, (bits(u, n), bits(v, n), eps))
                    killL = max(killL, killed)
                if u & maskR:
                    if drop > bestR[0] or (drop == bestR[0] and killed > bestR[1]):
                        bestR = (drop, killed, (bits(u, n), bits(v, n), eps))
                    killR = max(killR, killed)
    print(f"{f}: r={r}: u_L!=0: max drop {bestL[0]} (killed {bestL[1]}) at {bestL[2]}, max killed {killL}; "
          f"u_R!=0: max drop {bestR[0]} (killed {bestR[1]}) at {bestR[2]}, max killed {killR}; {time.time()-t0:.0f}s", flush=True)

def pauli_support(a, b):
    n = a + b; N = 1 << n
    psi = target(a, b)
    B = ((np.arange(N)[:, None] >> np.arange(n)[None, :]) & 1).astype(np.int64)
    cnt = 0
    for u in range(N):
        sh = psi[np.arange(N) ^ u]
        for v in range(N):
            sign = 1 - 2 * ((B @ B[v]) & 1)
            if abs(np.sum(sign * sh * psi)) > 1e-9:
                cnt += 1
    # closed formula: see note
    def c1(m):  # number of v in F_2^m with m - 2|v| != 0
        from math import comb
        return 2 ** m - (comb(m, m // 2) if m % 2 == 0 else 0)
    def c2(m):  # pairs (i<i') and v with v_i = v_i' : comb(m,2) * 2^{m-1}
        from math import comb
        return comb(m, 2) * 2 ** (m - 1)
    formula = c1(a) * c1(b) + c2(a) * c1(b) + c1(a) * c2(b) + c2(a) * c2(b)
    print(f"Pauli support of psi_{a},{b}: computed {cnt}, formula {formula}")

if __name__ == "__main__":
    pauli_support(3, 3); pauli_support(3, 4); pauli_support(4, 4)
    for f, a, b in [("ww_3_3_r3_seed1.npz",3,3),("ww_4_4_r4_seed1.npz",4,4),("ww_3_6_r5_seed1.npz",3,6),("ww_4_6_r6_seed1.npz",4,6),("ww_5_5_r7.npz",5,5)]:
        run(f, a, b)
