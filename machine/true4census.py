# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""4-term census of F_3 over the TRUE 512-term dictionary.
Terms: i^{d.z} (-1)^{Q(z)}, d in F_2^3, Q quadratic INCLUDING linear
terms (3 linear + 3 cross = 64 forms). 512 total. Shard s of S."""
import sys, numpy as np
from itertools import product, combinations
s_id, S_tot = int(sys.argv[1]), int(sys.argv[2])
n = 3
P = list(product([0,1],repeat=n))
E = [(a,b) for a in range(n) for b in range(a+1,n)]
terms = []
for d in product([0,1],repeat=n):
    for lin in product([0,1],repeat=n):
        for cr in product([0,1],repeat=len(E)):
            terms.append((d,lin,cr))
def val(t,z):
    d,lin,cr = t
    e = sum(lin[v]*z[v] for v in range(n)) + \
        sum(cr[k]*z[x]*z[y] for k,(x,y) in enumerate(E))
    return (1j)**sum(d[v]*z[v] for v in range(n)) * (-1.0)**e
A = np.array([[val(t,z) for t in terms] for z in P])     # 8 x 512
b = np.array([np.exp(1j*np.pi*sum(z)/4) for z in P])
print(f"true dictionary size: {len(terms)}", flush=True)
hits = []
cnt = 0
for S in combinations(range(len(terms)), 4):
    cnt += 1
    if cnt % S_tot != s_id: continue
    M = A[:, list(S)]
    c, *_ = np.linalg.lstsq(M, b, rcond=None)
    if np.linalg.norm(M@c - b) < 1e-9 and np.all(np.abs(c) > 1e-9):
        hits.append(S)
        print("HIT", S, flush=True)
print(f"shard {s_id}: {len(hits)} four-term decompositions")
