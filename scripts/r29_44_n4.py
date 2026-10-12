"""Route 44: all 0/1 functions on n = 4 (or 3) qubits: chi vs exact and approximate F2-degree.

Usage: uv run --with numpy python scripts/r29_44_n4.py [n]
chi: 0/1/2 decided exactly (r29_44_rank2.chi_le2); value 3 means chi >= 3, and for n <= 4
S0589 (refereed) gives chi <= 3, so it is exactly 3.  deg_eps: least d with Hamming distance
to RM(d, n) at most eps * 2^n.
"""
import sys
import numpy as np
from r29_44_lib import rm_codewords, dist_to_rm, anf_degree, mask_to_vec
from r29_44_rank2 import chi_le2

n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
N = 2 ** n
allm = np.arange(2 ** N, dtype=np.int64)


def perm_apply(pi):
    out = np.zeros_like(allm)
    for p in range(N):
        out |= ((allm >> p) & 1) << pi[p]
    return out


gens = []
for k in range(n):
    gens.append([p ^ (1 << k) for p in range(N)])
for i in range(n):
    for j in range(n):
        if i != j:
            gens.append([p ^ (((p >> j) & 1) << i) for p in range(N)])
images = [perm_apply(g) for g in gens]
lab = allm.copy()
while True:
    new = lab.copy()
    for im in images:
        np.minimum.at(new, im, new)
        new = np.minimum(new, new[im])
    if np.array_equal(new, lab):
        break
    lab = new
reps = sorted(set(lab.tolist()))
orbit = {r: int((lab == r).sum()) for r in reps}
print(f"n={n}: {len(reps)} AGL classes")

dists = [dist_to_rm(np.array(reps, dtype=np.uint64), rm_codewords(n, d)) for d in range(n + 1)]
eps_list = [1 / 16, 1 / 8, 1 / 4]
rows = []
for idx, r in enumerate(reps):
    size = bin(r).count("1")
    chi = chi_le2(r, n)
    deg = anf_degree(mask_to_vec(r, n)) if r else 0
    de = []
    for eps in eps_list:
        de.append(min(d for d in range(n + 1) if dists[d][idx] <= eps * N))
    rows.append((chi, size, deg, de, r))
    print(f"S={r:#06x} |S|={size:2d} orbit={orbit[r]:5d} chi={chi} deg={deg} "
          f"deg_1/16={de[0]} deg_1/8={de[1]} deg_1/4={de[2]} "
          f"dists={[int(dists[d][idx]) for d in range(n + 1)]}")
for c in range(4):
    sel = [x for x in rows if x[0] == c]
    if sel:
        print(f"chi={c}: {len(sel)} classes, sizes {sorted(x[1] for x in sel)}, "
              f"max deg {max(x[2] for x in sel)}, max deg_eps (1/16,1/8,1/4) "
              f"{[max(x[3][k] for x in sel) for k in range(3)]}")
