"""
Check the 13 subsets in `only_32` for w0 = (1, -1, -1, 1, 0, 0):
1) What are their sizes r?
2) Can ANY of those 13 subsets be the image {(-1)^{q(z)} : z in K} of quadratic forms on K = F_2^m?!
"""
import itertools
import numpy as np

from r31_09_inspect_48_105 import PTS32, ROWS32

def main():
    w0 = np.array([1, -1, -1, 1, 0, 0], dtype=int)
    orth_idx = [i for i in range(32) if (ROWS32[i] @ w0) == 0]
    Q_max = ROWS32[orth_idx]
    cols5 = [0, 1, 2, 4, 5]
    Q5 = Q_max[:, cols5]

    only_32 = []
    for r in range(5, 13):
        for comb in itertools.combinations(range(1, 12), r - 1):
            idx = (0,) + comb
            sub = Q5[list(idx)]
            if np.linalg.matrix_rank(sub) < 5:
                continue
            dets = {abs(int(round(np.linalg.det(sub[list(c5)].astype(float))))) for c5 in itertools.combinations(range(r), 5)}
            dets.discard(0)
            if 16 not in dets:
                only_32.append((r, idx, Q_max[list(idx)]))
    print(f"Total in only_32: {len(only_32)}, sizes: {[x[0] for x in only_32]}")
    for r, idx, mat in only_32:
        # Convert mat from {1, -1} to {0, 1} (q values)
        q_mat = (1 - mat) // 2
        # Check if q_mat satisfies ANOTHER mod-2 linear relation besides q1=0 and q1^q2^q3^q4=0!
        # Since rank_F2(q_mat[:, cols5[1:]]) <= 3 (because all 4x4 {0,1}-minors are even!),
        # there MUST be a non-zero vector alpha in F_2^6 (independent of e_1 and (1,1,1,1,0,0))
        # such that q_mat @ alpha == 0 mod 2!
        rels = []
        for alpha in itertools.product([0, 1], repeat=5):
            if any(alpha) and alpha != (1, 1, 1, 0, 0):
                if np.all((q_mat[:, 1:] @ np.array(alpha)) % 2 == 0):
                    rels.append(alpha)
        print(f"  r={r}, idx={idx}: extra mod-2 relations on (q2,q3,q4,q5,q6): {rels}")

if __name__ == "__main__":
    main()
