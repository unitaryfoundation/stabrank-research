"""Verification of the two ingredients of Theorem A (attacks/round2/11-conjecture-B-resolved.md).

Theorem A.  xi -> B_xi affine from F_2^R to symmetric RxR matrices with diag(B_xi) = xi.
            Then #{xi : rk B_xi <= r} <= sum_{k<=r} C(R,k).
Lemma 1.    P_I(xi) = det B_xi[I,I] is, as a multilinear polynomial, xi^I + (degree <= |I|-1).

We test random AFFINE families (A_xi = A0 + sum_j xi_j A_j, A_j alternating) for R <= 7:
  (i) Lemma 1 via Moebius inversion of the truth table of P_I;
  (ii) the level-set bound; (iii) bias <= (3/4)^R.
"""
import itertools, math, sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from check_conjecture_Bpp import all_vectors, rank_f2_batch

rng = np.random.default_rng(2026)


def det_f2(M):
    return int(rank_f2_batch(np.asarray(M, dtype=np.uint8)[None])[0] == M.shape[0])


def multilinear_coeffs(vals, R):
    """vals: truth table indexed by xi (as rows of all_vectors(R)). Returns dict monomial->coeff via Moebius:
    c_J = sum_{xi <= J} f(xi) mod 2."""
    X = all_vectors(R)
    coeffs = {}
    for J in itertools.product([0, 1], repeat=R):
        Jv = np.array(J, dtype=np.uint8)
        mask = ((X & ~Jv) == 0).all(axis=1)  # xi subset of J
        c = int(vals[mask].sum()) % 2
        if c:
            coeffs[tuple(i for i in range(R) if J[i])] = 1
    return coeffs


def random_alt(R):
    U = np.triu(rng.integers(0, 2, size=(R, R)), 1)
    return (U + U.T) % 2


def test(R, trials, check_lemma):
    X = all_vectors(R)
    worst_ratio = 0.0; worst_bias = 0.0; lemma_fail = 0
    for _ in range(trials):
        A = [random_alt(R) for _ in range(R + 1)]  # A[0] = affine constant
        Bs = []
        for xi in X:
            B = (np.diag(xi.astype(int)) + A[0] + sum(int(xi[j]) * A[j + 1] for j in range(R))) % 2
            Bs.append(B)
        rk = rank_f2_batch(np.array(Bs, dtype=np.uint8))
        for r in range(R):
            H = int((rk <= r).sum())
            ball = sum(math.comb(R, k) for k in range(r + 1))
            worst_ratio = max(worst_ratio, H / ball)
        worst_bias = max(worst_bias, float((2.0 ** (-rk)).mean() / 0.75 ** R))
        if check_lemma:
            for size in range(1, R + 1):
                I = sorted(rng.choice(R, size=size, replace=False).tolist())
                vals = np.array([det_f2(B[np.ix_(I, I)]) for B in Bs], dtype=np.uint8)
                co = multilinear_coeffs(vals, R)
                top = [J for J in co if len(J) >= size]
                if top != [tuple(I)]:
                    lemma_fail += 1
    print(f"R={R}: {trials} affine families; max |H_r|/ball = {worst_ratio:.4f} (need <=1); max bias/(3/4)^R = {worst_bias:.4f} (need <=1);"
          f" Lemma-1 failures: {lemma_fail if check_lemma else 'n/a'}")
    sys.stdout.flush()


if __name__ == "__main__":
    test(2, 200, True); test(3, 300, True); test(4, 300, True); test(5, 200, True)
    test(6, 100, False); test(7, 40, False)
