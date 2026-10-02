"""Polynomial-method diagnostics for the level-set claim
   |H_r| <= 2^{d-R} sum_{k<=r} C(R,k),   H_r = {h in F_2^d : rk T_h <= r}.
(E) Does H_r ever contain an (r+1)-dimensional linear subspace?  (Would kill the polynomial method.)
(F) Is the evaluation map  {multilinear polys of degree <= r} -> F_2^{H_r}  surjective?
    (Surjective  =>  |H_r| <= sum_{k<=r} C(d,k).  Note this is the d-ball, weaker than the R-ball
    when R < d; so we test (F) mainly on tensors with R = d, i.e. nondegenerate D.)
"""
import itertools, math, sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from check_conjecture_Bpp import all_vectors, rank_f2_batch, sym_tensor_from_coeffs
from check_Bpp_diagnostics import ranks_Th

rng = np.random.default_rng(3)


def contains_subspace_of_dim(Hset, d, m):
    """Does the set Hset (set of int codes of vectors in F_2^d) contain a linear subspace of dim m?"""
    # need 0 in Hset; brute force over m-tuples of independent vectors -- fine for small d
    if 0 not in Hset:
        return False
    elems = sorted(Hset - {0})
    for combo in itertools.combinations(elems, m):
        # span
        span = {0}
        for v in combo:
            span |= {s ^ v for s in span}
        if len(span) == 2 ** m and span <= Hset:
            return True
    return False


def eval_matrix(points, d, r):
    """rows: points (ints), cols: monomials of degree <= r. Entries in F_2."""
    monos = [I for k in range(r + 1) for I in itertools.combinations(range(d), k)]
    M = np.zeros((len(points), len(monos)), dtype=np.uint8)
    for a, p in enumerate(points):
        bits = [(p >> (d - 1 - i)) & 1 for i in range(d)]
        for b, I in enumerate(monos):
            M[a, b] = all(bits[i] for i in I)
    return M


def analyse(d, N=None):
    m = math.comb(d + 2, 3)
    coeffs = all_vectors(m) if N is None else rng.integers(0, 2, size=(N, m), dtype=np.uint8)
    t = sym_tensor_from_coeffs(coeffs, d)
    rk = ranks_Th(t)
    D = np.stack([t[:, a, a, :] for a in range(d)], axis=1)
    R = rank_f2_batch(D)
    codes = np.array([int(''.join(map(str, h)), 2) for h in all_vectors(d)])
    bad_E = 0; bad_F = 0; tested_F = 0; worst_F = None
    for i in range(coeffs.shape[0]):
        for r in range(1, d):
            H = set(codes[rk[i] <= r].tolist())
            if len(H) > 2 ** (r + 1) - 1 and contains_subspace_of_dim(H, d, r + 1):
                bad_E += 1
                if bad_E <= 3:
                    print(f"   (E) d={d} r={r}: H_r contains an (r+1)-subspace; R={R[i]}, |H_r|={len(H)}, coeffs={coeffs[i]}")
                break
        if R[i] == d:
            for r in range(1, d):
                pts = sorted(set(codes[rk[i] <= r].tolist()))
                M = eval_matrix(pts, d, r)
                tested_F += 1
                if rank_f2_batch(M[None])[0] < len(pts):
                    bad_F += 1
                    worst_F = (r, len(pts), coeffs[i])
    print(f"--- d={d} ({'exhaustive' if N is None else f'random {N}'}) ---")
    print(f" (E) tensors whose H_r contains an (r+1)-dim subspace for some r: {bad_E}")
    print(f" (F) among R=d tensors: evaluation map NOT surjective in {bad_F} of {tested_F} (tensor,r) cases; example {worst_F}")
    sys.stdout.flush()


if __name__ == "__main__":
    analyse(2); analyse(3)
    analyse(4, N=3000)
    analyse(5, N=300)
