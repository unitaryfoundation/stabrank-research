"""Identity: for the pairs family B_S = (+)_{i in S} H on n = 2k coordinates and EVERY symmetric P over F_2,
      sum_S det(P + B_S) = 1  (mod 2),
so some P + B_S is nonsingular: the common corank of the pairs family is 0 for every P.
Partial matching with k pairs on n coordinates: sum_S det(P + B_S) = det(P[U,U]), U = unmatched coordinates.
Proof: det of a symmetric matrix in char 2 = sum over involutions (non-involutions cancel in pairs);
each 2-cycle (j,j') contributes (P+B_S)_{jj'}^2 = (P+B_S)_{jj'} as a function; the y-multilinear top
coefficient comes only from involutions containing every matched 2-cycle.
Run: uv run --with numpy python scripts/check_pairs_det_identity.py
"""
import sys, itertools
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from check_conjecture_Bpp import rank_f2_batch
from check_common_corank_pairs import all_sym, pairs_family

for n in (2, 4, 6):
    k = n // 2
    fam = pairs_family(k)
    P = all_sym(n)
    tot = np.zeros(P.shape[0], dtype=np.int64)
    for B in fam:
        tot += (rank_f2_batch(P ^ B[None]) == n)
    print(f"n = {n}: sum_S det(P+B_S) mod 2 == 1 for all P: {bool(((tot % 2) == 1).all())}; "
          f"#nonsingular per P ranges over {sorted(set(tot.tolist()))}")

# partial matching: k pairs on n coords, unmatched U = last n-2k coords
for (k, n) in ((1, 3), (1, 4), (2, 5), (2, 6)):
    fam = pairs_family(k, n)
    P = all_sym(n)
    tot = np.zeros(P.shape[0], dtype=np.int64)
    for B in fam:
        tot += (rank_f2_batch(P ^ B[None]) == n)
    U = slice(2 * k, n)
    detU = (rank_f2_batch(np.ascontiguousarray(P[:, U, U])) == n - 2 * k).astype(np.int64)
    print(f"k = {k}, n = {n}: sum_S det(P+B_S) == det(P[U,U]) mod 2 for all P: {bool(((tot % 2) == detU).all())}")
