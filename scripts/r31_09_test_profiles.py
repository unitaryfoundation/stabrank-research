#!/usr/bin/env python3
"""Round 31 Agent 09: Test which of the 7 nullspace profiles of 6-column {+-1}-matrices
can be realised by degree-<=2 Boolean quadratic maps q: K -> F_2^5, and check their properties.
Run via: uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_09_test_profiles.py
"""
import itertools
import numpy as np
from r31_09_mu4_M6_nullspaces import PTS32, ROWS32, int_nullvector_5x6


def main():
    nullvecs = {}
    for comb in itertools.combinations(range(1, 32), 4):
        mat5 = ROWS32[[0] + list(comb)]
        w = int_nullvector_5x6(mat5)
        if w is not None and w not in nullvecs:
            w_arr = np.array(w, dtype=np.int64)
            orth = np.where((ROWS32 @ w_arr) == 0)[0]
            nullvecs[w] = tuple(int(i) for i in orth)

    orbit_reps = {}
    for w, orth in nullvecs.items():
        profile = tuple(sorted(abs(x) for x in w))
        key = (profile, len(orth))
        if key not in orbit_reps:
            orbit_reps[key] = (w, orth)

    # Convert PTS32 in {1, -1}^5 to binary {0, 1}^5
    BIN32 = (1 - PTS32) // 2  # 32 x 5

    for (profile, qlen), (w, orth) in sorted(orbit_reps.items()):
        print(f"\n=== Profile {profile}, |Q_w|={qlen}, w={w} ===")
        Q_bin = BIN32[list(orth)]
        print("Points in Q_w (in F_2^5):", [tuple(int(x) for x in row) for row in Q_bin])
        # Check if Q_w contains any 4-point affine subspace {p0, p1, p2, p0^p1^p2} (image of F_2^2 under affine map)
        # Note: for ANY quadratic map q: K -> Q_w, on any 2D common isotropic subspace U <= K,
        # q|_{x0+U} is AFFINE, so q(x0+U) is an affine subspace of F_2^5 contained in Q_w!
        aff2 = []
        orth_set = set(orth)
        for i1, i2, i3 in itertools.combinations(orth, 3):
            b4 = BIN32[i1] ^ BIN32[i2] ^ BIN32[i3]
            # find index of b4
            idx4 = int(b4[0]*16 + b4[1]*8 + b4[2]*4 + b4[3]*2 + b4[4])
            if idx4 in orth_set and idx4 > i3:
                aff2.append((i1, i2, i3, idx4))
        print(f"  Number of 2D affine subspaces (4-flats) inside Q_w: {len(aff2)}")

        # Test direct realisation on F_2^m for m = 3, 4 (all quadratic maps q: F_2^m -> Q_w with q(0)=0):
        # On F_2^3, a quadratic map with q(0)=0 is determined by its values on the 3 basis vectors e1,e2,e3
        # and the 3 pairs e1+e2, e1+e3, e2+e3 (6 points in Q_w), with the value at e1+e2+e3 = sum of those 6!
        pts_Q = [int(i) for i in orth]
        rk5_m3 = 0
        for e_vals in itertools.product(pts_Q, repeat=3):
            b_e = [BIN32[i] for i in e_vals]
            for eij_vals in itertools.product(pts_Q, repeat=3):
                b_eij = [BIN32[i] for i in eij_vals]
                b_123 = b_e[0] ^ b_e[1] ^ b_e[2] ^ b_eij[0] ^ b_eij[1] ^ b_eij[2]
                idx_123 = int(b_123[0]*16 + b_123[1]*8 + b_123[2]*4 + b_123[3]*2 + b_123[4])
                if idx_123 in orth_set:
                    img = sorted({0, e_vals[0], e_vals[1], e_vals[2], eij_vals[0], eij_vals[1], eij_vals[2], idx_123})
                    if len(img) >= 5 and np.linalg.matrix_rank(ROWS32[img].astype(float)) == 5:
                        rk5_m3 += 1
        print(f"  Rank-5 quadratic realisations on F_2^3: {rk5_m3}")


if __name__ == "__main__":
    main()
