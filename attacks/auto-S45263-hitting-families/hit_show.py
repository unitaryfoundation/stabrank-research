"""Print the optimal signed subcube decomposition of 1_Z for a family given as tile strings.

Usage: script <tile> <tile> ... (each a string over 0,1,* of length n). Run from the repo root.
"""
import sys
import numpy as np
from scipy.optimize import linprog

T = sys.argv[1:]
n = len(T[0])
sys.argv = [sys.argv[0], str(n), "1", "0", "1", "1"]
sys.path.insert(0, "attacks/auto-S45263-hitting-families")
import hit_lp as H  # noqa: E402


def parse(s):
    m = v = 0
    for ch in s:
        m, v = m << 1, v << 1
        if ch != "*":
            m, v = m | 1, v | int(ch)
    return m, v


tiles = [parse(s) for s in T]
z = H.zero_set(tiles)
r = linprog(H.COST, A_eq=H.A_EQ, b_eq=z.astype(float), bounds=(0, None), method="highs")
K = len(H.CUBES)
alpha = r.x[:K] - r.x[K:]
print(f"|Z|={z.sum()} xi_sub={r.fun ** 2 / z.sum():.4f} cost={r.fun:.4f}")
print("Z:", " ".join(format(int(x), f"0{n}b") for x in np.nonzero(z)[0]))
for k in np.argsort(-np.abs(alpha) * H.W):
    if abs(alpha[k]) < 1e-9:
        break
    print(f"  {alpha[k]:+.4f}  {H.fmt([H.CUBES[k]])}  weight {abs(alpha[k]) * H.W[k]:.3f}")
y = r.eqlin.marginals
print("dual on Z:", np.round(y[z == 1], 3).tolist())
print("dual off Z:", np.round(y[z == 0], 3).tolist())
