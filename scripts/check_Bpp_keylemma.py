"""Key lemma test for the inductive proof of  bias(T) <= (3/4)^{rk D_T}.

Algebra form: x.y := T(., x, y) in E^* (a vector in F_2^d).  p(w) := Pr_{x,y}[x.y = w].
Induction needs:  max_{w != 0} p(w) >= p(0)/3   whenever rk D_T >= 1.
(Boolean algebra: equality, w = e_i.)
We test it for all symmetric T on F_2^d, d<=4, and random d=5,6; both reduced (R=d) and general.
Also record the min over T of max_w p(w)/p(0).
"""
import itertools, math, sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from check_conjecture_Bpp import all_vectors, rank_f2_batch, sym_tensor_from_coeffs

rng = np.random.default_rng(5)


def analyse(d, N=None, chunk=20000):
    m = math.comb(d + 2, 3)
    coeffs = all_vectors(m) if N is None else rng.integers(0, 2, size=(N, m), dtype=np.uint8)
    X = all_vectors(d)
    pow2 = (2 ** np.arange(d - 1, -1, -1)).astype(np.int64)
    worst = (np.inf, None); worst_red = (np.inf, None); viol = 0
    for s in range(0, coeffs.shape[0], chunk):
        c = coeffs[s:s + chunk]
        n = c.shape[0]
        t = sym_tensor_from_coeffs(c, d)
        D = np.stack([t[:, a, a, :] for a in range(d)], axis=1)
        R = rank_f2_batch(D)
        # v[n,x,y,i] = sum_{j,k} x_j y_k t[n,i,j,k]
        v = np.einsum('xj,yk,nijk->nxyi', X, X, t) % 2  # (n, 2^d, 2^d, d)
        codes = (v.astype(np.int64) @ pow2).reshape(n, -1)  # (n, 4^d)
        for i in range(n):
            if R[i] == 0:
                continue
            h = np.bincount(codes[i], minlength=2 ** d).astype(float) / 4 ** d
            p0 = h[0]
            pmax = h[1:].max()
            ratio = pmax / p0
            if ratio < 1 / 3 - 1e-12:
                viol += 1
            if ratio < worst[0]:
                worst = (ratio, (c[i].copy(), int(R[i]), p0, pmax))
            if R[i] == d and ratio < worst_red[0]:
                worst_red = (ratio, (c[i].copy(), int(R[i]), p0, pmax))
    print(f"--- d={d} ({'exhaustive' if N is None else f'random {N}'}) ---")
    print(f" violations of max_w p(w) >= p(0)/3: {viol}")
    print(f" min over T (R>=1) of max_w p(w)/p(0) = {worst[0]:.5f}  (1/3 = {1/3:.5f})  {worst[1]}")
    print(f" min over reduced T (R=d)           = {worst_red[0]:.5f}  {worst_red[1]}")
    sys.stdout.flush()


if __name__ == "__main__":
    for d in (1, 2, 3, 4):
        analyse(d)
    analyse(5, N=40000)
    analyse(6, N=5000)
