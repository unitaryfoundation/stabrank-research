"""
Check the structure of 5x5 submatrices A_5 with |det(A_5)| = 32 in Profile (0,0,1,1,1,1)
(w0 = (1, -1, -1, 1, 0, 0)) and Profile (0,0,0,0,1,1) (w0 = (1, -1, 0, 0, 0, 0)).
Specifically: when does a rank-5 subset Q subset Q_{w_0} (realised by quadratic forms on K!)
fail to have ANY 5x5 minor of +-16?!
"""
import itertools
import numpy as np

from r31_09_inspect_48_105 import PTS32, ROWS32

def main():
    w0 = np.array([1, -1, -1, 1, 0, 0], dtype=int)
    orth_idx = [i for i in range(32) if (ROWS32[i] @ w0) == 0]
    Q_max = ROWS32[orth_idx]  # 12 x 6
    cols5 = [0, 1, 2, 4, 5]   # omit col 3 (where w0[3] = 1)
    Q5 = Q_max[:, cols5]

    # Check all rank-5 subsets of Q_max containing row 0:
    # When do ALL non-zero 5x5 minors equal +-32 (no +-16 minor)?
    only_32 = []
    for r in range(5, 13):
        for comb in itertools.combinations(range(1, 12), r - 1):
            idx = (0,) + comb
            sub = Q5[list(idx)]
            if np.linalg.matrix_rank(sub) < 5:
                continue
            dets = set()
            for c5 in itertools.combinations(range(r), 5):
                d = abs(int(round(np.linalg.det(sub[list(c5)].astype(float)))))
                if d > 0:
                    dets.add(d)
            if 16 not in dets:
                only_32.append((r, idx, dets))
    print(f"w0=(1,-1,-1,1,0,0): number of rank-5 subsets of Q_max with NO +-16 minor: {len(only_32)}")
    for r, idx, dets in only_32[:10]:
        print(f"  size r={r}, idx={idx}, dets={dets}")
        if r == 5:
            A5 = Q5[list(idx)].astype(float)
            inv2 = 2 * np.linalg.inv(A5)
            print("  2 * A5^{-1} =")
            print(inv2)

if __name__ == "__main__":
    main()
