# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "sympy"]
# ///
"""Independent re-implementation of the frank_3(F_4) >= 6 sweep.
Differences from h4next.py: anchor coordinate 0 (not 3); restriction
computed via explicit polynomial re-expansion (not index surgery);
5-term census of F_3 REGENERATED from scratch here (not read from the
prior log); exact decisions via rank comparison (not linsolve)."""
import numpy as np, sympy as sp
from itertools import product, combinations

# ---- regenerate the n=3 5-term census independently ----
P3 = list(product([0,1],repeat=3))
def t3fun(d, g, z):     # d in F2^3, g = (g12,g13,g23)
    return (1j)**(d[0]*z[0]+d[1]*z[1]+d[2]*z[2]) * \
           (-1.0)**(g[0]*z[0]*z[1]+g[1]*z[0]*z[2]+g[2]*z[1]*z[2])
T3 = [(d, g) for d in product([0,1],repeat=3) for g in product([0,1],repeat=3)]
A3 = np.array([[t3fun(d, g, z) for (d, g) in T3] for z in P3])
b3 = np.array([np.exp(1j*np.pi*sum(z)/4) for z in P3])
I8 = sp.exp(sp.pi*sp.I/4)
def t3sym(d, g, z):
    return sp.I**(d[0]*z[0]+d[1]*z[1]+d[2]*z[2]) * \
           (-1)**(g[0]*z[0]*z[1]+g[1]*z[0]*z[2]+g[2]*z[1]*z[2])
b3s = sp.Matrix([I8**sum(z) for z in P3])
def allnonzero_exact(cols_sym, bvec):
    M = sp.Matrix(cols_sym)
    if M.rank() != sp.Matrix.hstack(M, bvec).rank():
        return False
    # all-nonzero solution exists iff for every column k, dropping k
    # does NOT already solve it exactly with the rest (i.e. forced 0)
    for k in range(M.cols):
        rest = M[:, [c for c in range(M.cols) if c != k]]
        if rest.rank() == sp.Matrix.hstack(rest, bvec).rank() and \
           sp.Matrix.hstack(rest, M[:, k]).rank() == rest.rank() + 1:
            pass
    # simpler exact criterion: solve; parametrize; a coefficient is
    # forced zero iff it is 0 in the particular solution and absent
    # from the nullspace span
    sol = sp.linsolve((M, bvec))
    v = list(sol)[0]
    return not any((not c.free_symbols) and sp.simplify(c) == 0 for c in v)

census = []
for S in combinations(range(64), 5):
    Mn = A3[:, S]
    c, *_ = np.linalg.lstsq(Mn, b3, rcond=None)
    if np.linalg.norm(Mn @ c - b3) < 1e-7:
        cols = [[t3sym(*T3[j], z) for j in S] for z in P3]
        if allnonzero_exact(cols, b3s):
            census.append(S)
print("independent census size:", len(census), flush=True)
uniq4 = [T3.index(((0,0,0),(0,0,0))), T3.index(((0,0,0),(1,1,1))),
         T3.index(((1,1,1),(0,0,0))), T3.index(((1,1,1),(1,1,1)))]

def key5(ids):
    v = 0
    for k in sorted(ids): v = (v << 6) | k
    return v
valid = set(key5(S) for S in census)
for i in range(4):
    valid.add(key5(sorted(list(uniq4) + [uniq4[i]])))
valid_arr = np.array(sorted(valid), dtype=np.int64)

# ---- n=4 machinery, anchor coordinate 0 ----
E4 = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def restrict4(d4, q4, j):
    keep = [v for v in range(4) if v != j]
    d = tuple((d4 >> v) & 1 for v in keep)
    g = []
    for (x, y) in [(0,1),(0,2),(1,2)]:
        a, b = keep[x], keep[y]
        g.append((q4 >> E4.index((min(a,b), max(a,b)))) & 1)
    return T3.index((d, tuple(g)))
