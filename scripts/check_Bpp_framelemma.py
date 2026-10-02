"""Frame lemma test.
(V-form)  V <= F_2^n nondegenerate (V cap V^perp = 0), full support.  For u in V,
          r(u) = rk( diag(u) restricted to V x V ),  m(u) = 2^{-r(u)}.
          Frame lemma:  sum_{u in V} m(u) (n - 3|u|) >= 0.
          Equivalent: sum_i mu(w_i) >= (n/3) mu(0), with w_i = pi_V(e_i), mu = law of pi_V(v*v').
          Also check: max_w mu(w) attained at some frame vector w_i?
(General reduced tensors) x.y = sum_i lambda_i(x)lambda_i(y) w_i with sum_i w_i lambda_i = Id:
          pick a random frame representation and test  E_xi[2^{-rk B_xi}(n - 3|I(xi)|)] >= 0.
"""
import itertools, math, sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from check_conjecture_Bpp import all_vectors, rank_f2_batch

rng = np.random.default_rng(21)


def rank_f2(M):
    return int(rank_f2_batch(np.asarray(M, dtype=np.uint8)[None])[0])


def test_V(n, d, trials):
    worst = np.inf; worst_info = None; nonframe_max = 0; count = 0
    for _ in range(trials):
        M = rng.integers(0, 2, size=(d, n), dtype=np.uint8)  # rows: basis of V
        if rank_f2(M) < d:
            continue
        G = (M.astype(int) @ M.T.astype(int)) % 2
        if rank_f2(G) < d:
            continue  # degenerate
        if (M.sum(axis=0) == 0).any():
            continue  # not full support
        count += 1
        Y = all_vectors(d)
        Vv = (Y.astype(int) @ M.astype(int)) % 2  # (2^d, n) all vectors of V
        # r(u): rank of diag(u)|_V = rank of M diag(u) M^T
        tot = 0.0
        mvals = np.zeros(2 ** d)
        for a in range(2 ** d):
            u = Vv[a]
            Bu = (M.astype(int) * u[None, :]) @ M.T.astype(int) % 2
            r = rank_f2(Bu)
            mvals[a] = 2.0 ** (-r)
            tot += mvals[a] * (n - 3 * int(u.sum()))
        # law of pi_V(v*v'): compute via x.y in coordinates y: coordinates of pi_V(z) w.r.t. basis M:
        # pi_V(z) = sum c_k M_k with G c = M z.  We'll compute codes of c.
        Ginv = None
        # solve G c = b over F_2 for all b: precompute inverse
        # inverse via elimination
        A = np.concatenate([G % 2, np.eye(d, dtype=int)], axis=1) % 2
        A = A.astype(np.uint8)
        rr = 0
        for c_ in range(d):
            piv = next((i for i in range(rr, d) if A[i, c_]), None)
            A[[rr, piv]] = A[[piv, rr]]
            for i in range(d):
                if i != rr and A[i, c_]:
                    A[i] ^= A[rr]
            rr += 1
        Ginv = A[:, d:]
        prods = (Vv[:, None, :] & Vv[None, :, :]).reshape(-1, n)  # v*v'
        b = (prods.astype(int) @ M.T.astype(int)) % 2  # M z
        cvec = (b @ Ginv.T.astype(int)) % 2  # coordinates of pi_V(z)
        pow2 = 2 ** np.arange(d - 1, -1, -1)
        codes = cvec @ pow2
        hist = np.bincount(codes, minlength=2 ** d) / 4 ** d
        mu0 = hist[0]
        # frame vectors w_i = pi_V(e_i): coordinates Ginv M[:, i]
        frame_codes = set(int(((Ginv.astype(int) @ M[:, i].astype(int)) % 2) @ pow2) for i in range(n))
        best_w = int(np.argmax(hist[1:])) + 1
        if best_w not in frame_codes and hist[best_w] > max(hist[j] for j in frame_codes) + 1e-12:
            nonframe_max += 1
        val = tot / mvals.sum()
        if val < worst:
            worst = val; worst_info = (M.copy(), mu0, hist[best_w], max(hist[j] for j in frame_codes))
    print(f"[V-form n={n}, d={d}, {count} nondegenerate full-support samples] min of sum m(u)(n-3|u|)/sum m(u) = {worst:.5f} (need >= 0);"
          f" cases where argmax mu is not a frame vector (and beats all frame vectors): {nonframe_max}")
    if worst < -1e-9:
        print("   COUNTEREXAMPLE:", worst_info)
    sys.stdout.flush()


def test_general(R, n, trials):
    """random frames: lambda_i random functionals, w_i random vectors, then fix sum w_i lambda_i = Id by
    appending frame elements? Simpler: random lambda_i (n of them, spanning), random w_i for i<n-R... hard.
    Instead: sample random reduced tensor T (2-slot symmetric with diag = Id) and a random frame decomposition:
    B_xi = sum_i xi(w_i) lambda_i^{(x)2}. Take lambda_i = all nonzero functionals with multiplicity (n = 2^R-1),
    w_i determined by: T(xi,x,y) = sum_i xi(w_i) lambda_i(x) lambda_i(y); given T, the map xi -> (xi(w_i))_i is
    the coordinate vector of B_xi in the (non-unique) basis... use the canonical decomposition:
    symmetric form B = sum_a B_aa e_a^2 + sum_{a<b} B_ab (e_a+e_b)^2 + ... using e_a^2 + e_b^2 + (e_a+e_b)^2 = e_a e_b + e_b e_a.
    So B = sum_a c_a e_a^2 + sum_{a<b} B_ab (e_a+e_b)^2 with c_a = B_aa + sum_{b != a} B_ab.  Frame: n = R + C(R,2)."""
    worst = np.inf; count = 0
    for _ in range(trials):
        # random reduced 2-slot-symmetric tensor: B_xi = diag(xi) + A_xi, A linear into alternating
        # A_{e_j} random alternating
        Aj = []
        for j in range(R):
            U = np.triu(rng.integers(0, 2, size=(R, R)), 1)
            Aj.append((U + U.T) % 2)
        X = all_vectors(R)
        lam_idx = [(a,) for a in range(R)] + [(a, b) for a in range(R) for b in range(a + 1, R)]
        n = len(lam_idx)
        tot = 0.0; norm = 0.0
        for xi in X:
            B = (np.diag(xi.astype(int)) + sum(int(xi[j]) * Aj[j] for j in range(R))) % 2
            r = rank_f2(B)
            m = 2.0 ** (-r)
            # coefficients in the frame
            I = 0
            for a in range(R):
                c = (B[a, a] + sum(B[a, b] for b in range(R) if b != a)) % 2
                I += int(c)
            for a in range(R):
                for b in range(a + 1, R):
                    I += int(B[a, b])
            tot += m * (n - 3 * I); norm += m
        count += 1
        worst = min(worst, tot / norm)
    print(f"[general reduced R={R}, canonical frame n={n}, {count} samples] min of E_m[n-3|I|] = {worst:.5f} (need >= 0)")
    sys.stdout.flush()


if __name__ == "__main__":
    test_V(4, 3, 300); test_V(5, 3, 300); test_V(6, 4, 300); test_V(7, 4, 300)
    test_V(8, 5, 200); test_V(9, 6, 100); test_V(10, 7, 60); test_V(12, 8, 30)
    test_general(2, None, 50); test_general(3, None, 200); test_general(4, None, 200); test_general(5, None, 100)
