# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "sympy"]
# ///
"""Decide frank_3(F_4) = 5 vs 6 by restriction compatibility.
Anchor: coordinate-3 restriction must be one of the 266 classified
5-term supports of F_3 (case A) or the unique 4-support with one
doubled term (case B). Enumerate all lifts, filter by the other three
coordinate restrictions, exact-solve survivors."""
import ast, numpy as np
from itertools import product, combinations

# n=3 term id: d(3 bits) | q(3 bits)  -> 6-bit id
def tid3(d, q):
    return ((d[0]|(d[1]<<1)|(d[2]<<2)) << 3) | (q[0]|(q[1]<<1)|(q[2]<<2))

L = "n3class5_full.log"
supports266 = []
for line in open(L):
    line = line.strip()
    if line.startswith("[("):
        terms = ast.literal_eval(line)
        supports266.append(tuple(sorted(tid3(d, q) for d, q in terms)))
assert len(supports266) == 266
uniq4 = tuple(sorted(tid3(d, q) for d in [(0,0,0),(1,1,1)]
              for q in [(0,0,0),(1,1,1)]))

def pack(key):  # sorted 5-tuple of 6-bit ids -> int
    v = 0
    for k in key: v = (v << 6) | k
    return v
valid = set(pack(s) for s in supports266)
for i in range(4):                       # merged patterns
    key = tuple(sorted(uniq4 + (uniq4[i],)))
    valid.add(pack(key))
valid_arr = np.array(sorted(valid), dtype=np.int64)

# n=4 terms: d 4 bits, q = 6 edges order (01,02,03,12,13,23)
E4 = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def restrict(d4, q4, j):
    """drop coordinate j: returns 6-bit n=3 id (coords order preserved)"""
    keep = [v for v in range(4) if v != j]
    d = tuple((d4 >> v) & 1 for v in keep)
    E3 = [(0,1),(0,2),(1,2)]
    q = []
    for (a, b) in [(keep[x], keep[y]) for (x, y) in E3]:
        e = E4.index((min(a,b), max(a,b)))
        q.append((q4 >> e) & 1)
    return ((d[0]|(d[1]<<1)|(d[2]<<2)) << 3) | (q[0]|(q[1]<<1)|(q[2]<<2))

def lifts_of(rid):
    """all 16 n=4 terms whose coordinate-3 restriction is rid"""
    d3 = rid >> 3; q3 = rid & 7
    out = []
    for db in (0, 1):
        d4 = (d3 & 1) | (((d3>>1)&1)<<1) | (((d3>>2)&1)<<2) | (db<<3)
        for star in range(8):
            # base q edges among {0,1,2}: 01,02,12 map to E4 idx 0,1,3
            q4 = ((q3&1)<<0) | (((q3>>1)&1)<<1) | (((q3>>2)&1)<<3)
            q4 |= ((star&1)<<2) | (((star>>1)&1)<<4) | (((star>>2)&1)<<5)
            out.append((d4, q4))
    return out

def survivors_for(anchor_terms):
    """anchor_terms: list of 5 restricted ids (slots); returns list of
    5-term (d4,q4) supports passing all four restriction filters"""
    lifts = [lifts_of(r) for r in anchor_terms]
    # rid arrays: for j in 0,1,2: shape (5, 16)
    rids = np.array([[[restrict(d4, q4, j) for (d4, q4) in lifts[s]]
                     for s in range(5)] for j in range(3)], dtype=np.int64)
    idx = np.indices((16,)*5).reshape(5, -1)      # 5 x 1048576
    ok = np.ones(idx.shape[1], dtype=bool)
    for j in range(3):
        vals = np.stack([rids[j, s, idx[s]] for s in range(5)])  # 5 x M
        svals = np.sort(vals, axis=0)
        key = (svals[0]<<24)|(svals[1]<<18)|(svals[2]<<12)|(svals[3]<<6)|svals[4]
        pos = np.searchsorted(valid_arr, key)
        pos = np.clip(pos, 0, len(valid_arr)-1)
        ok &= valid_arr[pos] == key
        if not ok.any(): return []
    outs = []
    for m in np.nonzero(ok)[0]:
        sup = tuple(sorted(lifts[s][idx[s, m]] for s in range(5)))
        outs.append(sup)
    return outs

cands = set()
for si, sup in enumerate(supports266):
    for s in survivors_for(list(sup)):
        cands.add(s)
    if si % 40 == 0:
        print(f"anchor {si}/266, cands so far {len(cands)}", flush=True)
# case B: doubled term
for i in range(4):
    base = list(uniq4)
    r = base[i]
    others = [x for k, x in enumerate(base) if k != i]
    lifts_r = lifts_of(r)
    for (l1i, l2i) in combinations(range(16), 2):
        anchor = None  # handled by explicit slots below
        lifts = [ [lifts_r[l1i]], [lifts_r[l2i]] ] + [lifts_of(x) for x in others]
        # brute force 1*1*16^3 = 4096 per pair
        for a in lifts[2]:
            for bta in lifts[3]:
                for cta in lifts[4]:
                    sup = tuple(sorted([lifts[0][0], lifts[1][0], a, bta, cta]))
                    ok = True
                    for j in range(3):
                        key = tuple(sorted(restrict(d4,q4,j) for (d4,q4) in sup))
                        if pack(key) not in valid: ok = False; break
                    if ok: cands.add(sup)
print(f"total compatibility survivors: {len(cands)}", flush=True)

# exact confirmation
import sympy as sp
I8 = sp.exp(sp.pi*sp.I/4)
pts4 = list(product([0,1],repeat=4))
def tvale4(d4, q4, z):
    dexp = sum(((d4>>v)&1)*z[v] for v in range(4))
    qexp = sum(((q4>>e)&1)*z[a]*z[b] for e,(a,b) in enumerate(E4))
    return (sp.I)**dexp * (-1)**qexp
be = sp.Matrix([I8**sum(z) for z in pts4])
wins = []
for sup in sorted(cands):
    Me = sp.Matrix([[tvale4(d4,q4,z) for (d4,q4) in sup] for z in pts4])
    sol = sp.linsolve((Me, be))
    if sol == sp.EmptySet: continue
    v = list(sol)[0]
    if any((not c.free_symbols) and sp.simplify(c) == 0 for c in v): continue
    wins.append((sup, v))
    print("EXACT 5-TERM DECOMPOSITION OF F_4:", sup, flush=True)
print(f"exact all-nonzero survivors: {len(wins)}")
print("CONCLUSION:", "frank3(F_4) = 5" if wins else
      "frank3(F_4) = 6 (no 5-term decomposition exists; upper bound 6 known)")
