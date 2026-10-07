"""r28_03_classes4.py -- AGL(4,2)-classes of 0/1 targets on 4 qubits with a combinatorial
chi <= 2 test (S0180/S0181: chi(1_S) = 2 iff S is a flat difference (N), a symmetric
difference of incomparable flats (X), or deg 1_S = 2 on aff(S) and S not a flat) and the
order of the setwise stabilizer of S in AGL(4,2).  Prints the classes with chi >= 3."""
import sys, itertools
import numpy as np
sys.path.insert(0, 'scripts')
from r28_03_spans import subset_orbit_reps, agl_generators
from r26_01_stab import flats

n = 4; N = 16
FL = [frozenset(A) for A in flats(n)]
FLset = set(FL)
def is_flat(S): return frozenset(S) in FLset
def aff(S):
    S = list(S); x0 = S[0]
    span = {0}
    for s in S:
        d = s ^ x0
        if d not in span: span = span | {v ^ d for v in span}
    return frozenset(x0 ^ v for v in span)
def degree(S):
    """F2-degree of 1_S as a polynomial on aff(S) (Moebius transform in flat coordinates)."""
    A = sorted(aff(S)); x0 = A[0]
    # basis of direction space
    basis = []; span = {0}
    for a in A:
        d = a ^ x0
        if d not in span: basis.append(d); span = span | {v ^ d for v in span}
    k = len(basis)
    f = np.zeros(2 ** k, np.int64)
    for y in range(2 ** k):
        x = x0
        for j in range(k):
            if (y >> j) & 1: x ^= basis[j]
        f[y] = 1 if x in S else 0
    # Moebius: coefficient of monomial y^T = sum_{y <= T} f(y)
    for j in range(k):
        for y in range(2 ** k):
            if (y >> j) & 1: f[y] ^= f[y ^ (1 << j)]
    return max((bin(T).count('1') for T in range(2 ** k) if f[T]), default=-1)
def chi2_combinatorial(S):
    S = frozenset(S)
    if is_flat(S): return 1
    for A1 in FL:
        for A2 in FL:
            if A1 < A2 and len(A2) >= 4 * len(A1) and A2 - A1 == S: return 2
    for A1, A2 in itertools.combinations(FL, 2):
        if not (A1 <= A2 or A2 <= A1) and (A1 ^ A2) == S: return 2
    if degree(S) == 2: return 2
    return 3  # means >= 3
# full AGL(4,2) as permutations, for stabilizer orders
gens = agl_generators(n)
G = {tuple(range(N))}; frontier = [tuple(range(N))]
while frontier:
    new = []
    for g in frontier:
        for h in gens:
            k = tuple(h[g[x]] for x in range(N))
            if k not in G: G.add(k); new.append(k)
    frontier = new
print("|AGL(4,2)| =", len(G))
reps = subset_orbit_reps(n)
print("classes:", len(reps))
rows = []
for mask in reps:
    S = [x for x in range(N) if (mask >> x) & 1]
    if not S: continue
    c = chi2_combinatorial(S)
    stab = sum(1 for g in G if {g[x] for x in S} == set(S))
    rows.append((len(S), c, stab, S))
rows.sort()
from collections import Counter
print("by (|S|, chi-flag):", sorted(Counter((r[0], r[1]) for r in rows).items()))
for r in rows:
    if r[1] >= 3:
        print("|S|=%2d chi>=3 |Stab|=%5d S=%s" % (r[0], r[2], r[3]))
