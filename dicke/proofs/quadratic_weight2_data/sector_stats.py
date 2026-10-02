"""For each stored decomposition: (1) the marginal stabilizer groups S_k^L,
S_k^R of the terms, their common part, and the number N of joint eigenspaces
meeting W_a (resp. W_b); (2) the maximum number of terms killed by one
Hermitian Pauli projection whose X-part has weight exactly 2 on one side
and 0 on the other side is NOT required: we take X-parts whose L-part has
weight 2 (any R-part) or whose R-part has weight 2 (any L-part), and report
max killed and max drop over those; (3) the per-sector inequalities for the
common group."""
import sys, os, itertools, time
import numpy as np
from stabtools import *
D = "/Users/vincent.russo/Projects/genesis/dicke/proofs/w_tensor_w_data"

def lagrangian(t, n):
    """Return dict (u,v) -> eigenvalue index e in Z_4 such that
    i^{-|u&v| ...}... we return the set of (u, v) with X^u Z^v t = lam t and lam."""
    N = 1 << n
    B = ((np.arange(N)[:, None] >> np.arange(n)[None, :]) & 1).astype(np.int64)
    supp = np.flatnonzero(t != 0)
    x0 = int(supp[0])
    # direction space
    dirs, basis = f2_span([int(x) ^ x0 for x in supp])
    L = {}
    for u in dirs:
        # need v with (-1)^{v.x} t(x+u) = lam t(x) for all x in A: ratio
        # rho(x) = t(x+u)/t(x) must equal lam (-1)^{v.x}; so (-1)^{v.x} = rho(x)/lam
        rho = np.zeros(N, dtype=complex)
        rho[supp] = t[supp ^ u] / t[supp]
        r0 = rho[x0]
        sgn = (rho[supp] / r0).real  # should be +-1
        if np.any(np.abs(np.abs(sgn) - 1) > 1e-9) or np.any(np.abs((rho[supp] / r0).imag) > 1e-9):
            raise ValueError
        # find all v with (-1)^{v.(x - x0)} = sgn for x in supp: v.(x^x0) = [sgn=-1]
        target = {int(x) ^ x0: (0 if s > 0 else 1) for x, s in zip(supp, sgn)}
        # solve linear system over F2 on basis directions
        for v in range(N):
            ok = all(popcount(v & d) % 2 == target[d] for d in basis)
            if ok:
                lam = r0 * (-1) ** (popcount(v & x0) % 2)
                L[(u, v)] = lam
    return L

def marginal_group(L, n, side_mask):
    """Elements of L acting as identity off side: (u,v) with u,v inside mask."""
    return {k: lam for k, lam in L.items() if (k[0] & ~side_mask) == 0 and (k[1] & ~side_mask) == 0}

def main(f, a, b):
    n = a + b; N = 1 << n
    maskR = (1 << b) - 1; maskL = ((1 << a) - 1) << b
    terms = load_npz(os.path.join(D, f))
    T = [canonical(t) for t in terms]
    co = fit_coeffs_exact(T, target(a, b))
    T = [T[k].astype(complex) for k in range(len(T)) if co[k] != (0, 0)]
    r = len(T)
    Ls = [lagrangian(t, n) for t in T]
    SL = [set(marginal_group(L, n, maskL)) for L in Ls]
    SR = [set(marginal_group(L, n, maskR)) for L in Ls]
    commonL = set.intersection(*SL); commonR = set.intersection(*SR)
    print(f"{f}: r={r}; dim S_k^L = {[int(np.log2(len(s))) for s in SL]}, dim S_k^R = {[int(np.log2(len(s))) for s in SR]}")
    print(f"   common L group dim {int(np.log2(len(commonL)))}: {[ (bits(u>>b,a), bits(v>>b,a)) for (u,v) in sorted(commonL) if (u,v)!=(0,0)]}")
    print(f"   common R group dim {int(np.log2(len(commonR)))}: {[ (bits(u,b), bits(v,b)) for (u,v) in sorted(commonR) if (u,v)!=(0,0)]}")
    # max killed by a single Hermitian Pauli with weight-2 X-part on one side
    best_k = 0; best = None
    for k0, L in enumerate(Ls):
        for (u, v), lam in L.items():
            wl, wr = popcount(u & maskL), popcount(u & maskR)
            if not (wl == 2 or wr == 2):
                continue
            killed = sum(1 for L2 in Ls if (u, v) in L2 and abs(L2[(u, v)] - lam) < 1e-9)
            if killed > best_k:
                best_k = killed; best = (bits(u, n), bits(v, n), wl, wr)
    print(f"   max terms sharing one Pauli with a weight-2 X-part on a side (same eigenvalue): {best_k} at {best}")

for f, a, b in [("ww_3_3_r3_seed1.npz",3,3),("ww_4_4_r4_seed1.npz",4,4),("ww_3_6_r5_seed1.npz",3,6),("ww_4_6_r6_seed1.npz",4,6),("ww_5_5_r7.npz",5,5)]:
    main(f, a, b)
