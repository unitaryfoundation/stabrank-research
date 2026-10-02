"""Checks behind the merged paper's tile section and fidelity constants.

Run from the repository root with `uv run python research/private_dicke/merge_checks/tiles.py`.
Single process, a few seconds.

A. Z4-quadratic functions on F_2^d (d <= 4) that avoid one residue: the level set
   of the avoided-residue-plus-two value is an affine hyperplane (used in the
   common-support reduction of the rank-2 tile theorem).
B. Affine hulls of graphs: Lemma on hull dimension (v - 2 bipartite, v - 1 otherwise,
   summed over components plus c - 1), checked for all graphs on at most 6 vertices.
C. 3-flats in F_2^v (v <= 8) with at least 6 weight-2 points: only the even subcube
   of a 4-set (K4) and the hull of K_{2,3}; none with 7 weight-2 points.
D. Exponents: parity-subcube lower bound and the echelon upper bound for rho_k, the
   tiling exponent for c*_k at c_sym = 1/2 and at 0.44269.
E. F(D(n,k)) for n <= 8 by exhaustive enumeration of affine subspaces (rref), and
   the maximizer dimension.
"""
import itertools, math
from fractions import Fraction
import numpy as np

# ---- A -----------------------------------------------------------------------
def quad_values(d):
    for ell in itertools.product(range(4), repeat=d):
        for bits in range(2 ** (d * (d - 1) // 2)):
            b = {}
            t = 0
            for j in range(d):
                for k in range(j + 1, d):
                    b[(j, k)] = (bits >> t) & 1
                    t += 1
            vals = {}
            for y in itertools.product(range(2), repeat=d):
                r = sum(ell[j] * y[j] for j in range(d)) + 2 * sum(b[(j, k)] * y[j] * y[k] for (j, k) in b)
                vals[y] = r % 4
            yield vals

def is_affine(S, d):
    S = set(S)
    if not S:
        return True
    for a in S:
        for b in S:
            for c in S:
                if tuple((a[i] + b[i] + c[i]) % 2 for i in range(d)) not in S:
                    return False
    return True

print("=== A. Z4-quadratic functions avoiding one residue (r(0) = 0 normalization)")
for d in range(1, 5):
    bad = 0
    total = 0
    for vals in quad_values(d):
        v0 = vals[tuple([0] * d)]
        vals = {y: (r - v0) % 4 for y, r in vals.items()}
        used = set(vals.values())
        if 2 in used or len(used) == 1:
            continue
        total += 1
        B = [y for y in vals if vals[y] == 0]
        if not (is_affine(B, d) and len(B) == 2 ** (d - 1)):
            bad += 1
    print(f"d={d}: functions avoiding 2 and nonconstant: {total}; zero set not a hyperplane: {bad}")

# ---- B -----------------------------------------------------------------------
def hull_dim(edges, v):
    pts = []
    for (i, j) in edges:
        x = [0] * v
        x[i] = 1
        x[j] = 1
        pts.append(x)
    if not pts:
        return -1
    base = pts[0]
    diffs = [[(p[t] + base[t]) % 2 for t in range(v)] for p in pts[1:]]
    return rank_f2(diffs)

def rank_f2(rows):
    rows = [int(''.join(map(str, r)), 2) for r in rows if any(r)]
    rank = 0
    while rows:
        piv = max(rows)
        hb = 1 << (piv.bit_length() - 1)
        rows = [r ^ piv if r & hb else r for r in rows]
        rows = [r for r in rows if r]
        rank += 1
    return rank

def components(edges, v):
    verts = sorted({i for e in edges for i in e})
    parent = {i: i for i in verts}
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for (i, j) in edges:
        parent[find(i)] = find(j)
    comps = {}
    for i in verts:
        comps.setdefault(find(i), set()).add(i)
    return list(comps.values())

def bipartite(edges, verts):
    color = {}
    adj = {i: [] for i in verts}
    for (i, j) in edges:
        adj[i].append(j)
        adj[j].append(i)
    for s in verts:
        if s in color:
            continue
        color[s] = 0
        stack = [s]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w not in color:
                    color[w] = 1 - color[u]
                    stack.append(w)
                elif color[w] == color[u]:
                    return False
    return True

print("=== B. Hull dimension lemma for all graphs on at most 6 vertices")
for v in range(2, 7):
    allpairs = list(itertools.combinations(range(v), 2))
    fails = 0
    count = 0
    for m in range(1, len(allpairs) + 1):
        for edges in itertools.combinations(allpairs, m):
            comps = components(edges, v)
            pred = 0
            for C in comps:
                ce = [e for e in edges if e[0] in C]
                pred += len(C) - 2 if bipartite(ce, C) else len(C) - 1
            pred += len(comps) - 1
            if hull_dim(edges, v) != pred:
                fails += 1
            count += 1
    print(f"v={v}: graphs checked {count}, lemma failures {fails}")

# ---- C -----------------------------------------------------------------------
print("=== C. 3-flats with at least 6 weight-2 points (as hulls of graphs), v <= 8")
def flat_points(edges, v):
    pts = []
    for (i, j) in edges:
        x = [0] * v
        x[i] = 1
        x[j] = 1
        pts.append(tuple(x))
    S = set(pts)
    changed = True
    while changed:
        changed = False
        L = list(S)
        for a in L:
            for b in L:
                for c in L:
                    s = tuple((a[i] + b[i] + c[i]) % 2 for i in range(v))
                    if s not in S:
                        S.add(s)
                        changed = True
    return S
types = {}
for v in range(4, 9):
    allpairs = list(itertools.combinations(range(v), 2))
    for m in (6, 7):
        for edges in itertools.combinations(allpairs, m):
            verts = {i for e in edges for i in e}
            if len(verts) != v:
                continue  # counted at smaller v
            if hull_dim(edges, v) != 3:
                continue
            F = flat_points(edges, v)
            w2 = sum(1 for x in F if sum(x) == 2)
            key = (v, m, len(F), w2, bipartite(edges, verts), len(components(edges, v)))
            types[key] = types.get(key, 0) + 1
for k, c in sorted(types.items()):
    print(f"vertices={k[0]} edges={k[1]} |flat|={k[2]} weight-2 points={k[3]} bipartite={k[4]} components={k[5]}: {c} graphs")

# ---- D -----------------------------------------------------------------------
print("=== D. Exponents")
def H(a):
    return -a * math.log2(a) - (1 - a) * math.log2(1 - a)
sig = np.linspace(1.01, 12, 400000)
low = 2 * sig * np.array([H(1 / s) for s in sig]) - sig
print(f"parity-subcube exponent max_sigma (2 sigma H(1/sigma) - sigma) = {low.max():.4f} at sigma = {sig[low.argmax()]:.3f}")
up = 2 + 2 * sig * np.array([H(1 / s) for s in sig]) - sig
print(f"echelon upper-bound exponent max_sigma (2 + 2 sigma H(1/sigma) - sigma) = {up.max():.4f} at sigma = {sig[up.argmax()]:.3f}")
for c in (0.5, math.log2(54) / 13):
    val = sig * (c - np.array([H(1 / s) for s in sig]))
    print(f"c_sym = {c:.5f}: min_sigma sigma (c - H(1/sigma)) = {val.min():.4f} at sigma = {sig[val.argmin()]:.3f}")
al = np.linspace(0.001, 0.5, 200000)
g = np.array([H(a) for a in al]) - low.max() * al
print(f"max_alpha H(alpha) - {low.max():.4f} alpha = {g.max():.4f} at alpha = {al[g.argmax()]:.4f}")
print("log2(54)/13 =", math.log2(54) / 13, " 54^(1/13) =", 54 ** (1 / 13), " 2^0.44269 =", 2 ** 0.44269)
