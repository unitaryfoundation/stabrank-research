"""Numerical check of the sector-counting theorem: for random isotropic
subspaces S of Paulis on L (containing Z_L) and on L u R, compute for each
joint sign pattern chi the number n_chi of terms with Pi_chi s_k != 0 and
the rank of Pi_chi psi (as dim span of the projected terms is an upper
bound, we check instead the exact consequence rank(Pi_chi psi) <= n_chi
using the rank of the single vector... which is 0 or 1).  The meaningful
check is the summed inequality sum_chi chi(Pi_chi psi) <= sum_k 2^{m-m_k}
where chi(.) is replaced by the known lower bound ceil(b/2) * [Pi_chi psi != 0]
for S on L, and by [Pi_chi psi != 0] for general S."""
import sys, os, itertools, random
import numpy as np
from stabtools import *
D = "/Users/vincent.russo/Projects/genesis/dicke/proofs/w_tensor_w_data"
random.seed(7)

def symp(p, q):
    (u1, v1), (u2, v2) = p, q
    return (popcount(u1 & v2) + popcount(u2 & v1)) % 2

def run(f, a, b, trials=200):
    n = a + b; N = 1 << n
    maskR = (1 << b) - 1; maskL = ((1 << a) - 1) << b
    terms = load_npz(os.path.join(D, f))
    T = [canonical(t) for t in terms]
    co = fit_coeffs_exact(T, target(a, b))
    T = [T[k].astype(complex) for k in range(len(T)) if co[k] != (0, 0)]
    r = len(T)
    psi = target(a, b).astype(complex)
    B = ((np.arange(N)[:, None] >> np.arange(n)[None, :]) & 1).astype(np.int64)
    def papply(vec, u, v):
        sign = 1 - 2 * ((B @ B[v]) & 1)
        theta = (1j) ** (popcount(u & v) % 4)
        out = np.empty_like(vec); out[np.arange(N) ^ u] = sign * vec
        return theta * out
    def proj(vec, gens, chi):
        for (u, v), e in zip(gens, chi):
            vec = (vec + e * papply(vec, u, v)) / 2
        return vec
    worst = None
    for trial in range(trials):
        onL = trial % 2 == 0
        mask = maskL if onL else (N - 1)
        gens = [(0, maskL)] if onL else []
        m_target = random.randint(1, 4)
        tries = 0
        while len(gens) < m_target and tries < 200:
            tries += 1
            u = random.randrange(N) & mask; v = random.randrange(N) & mask
            if (u, v) == (0, 0):
                continue
            if all(symp((u, v), g) == 0 for g in gens):
                # independence
                span, basis = f2_span([(g[0] << n) | g[1] for g in gens])
                if ((u << n) | v) not in span:
                    gens.append((u, v))
        m = len(gens)
        lhs = 0; rhs = 0
        for chi in itertools.product((1, -1), repeat=m):
            pp = proj(psi, gens, chi)
            nz = np.linalg.norm(pp) > 1e-9
            n_chi = sum(1 for t in T if np.linalg.norm(proj(t, gens, chi)) > 1e-9)
            if nz:
                # rank of Pi_chi psi: for S on L it is >= ceil(b/2); use exact rank via span of projected terms as upper bound only
                low = (b + 1) // 2 if onL else 1
                assert n_chi >= low, (f, gens, chi, n_chi, low)
                lhs += low
            rhs += 0
        costs = sum(sum(1 for chi in itertools.product((1, -1), repeat=m) if np.linalg.norm(proj(t, gens, chi)) > 1e-9) for t in T)
        assert lhs <= costs
        if worst is None or lhs / costs > worst[0]:
            worst = (lhs / costs, m, onL)
    print(f"{f}: {trials} random S checked, all sector inequalities hold; tightest ratio lhs/sum cost = {worst[0]:.3f} (m={worst[1]}, onL={worst[2]})")

for f, a, b in [("ww_3_3_r3_seed1.npz",3,3),("ww_4_4_r4_seed1.npz",4,4),("ww_3_6_r5_seed1.npz",3,6),("ww_5_5_r7.npz",5,5)]:
    run(f, a, b)