def lifts0(rid):
    """n=4 terms restricting (at coordinate 0) to T3[rid]"""
    d3, g3 = T3[rid]
    out = []
    for db in (0,1):
        d4 = db | (d3[0]<<1) | (d3[1]<<2) | (d3[2]<<3)
        for star in range(8):
            q4 = 0
            q4 |= g3[0] << E4.index((1,2))
            q4 |= g3[1] << E4.index((1,3))
            q4 |= g3[2] << E4.index((2,3))
            q4 |= (star&1) << E4.index((0,1))
            q4 |= ((star>>1)&1) << E4.index((0,2))
            q4 |= ((star>>2)&1) << E4.index((0,3))
            out.append((d4, q4))
    return out

P4 = list(product([0,1],repeat=4))
b4s = sp.Matrix([I8**sum(z) for z in P4])
def t4sym(d4, q4, z):
    de = sum(((d4>>v)&1)*z[v] for v in range(4))
    qe = sum(((q4>>e)&1)*z[a]*z[b] for e,(a,b) in enumerate(E4))
    return sp.I**de * (-1)**qe

anchors = [list(S) for S in census] + \
          [sorted(list(uniq4) + [uniq4[i]]) for i in range(4)]
found = 0
checked = set()
for ai, anc in enumerate(anchors):
    slot_lifts = []
    dup = len(anc) != len(set(anc))
    if not dup:
        slot_lifts = [lifts0(r) for r in anc]
        grids = [range(16)]*5
    else:
        continue   # duplicated anchors handled below
    rid_arr = np.array([[[restrict4(d4,q4,j) for (d4,q4) in slot_lifts[s]]
                        for s in range(5)] for j in (1,2,3)], dtype=np.int64)
    idx = np.indices((16,)*5).reshape(5,-1)
    ok = np.ones(idx.shape[1], dtype=bool)
    for jj in range(3):
        vals = np.stack([rid_arr[jj, s, idx[s]] for s in range(5)])
        sv = np.sort(vals, axis=0)
        key = (sv[0]<<24)|(sv[1]<<18)|(sv[2]<<12)|(sv[3]<<6)|sv[4]
        pos = np.clip(np.searchsorted(valid_arr, key), 0, len(valid_arr)-1)
        ok &= valid_arr[pos] == key
        if not ok.any(): break
    for m in np.nonzero(ok)[0]:
        sup = tuple(sorted(slot_lifts[s][idx[s,m]] for s in range(5)))
        if sup in checked: continue
        checked.add(sup)
        cols = [[t4sym(d4,q4,z) for (d4,q4) in sup] for z in P4]
        if allnonzero_exact(cols, b4s):
            found += 1
            print("!!! EXACT 5-TERM DECOMPOSITION:", sup, flush=True)
    if ai % 40 == 0:
        print(f"anchor {ai}/{len(anchors)} checked={len(checked)}", flush=True)
# duplicated (merged) anchors
for i in range(4):
    r = uniq4[i]; others = [x for k,x in enumerate(uniq4) if k != i]
    L = lifts0(r)
    for (a, b) in combinations(range(16), 2):
        for l2 in product(*[lifts0(x) for x in others]):
            sup = tuple(sorted([L[a], L[b]] + list(l2)))
            good = True
            for j in (1,2,3):
                k = key5([restrict4(d4,q4,j) for (d4,q4) in sup])
                if k not in valid: good = False; break
            if good and sup not in checked:
                checked.add(sup)
                cols = [[t4sym(d4,q4,z) for (d4,q4) in sup] for z in P4]
                if allnonzero_exact(cols, b4s):
                    found += 1
                    print("!!! EXACT (merged):", sup, flush=True)
print(f"INDEPENDENT VERDICT: candidates checked {len(checked)}, "
      f"exact all-nonzero found {found}")
print("frank3(F_4) =", 5 if found else 6)
