"""
Inspect the monic integer nullvectors w = e_{rho+1} - B^{-1} v when B's COLUMNS are in {1} x {+-1}^{rho - 1}!
"""
import numpy as np
from itertools import product, combinations

for rho in [1, 2, 3, 4]:
    pts = [np.array((1,) + s, dtype=int) for s in product([1, -1], repeat=rho - 1)]
    patterns = set()
    for cols in combinations(range(len(pts)), rho):
        B = np.column_stack([pts[i] for i in cols])
        d = int(round(np.linalg.det(B)))
        if abs(d) == 2**(rho - 1):
            B_inv2 = np.round(2 * np.linalg.inv(B)).astype(int)
            for v in pts:
                f2 = B_inv2 @ v
                assert np.all(f2 % 2 == 0)
                f = f2 // 2
                w_sorted = tuple(sorted(int(abs(x)) for x in list(f) + [1]))
                patterns.add((w_sorted, int(sum(f) - 1)))
    print(f"rho = {rho}: possible (sorted |w|, sum(w)): {sorted(patterns)}")
