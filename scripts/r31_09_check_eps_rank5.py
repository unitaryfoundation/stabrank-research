"""
Check for each of the 5 surviving profiles of w_0:
When a rank-5 subset Q subset Q_{w_0} (containing row 0) is realised by quadratic forms on K,
when does Q have a 5x5 minor of +-16 (so epsilon(N_{F_0}^R) = 2!!), and when are all 5x5 minors in {0, +-32}?
"""
import itertools
import numpy as np

from r31_09_inspect_48_105 import PTS32, ROWS32

def check_w0(w0):
    w0_arr = np.array(w0, dtype=int)
    orth_idx = [i for i in range(32) if (ROWS32[i] @ w0_arr) == 0]
    Q_max = ROWS32[orth_idx]
    # Pick 5 linearly independent columns (say omit the last non-zero coordinate of w0)
    for col_omit in range(5, -1, -1):
        if w0[col_omit] != 0:
            break
    cols5 = [c for c in range(6) if c != col_omit]
    Q5 = Q_max[:, cols5]
    # Check all 5x5 minors of Q5
    dets = set()
    for comb in itertools.combinations(range(len(orth_idx)), 5):
        d = abs(int(round(np.linalg.det(Q5[list(comb)].astype(float)))))
        if d > 0:
            dets.add(d)
    print(f"w0 = {w0} (omit col {col_omit}, |w0[col]|={abs(w0[col_omit])}): |Q_max|={len(orth_idx)}, non-zero 5x5 minors of Q_max[:, cols5]: {sorted(dets)}")

def main():
    reps = [
        (1, -1, 0, 0, 0, 0),
        (1, -1, -1, 1, 0, 0),
        (2, -1, -1, -1, 1, 0),
        (1, 1, -1, -1, -1, 1),
        (2, -2, -1, 1, 1, -1),
    ]
    for w0 in reps:
        check_w0(w0)

if __name__ == "__main__":
    main()
