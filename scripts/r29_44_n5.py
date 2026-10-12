"""Route 44: symmetric 0/1 families on n qubits (n <= 5): chi <= 2 test, exact and approximate degree.

Usage: uv run --with numpy python scripts/r29_44_n5.py [n]
Families: every symmetric 0/1 function f = h(|x|) (2^(n+1) of them).  chi is reported as
0/1/2 exactly or '>=3'.  deg_eps by brute force distance to RM(d, n), eps in {1/16, 1/8, 1/4}.
"""
import sys
import numpy as np
from r29_44_lib import rm_codewords, dist_to_rm, anf_degree, vec_to_mask
from r29_44_rank2 import chi_le2

n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
N = 2 ** n
wt = np.array([bin(p).count("1") for p in range(N)])
fams = []
for h in range(1, 2 ** (n + 1) - 1):
    vals = [(h >> w) & 1 for w in range(n + 1)]
    v = np.array([vals[w] for w in wt], dtype=np.uint8)
    fams.append((vals, vec_to_mask(v), v))
masks = np.array([m for _, m, _ in fams], dtype=np.uint64)
import itertools
from r29_44_lib import monomial_table


def dist_by_syndrome(fm, d):
    """Distance to RM(d,n) via the dual code RM(n-d-1,n); coset leaders of weight <= 3."""
    H = [vec_to_mask(r) for r in monomial_table(n, n - d - 1)]
    syn = lambda m: tuple(bin(m & h).count("1") & 1 for h in H)
    leader = {}
    for w in range(4):
        for T in itertools.combinations(range(N), w):
            s = syn(sum(1 << t for t in T))
            leader.setdefault(s, w)
    return np.array([leader.get(syn(int(m)), 99) for m in fm])


dists = []
for d in range(n + 1):
    if d >= n:
        dists.append(np.zeros(len(fams), int))
    elif d >= n - 2:
        dists.append(dist_by_syndrome(masks, d))
    else:
        dists.append(dist_to_rm(masks, rm_codewords(n, d), chunk=1 << 12))
best = {}
for idx, (vals, m, v) in enumerate(fams):
    chi = chi_le2(m, n)
    deg = anf_degree(v)
    de = [min(d for d in range(n + 1) if dists[d][idx] <= e * N) for e in (1 / 16, 1 / 8, 1 / 4)]
    tag = "".join(map(str, vals))
    print(f"h={tag} |S|={int(v.sum()):2d} chi={'>=3' if chi == 3 else chi} deg={deg} "
          f"deg_eps(1/16,1/8,1/4)={de}")
    key = min(chi, 3)
    best[key] = max(best.get(key, (0, 0, 0)), tuple(de))
print("max deg_eps by chi class:", best)
