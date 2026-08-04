# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Degree-2 multiplier certificate search for the Pfaffian additivity
lemma at n = 6:  M = sum_T q_T * H_T  with q_T multilinear of degree
<= 2 in the 30 variables (d_e, k_e), modulo x^2 = x, over F2.

Monomials are encoded as frozensets of variable ids: d_e -> e,
k_e -> 15 + e. Rows of the GF(2) system are packed into uint64 words.
"""
import itertools
import numpy as np

verts = range(6)
edges = [(a, b) for a in verts for b in verts if a < b]
eidx = {e: i for i, e in enumerate(edges)}
E = 15

def dvar(e): return e
def kvar(e): return 15 + e

fours = list(itertools.combinations(verts, 4))

def pm_pairs(T):
    out = []
    for e in itertools.combinations(T, 2):
        rest = tuple(v for v in T if v not in e)
        if eidx[e] < eidx[rest]:
            out.append((eidx[e], eidx[rest]))
    return out

pms = []
def gen(used, cur):
    if len(used) == 6:
        pms.append(tuple(sorted(cur)))
        return
    v = min(set(verts) - used)
    for w in verts:
        if w != v and w not in used:
            gen(used | {v, w}, cur + [eidx[tuple(sorted((v, w)))]])
gen(set(), [])
pms = sorted(set(pms))

# target M: mixed part of Pf6(d + k)
target = {}
def tadd(poly, mon):
    poly[mon] = poly.get(mon, 0) ^ 1
    if not poly[mon]:
        del poly[mon]
for pm in pms:
    for g in range(3):
        rest = [x for i, x in enumerate(pm) if i != g]
        tadd(target, frozenset({dvar(rest[0]), dvar(rest[1]), kvar(pm[g])}))
        tadd(target, frozenset({dvar(pm[g]), kvar(rest[0]), kvar(rest[1])}))

# H_T monomials
H = []
for T in fours:
    h = []
    for (e, f) in pm_pairs(T):
        h.append(frozenset({dvar(e), kvar(f)}))
        h.append(frozenset({dvar(f), kvar(e)}))
    H.append(h)

# multiplier monomials: all multilinear monomials of degree <= 2 in 30 vars
mult_mons = [frozenset()]
mult_mons += [frozenset({v}) for v in range(30)]
mult_mons += [frozenset(c) for c in itertools.combinations(range(30), 2)]
NM = len(mult_mons)                      # 466
nun = 15 * NM                            # 6990

# unknown id: t * NM + m
# row index: product monomial (frozenset) -> row
rows = {}
def radd(mon, var):
    r = rows.setdefault(mon, set())
    r.symmetric_difference_update({var})

for t in range(15):
    for hm in H[t]:
        for mi, mm in enumerate(mult_mons):
            prod = hm | mm               # multilinear product (x^2 = x)
            radd(prod, t * NM + mi)

mons = sorted(set(rows) | set(target), key=lambda s: (len(s), sorted(s)))
nrows = len(mons)
W = (nun + 1 + 63) // 64
mat = np.zeros((nrows, W), dtype=np.uint64)
for i, m in enumerate(mons):
    for v in rows.get(m, ()):
        mat[i, v >> 6] |= np.uint64(1 << (v & 63))
    if target.get(m, 0):
        mat[i, nun >> 6] |= np.uint64(1 << (nun & 63))

print(f"system: {nrows} rows x {nun} unknowns")

# GF(2) elimination, pivot on unknown columns only
pivot_rows = {}
row_used = np.zeros(nrows, dtype=bool)
for col in range(nun):
    w, b = col >> 6, np.uint64(1 << (col & 63))
    has = ((mat[:, w] & b) != 0) & ~row_used
    idx = np.nonzero(has)[0]
    if idx.size == 0:
        continue
    p = idx[0]
    row_used[p] = True
    pivot_rows[col] = p
    others = ((mat[:, w] & b) != 0)
    others[p] = False
    mat[others] ^= mat[p]

# check: any remaining row with rhs set but zero on all unknowns?
rhs_w, rhs_b = nun >> 6, np.uint64(1 << (nun & 63))
def row_unknown_zero(i):
    for col in range(nun):
        if mat[i, col >> 6] & np.uint64(1 << (col & 63)):
            return False
    return True
bad = any((mat[i, rhs_w] & rhs_b) and row_unknown_zero(i)
          for i in range(nrows) if not row_used[i])
if bad:
    print("NO certificate with degree <= 2 multipliers")
    raise SystemExit(1)

# extract solution (free unknowns = 0) and verify symbolically
sol = np.zeros(nun, dtype=np.uint8)
for col, p in sorted(pivot_rows.items(), reverse=True):
    v = 1 if (mat[p, rhs_w] & rhs_b) else 0
    for c2 in range(col + 1, nun):
        if mat[p, c2 >> 6] & np.uint64(1 << (c2 & 63)):
            v ^= int(sol[c2])
    sol[col] = v

lhs = {}
for t in range(15):
    for hm in H[t]:
        for mi, mm in enumerate(mult_mons):
            if sol[t * NM + mi]:
                tadd(lhs, hm | mm)
assert lhs == target, "certificate fails symbolic verification"
nz = int(sol.sum())
print(f"CERTIFICATE FOUND: {nz} nonzero multiplier coefficients; verified")
# summarize per T
for t in range(15):
    used_m = [mult_mons[mi] for mi in range(NM) if sol[t * NM + mi]]
    if used_m:
        def fmt(m):
            if not m: return "1"
            return "*".join(("d" if v < 15 else "k") + str(edges[v % 15])
                            for v in sorted(m))
        print(f"T={fours[t]}: q = " + " + ".join(fmt(m) for m in used_m))
