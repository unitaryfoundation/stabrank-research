"""Certificate search for the Pfaffian additivity lemma at n = 6.

Lemma: if H_T(d,k) := sum_{e subset T} d_e k_{ebar(T)} = 0 for every
4-subset T of [6], then M(d,k) := mixed part of Pf6(d+k) = 0.

We look for linear-form multipliers alpha_T (in d) and gamma_T (in k)
with  M = sum_T (alpha_T + gamma_T) H_T  modulo the multilinear
reductions x^2 = x, over F2. Such an identity is a standalone,
hand-checkable proof of the lemma.
"""
import itertools

verts = range(6)
edges = [(a, b) for a in verts for b in verts if a < b]
eidx = {e: i for i, e in enumerate(edges)}
E = len(edges)

def pm_pairs(T):
    """perfect matching pairs (as edge-index pairs) of a 4-set tuple T"""
    out = []
    for e in itertools.combinations(T, 2):
        rest = tuple(v for v in T if v not in e)
        if eidx[e] < eidx[rest]:
            out.append((eidx[e], eidx[rest]))
    return out

fours = list(itertools.combinations(verts, 4))
assert len(fours) == 15

# perfect matchings of [6] as triples of edge indices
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
assert len(pms) == 15

# Monomial encoding: ('dd', e1, e2, f) for d_e1 d_e2 k_f (e1<e2);
# ('kk', e, f1, f2); ('dk', e, f) for the degree-2 residue d_e k_f.
def add(poly, mon):
    poly[mon] = poly.get(mon, 0) ^ 1
    if not poly[mon]:
        del poly[mon]

target = {}
for pm in pms:
    for g in range(3):
        rest = tuple(x for i, x in enumerate(pm) if i != g)
        add(target, ('dd', rest[0], rest[1], pm[g]))     # d d k
        add(target, ('kk', pm[g], rest[0], rest[1]))     # d k k

# hypothesis forms: H_T = sum over pm pairs (e, ebar) of T of
# d_e k_ebar + d_ebar k_e
H = []
for T in fours:
    h = []
    for (e, f) in pm_pairs(T):
        h.append((e, f))
        h.append((f, e))
    H.append(h)                     # list of (d-edge, k-edge)

# unknowns: a[T][e] (alpha), c[T][f] (gamma), b[T] (constant): 465
nun = 15 * E * 2 + 15
def avar(t, e): return t * E + e
def cvar(t, f): return 15 * E + t * E + f
def bvar(t): return 30 * E + t

# build rows: monomial -> F2 row over unknowns; rhs from target
rows = {}
def rowadd(mon, var):
    r = rows.setdefault(mon, set())
    if var in r: r.remove(var)
    else: r.add(var)

for t in range(15):
    for (de, kf) in H[t]:
        for e in range(E):          # alpha_T = sum_e a d_e
            if e == de:
                rowadd(('dk', de, kf), avar(t, e))
            else:
                lo, hi = min(e, de), max(e, de)
                rowadd(('dd', lo, hi, kf), avar(t, e))
        for f in range(E):          # gamma_T = sum_f c k_f
            if f == kf:
                rowadd(('dk', de, kf), cvar(t, f))
            else:
                lo, hi = min(f, kf), max(f, kf)
                rowadd(('kk', de, lo, hi), cvar(t, f))
        rowadd(('dk', de, kf), bvar(t))   # constant multiplier

mons = sorted(set(rows) | set(target))
# Gaussian elimination over F2, rows as int bitmasks over unknowns + rhs
mat = []
for m in mons:
    bits = 0
    for v in rows.get(m, ()):
        bits |= 1 << v
    rhs = target.get(m, 0)
    mat.append(bits | (rhs << nun))

pivots = {}
for i in range(len(mat)):
    r = mat[i]
    for pc in sorted(pivots):
        if (r >> pc) & 1:
            r ^= pivots[pc]
    lead = -1
    for v in range(nun):
        if (r >> v) & 1:
            lead = v
            break
    if lead < 0:
        if (r >> nun) & 1:
            print("NO certificate with linear multipliers")
            raise SystemExit(1)
        continue
    pivots[lead] = r

# extract a solution (free vars = 0)
sol = [0] * nun
for pc in sorted(pivots, reverse=True):
    r = pivots[pc]
    v = (r >> nun) & 1
    for x in range(pc + 1, nun):
        if (r >> x) & 1:
            v ^= sol[x]
    sol[pc] = v

# verify the certificate symbolically: recompute both sides
lhs = {}
for t in range(15):
    for (de, kf) in H[t]:
        for e in range(E):
            if sol[avar(t, e)]:
                if e == de: add(lhs, ('dk', de, kf))
                else: add(lhs, ('dd', min(e, de), max(e, de), kf))
        for f in range(E):
            if sol[cvar(t, f)]:
                if f == kf: add(lhs, ('dk', de, kf))
                else: add(lhs, ('kk', de, min(f, kf), max(f, kf)))
        if sol[bvar(t)]:
            add(lhs, ('dk', de, kf))
assert lhs == target, "certificate does not reproduce M"
nz = sum(sol)
print(f"CERTIFICATE FOUND: {nz} nonzero multiplier coefficients "
      f"(of {nun}); verified symbolically")
# print in readable form
for t in range(15):
    al = [edges[e] for e in range(E) if sol[avar(t, e)]]
    ga = [edges[f] for f in range(E) if sol[cvar(t, f)]]
    if al or ga:
        print(f"T={fours[t]}: alpha={al} gamma={ga}")
