# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Is the dictionary I used complete? Full-support quadratic phases
should include the F2-linear SIGN functions (-1)^{l.z}, i.e. linear
exponents a_v = 2 in Z_4. My sweeps used a_v in {0,1} only.
Test: does the FULL Z_4 dictionary lower frank_3 at n = 2, 3?"""
import numpy as np
from itertools import product, combinations

def run(n, maxterms):
    P = list(product([0,1],repeat=n))
    E = [(a,b) for a in range(n) for b in range(a+1,n)]
    terms = []
    for a in product(range(4), repeat=n):            # Z_4 linear part
        for q in product([0,1], repeat=len(E)):
            terms.append((a,q))
    def val(t, z):
        a, q = t
        ex = sum(a[v]*z[v] for v in range(n))
        s = sum(q[e]*z[x]*z[y] for e,(x,y) in enumerate(E))
        return (1j)**ex * (-1.0)**s
    A = np.array([[val(t,z) for t in terms] for z in P])
    b = np.array([np.exp(1j*np.pi*sum(z)/4) for z in P])
    # restricted (my) dictionary indices: a_v in {0,1}
    restr = [i for i,(a,q) in enumerate(terms) if all(x in (0,1) for x in a)]
    print(f"n={n}: full dict {len(terms)}, my dict {len(restr)}")
    for k in range(1, maxterms+1):
        hit_full = hit_restr = None
        for S in combinations(range(len(terms)), k):
            M = A[:, S]
            c, *_ = np.linalg.lstsq(M, b, rcond=None)
            if np.linalg.norm(M@c - b) < 1e-9 and np.all(np.abs(c) > 1e-9):
                hit_full = S; break
        if hit_full:
            infull_restricted = all(i in restr for i in hit_full)
            print(f"  k={k}: FULL dict solvable "
                  f"(uses only my-dict terms: {infull_restricted})")
            return
        else:
            print(f"  k={k}: no solution in full dict")
run(2, 3)
