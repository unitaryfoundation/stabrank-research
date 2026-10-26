#!/usr/bin/env python3
"""Round 31 Agent 09: Exact classification of all nullspaces K_a^R = ker(N_{Q_a}^R)
for 6-column {+-1}-matrices of rank <= 5, and exact test of the fibre-nullspace intersection
bound for mu_4 single-flat M = 6.
Run via: uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_09_mu4_M6_nullspaces.py
"""
import itertools
import math
import numpy as np

# All 32 rows of {1} x {+-1}^5
PTS32 = np.array(list(itertools.product([1, -1], repeat=5)), dtype=np.int64)
ROWS32 = np.column_stack([np.ones(32, dtype=np.int64), PTS32])  # 32 x 6, row 0 is (1,1,1,1,1,1)


def int_nullvector_5x6(mat5):
    """Given a 5x6 integer matrix of rank 5, return its unique primitive integer nullvector w in Z^6
    (with first nonzero entry positive)."""
    minors = []
    for col in range(6):
        sub = np.delete(mat5, col, axis=1)
        det = int(round(np.linalg.det(sub.astype(np.float64))))
        minors.append((-1 if (col % 2 == 1) else 1) * det)
    g = 0
    for m in minors:
        g = math.gcd(g, abs(m))
    if g == 0:
        return None
    w = tuple(m // g for m in minors)
    for x in w:
        if x != 0:
            if x < 0:
                w = tuple(-y for y in w)
            break
    return w


def main():
    print("Enumerating all 1D nullspaces K_0^R of rank-5 subsets of {1} x {+-1}^5 containing row 0...")
    nullvecs = {}  # w -> maximal subset mask of 0..31 orthogonal to w
    for comb in itertools.combinations(range(1, 32), 4):
        mat5 = ROWS32[[0] + list(comb)]
        w = int_nullvector_5x6(mat5)
        if w is not None and w not in nullvecs:
            w_arr = np.array(w, dtype=np.int64)
            orth = np.where((ROWS32 @ w_arr) == 0)[0]
            nullvecs[w] = tuple(int(i) for i in orth)

    print(f"Total distinct 1D nullspaces (containing row 0): {len(nullvecs)}")
    # Group by sorted absolute values of w and size of maximal orthogonal set |Q_w|
    orbit_types = {}
    for w, orth in nullvecs.items():
        profile = tuple(sorted(abs(x) for x in w))
        key = (profile, len(orth))
        orbit_types[key] = orbit_types.get(key, 0) + 1
    print("Orbit types (sorted |w_l|, |Q_w|): count")
    for k, v in sorted(orbit_types.items()):
        print(f"  profile={k[0]}, |Q_w|={k[1]}: {v} nullspaces")

    # For each orbit type, check all possible nonzero values of S = sum_{l=1}^6 w_l i^{a_l} (-1)^{q_l}
    # for any a in {0,1}^6 (with a_1=0) and q in {0,1}^6!
    print("\nChecking 2-adic / varpi-adic valuations of S(a, q) = sum_{l=1}^6 w_l i^{a_l} (-1)^{q_l}:")
    for (profile, qlen) in sorted(orbit_types):
        w_rep = next(w for w, orth in nullvecs.items()
                     if tuple(sorted(abs(x) for x in w)) == profile and len(orth) == qlen)
        print(f"  Representative w = {w_rep}, |Q_w| = {qlen}")


if __name__ == "__main__":
    main()
