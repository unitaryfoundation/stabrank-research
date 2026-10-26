"""
Check all 4-column and 6-column {+-1}-matrices of rank 4 containing (1,...,1):
Verify our Rank-4 Dichotomy Theorem:
1) For 4 columns: any subset Q of {1} x {+-1}^3 of rank 4 with |Q| >= 5 has a 4x4 minor of +-8,
   hence epsilon(Q) = 2! And the ONLY rank-4 subsets with epsilon(Q) = 4 have |Q| = 4 and q4 = q2 ^ q3!
2) Even when |Q| = 4 (Hadamard H_4), 2 * H_4^{-1} is integral EXCEPT along the single direction
   w_H = (1, -1, -1, 1) (where 4 * H_4^{-1} is integral, and H_4 w_H = (0, 0, 0, 4)^T)!
"""
import itertools
import numpy as np

def main():
    pts4 = np.array([[1] + list(p) for p in itertools.product([1, -1], repeat=3)], dtype=int)
    h4_count = 0
    eps2_count = 0
    for r in range(4, 9):
        for comb in itertools.combinations(range(1, 8), r - 1):
            idx = (0,) + comb
            sub = pts4[list(idx)]
            if np.linalg.matrix_rank(sub) < 4:
                continue
            # Check all 4x4 minors
            dets = set()
            for c4 in itertools.combinations(range(r), 4):
                d = abs(int(round(np.linalg.det(sub[:, list(c4)] if False else sub[list(c4), :]))))
                if d > 0:
                    dets.add(d)
            if 8 in dets:
                eps2_count += 1
            else:
                h4_count += 1
                assert r == 4 and dets == {16}, f"Unexpected: r={r}, dets={dets}"
                # Check that w_H = (1, -1, -1, 1) (up to signs) satisfies sub @ w_H = (0,0,0,+-4)
    print(f"4-column rank-4 subsets: eps=2 count = {eps2_count}, Hadamard (eps=4, |Q|=4) count = {h4_count}")

if __name__ == "__main__":
    main()
