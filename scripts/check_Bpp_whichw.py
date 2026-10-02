"""Which w achieves the key lemma  mu(w) >= mu(0)/3  in reduced idempotent algebras (R = d)?
Rules tested:
  (a) every w of minimal positive rank r(w) works?
  (b) some w of minimal positive rank works?
  (c) w maximising |S_w|, S_w = {x : w in xE} works?
  (d) w maximising dim Fix(w) = {x : wx = x} works?
  (e) w maximising m-mass of S_w, i.e. mu(w) itself -- always works by the lemma (sanity).
Here x.y = T(.,x,y) as a vector in F_2^d (fully symmetric T, D_T bijective).
"""
import itertools, math, sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from check_conjecture_Bpp import all_vectors, rank_f2_batch, sym_tensor_from_coeffs
from check_Bpp_diagnostics import ranks_Th

rng = np.random.default_rng(9)


def analyse(d, N=None, chunk=20000):
    m = math.comb(d + 2, 3)
    coeffs = all_vectors(m) if N is None else rng.integers(0, 2, size=(N, m), dtype=np.uint8)
    X = all_vectors(d)
    pow2 = (2 ** np.arange(d - 1, -1, -1)).astype(np.int64)
    fails = {k: 0 for k in 'abcde'}; tested = 0
    worst_a = (np.inf, None)
    for s in range(0, coeffs.shape[0], chunk):
        c = coeffs[s:s + chunk]
        n = c.shape[0]
        t = sym_tensor_from_coeffs(c, d)
        D = np.stack([t[:, a, a, :] for a in range(d)], axis=1)
        R = rank_f2_batch(D)
        rk = ranks_Th(t)  # (n, 2^d): r(x) = rk T_x  (fully symmetric: L_x = T_x)
        v = np.einsum('xj,yk,nijk->nxyi', X, X, t) % 2  # x.y
        codes = (v.astype(np.int64) @ pow2)  # (n, 2^d, 2^d)
        for i in range(n):
            if R[i] != d:
                continue
            tested += 1
            hist = np.bincount(codes[i].reshape(-1), minlength=2 ** d) / 4 ** d
            mu0 = hist[0]
            ok = hist >= mu0 / 3 - 1e-12
            ok[0] = False
            r = rk[i]
            r0 = r[1:].min()
            minrank = np.nonzero(r == r0)[0]
            minrank = minrank[minrank != 0]
            # (a),(b)
            if not ok[minrank].all():
                fails['a'] += 1
                val = hist[minrank].min() / mu0
                if val < worst_a[0]:
                    worst_a = (val, (c[i].copy(), int(r0)))
            if not ok[minrank].any():
                fails['b'] += 1
            # (c) S_w = {x: w in xE}: w in image of L_x  <=> w in {x.y : y}
            S = np.zeros(2 ** d, dtype=int)
            for x in range(2 ** d):
                S[np.unique(codes[i, x])] += 1
            S[0] = -1
            wc = int(np.argmax(S))
            if not ok[wc]:
                fails['c'] += 1
            # (d) Fix(w) = {x : w.x = x}
            fix = np.array([int((codes[i, w] == (X.astype(np.int64) @ pow2)).sum()) for w in range(2 ** d)])
            fix[0] = -1
            wd = int(np.argmax(fix))
            if not ok[wd]:
                fails['d'] += 1
            # (e)
            we = int(np.argmax(hist[1:])) + 1
            if not ok[we]:
                fails['e'] += 1
    print(f"--- d={d} ({'exhaustive' if N is None else f'random {N}'}), reduced tensors tested: {tested} ---")
    print(f" failures: every-minimal-rank-w (a): {fails['a']}; some-minimal-rank-w (b): {fails['b']};"
          f" argmax|S_w| (c): {fails['c']}; argmax dim Fix (d): {fails['d']}; argmax mu (e): {fails['e']}")
    print(f" worst (a): min_{{w minimal rank}} mu(w)/mu(0) = {worst_a[0]:.4f} {worst_a[1]}")
    sys.stdout.flush()


if __name__ == "__main__":
    for d in (2, 3, 4):
        analyse(d)
    analyse(5, N=30000)
