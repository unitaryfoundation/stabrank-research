# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "sympy"]
# ///
"""CORRECTED frank_3(F_4) >= 5: exclude 4-term decompositions of F_4
over the TRUE 16384-term dictionary.
Argument: restricting a 4-term decomposition of F_4 at any coordinate
gives a decomposition of F_3 with <= 4 terms; merging would give <= 3,
impossible since frank_3(F_3) = 4; so the four restrictions are
distinct and form one of the 1368 census members. Anchor on
coordinate 0, filter by coordinates 1,2,3, exact-solve survivors.
Usage: h4redo.py <shard> <nshards>"""
import sys, ast, numpy as np
from itertools import product
shard, nsh = int(sys.argv[1]), int(sys.argv[2])
n3, n4 = 3, 4
E3 = [(a,b) for a in range(3) for b in range(a+1,3)]
E4 = [(a,b) for a in range(4) for b in range(a+1,4)]
T3 = [(d,l,c) for d in product([0,1],repeat=3)
      for l in product([0,1],repeat=3) for c in product([0,1],repeat=3)]
i3 = {t:k for k,t in enumerate(T3)}
T4 = [(d,l,c) for d in product([0,1],repeat=4)
      for l in product([0,1],repeat=4) for c in product([0,1],repeat=6)]
census = [tuple(sorted(ast.literal_eval(x))) for x in open("t4census.txt")]
def key4(ids):
    v = 0
    for k in sorted(ids): v = (v<<9)|k
    return v
valid = np.array(sorted(key4(S) for S in census), dtype=np.int64)

def restrict(t4, j):
    d,l,c = t4
    keep = [v for v in range(4) if v != j]
    d2 = tuple(d[v] for v in keep); l2 = tuple(l[v] for v in keep)
    c2 = []
    for (x,y) in E3:
        a,b = keep[x], keep[y]
        c2.append(c[E4.index((min(a,b),max(a,b)))])
    return i3[(d2,l2,tuple(c2))]
def lifts0(rid):
    """n=4 terms restricting to T3[rid] at coordinate 0: 2*2*8 = 32"""
    d3,l3,c3 = T3[rid]
    out = []
    for dj in (0,1):
        for lj in (0,1):
            for st in range(8):
                d = (dj,)+d3; l = (lj,)+l3
                c = [0]*6
                c[E4.index((1,2))] = c3[0]
                c[E4.index((1,3))] = c3[1]
                c[E4.index((2,3))] = c3[2]
                c[E4.index((0,1))] = st & 1
                c[E4.index((0,2))] = (st>>1) & 1
                c[E4.index((0,3))] = (st>>2) & 1
                out.append((d,l,tuple(c)))
    return out

P4 = list(product([0,1],repeat=4))
import sympy as sp
I8 = sp.exp(sp.pi*sp.I/4)
bs = sp.Matrix([I8**sum(z) for z in P4])
def sym(t4, z):
    d,l,c = t4
    e = sum(l[v]*z[v] for v in range(4)) + \
        sum(c[k]*z[a]*z[b] for k,(a,b) in enumerate(E4))
    return sp.I**sum(d[v]*z[v] for v in range(4)) * (-1)**e

survivors = 0; exact = 0
for ai, anc in enumerate(census):
    if ai % nsh != shard: continue
    L = [lifts0(r) for r in anc]
    rid = np.array([[[restrict(t, j) for t in L[s]] for s in range(4)]
                    for j in (1,2,3)], dtype=np.int64)
    tot = 32**4
    g = np.arange(tot, dtype=np.int64)
    idx = np.stack([(g >> (5*s)) & 31 for s in range(4)])
    ok = np.ones(tot, dtype=bool)
    for j in range(3):
        v = np.stack([rid[j, s, idx[s]] for s in range(4)])
        sv = np.sort(v, axis=0)
        key = (sv[0]<<27)|(sv[1]<<18)|(sv[2]<<9)|sv[3]
        pos = np.clip(np.searchsorted(valid, key), 0, len(valid)-1)
        ok &= valid[pos] == key
        if not ok.any(): break
    for m in np.nonzero(ok)[0]:
        survivors += 1
        sup = [L[s][idx[s, m]] for s in range(4)]
        M = sp.Matrix([[sym(t, z) for t in sup] for z in P4])
        sol = sp.linsolve((M, bs))
        if sol == sp.EmptySet: continue
        v = list(sol)[0]
        if any((not cc.free_symbols) and sp.simplify(cc) == 0 for cc in v):
            continue
        exact += 1
        print("!!! 4-TERM DECOMPOSITION OF F_4 EXISTS:", sup, flush=True)
    if (ai//nsh) % 20 == 0:
        print(f"anchor {ai}/{len(census)} surv={survivors} exact={exact}",
              flush=True)
print(f"shard {shard} DONE: survivors={survivors} exact={exact}")
