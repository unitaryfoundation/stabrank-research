#!/usr/bin/env python3
"""Round 29 route 25: S0940 (V4 on 4 qubits), S0421 (sieve square V2 x V2, V1 x V2), S0422 (adjoining
a point state).  uv run --with numpy python scripts/r29_25_amax.py
V4 and V2 x V2 are done by hand-rolled code: V = all atom-constant functions vanishing on the zero
atom, so Sigma(V) = atom-constant stabilizer states; exponents of L_V/L_S by determinantal divisors
(r29_25_lib.dd_exps).  sigma_and_amax (r26_04_amax) only as a cross-check."""
import itertools, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_25_lib import all_states, dd_exps  # noqa: E402
from r26_04_amax import sigma_and_amax, make_state, is_stabilizer, tensor  # noqa: E402

b = lambda x, j: x >> j & 1
G4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def is_flat(pts):
    P = set(pts)
    return len(P) > 0 and len(P) & (len(P) - 1) == 0 and all(x ^ y ^ z in P for x in P for y in P for z in P)


# ---- S0940: V4 on 4 qubits
q1 = lambda x: (b(x, 0) * b(x, 1) + b(x, 0) * b(x, 2) + b(x, 1) * b(x, 2)) % 2
q2 = lambda x: (b(x, 0) + b(x, 0) * b(x, 1) + b(x, 1) * b(x, 3)) % 2
cell = [2 * q1(x) + q2(x) for x in range(16)]
cells = [[x for x in range(16) if cell[x] == c] for c in range(4)]
print("V4 cells (q1,q2)=00,01,10,11 sizes:", [len(c) for c in cells], "flats:", [is_flat(c) for c in cells])
print("V4 unions of cells that are flats:", [U for k in range(1, 5) for U in itertools.combinations(range(4), k)
                                              if is_flat([x for c in U for x in cells[c]])])
st = all_states(4)
sig = [s for s in st if all(len({int(s[x]) for x in C}) == 1 for C in cells)]
print("4-qubit rays:", len(st), " cell-constant rays (= Sigma(V4)):", len(sig))
cols = [[G4[int(s[C[0]])] if s[C[0]] >= 0 else (0, 0) for C in cells] for s in sig]
N = [[cols[j][i] for j in range(len(cols))] for i in range(4)]
print("V4: exponents of L_V/L_S by determinantal divisors:", dd_exps(N))
V4 = [make_state(4, lambda x: True, lambda x, s1=s1, s2=s2: 2 * (s1 * q1(x) + s2 * q2(x))) for s1 in (0, 1) for s2 in (0, 1)]
r = sigma_and_amax(V4)
print("V4 cross-check sigma_and_amax: |Sigma| %d K %d exps %s" % (r["nsigma"], r["K"], r["exps"]))
# ---- S0421: V2 x V2 on 8 qubits (n0 = 4), x = low 4 bits, y = high 4 bits
w = lambda x: bin(x).count("1")
O = [x for x in range(16) if w(x) % 2]
cl = {(a, c): [x | (y << 4) for x in O for y in O if w(x) == a and w(y) == c] for a in (1, 3) for c in (1, 3)}
keys = sorted(cl)
zero = [p for p in range(256) if not (w(p & 15) % 2 and w(p >> 4) % 2)]
fl = [U for k in range(1, 5) for U in itertools.combinations(keys, k) if is_flat([p for c in U for p in cl[c]])]
flz = [U for k in range(0, 5) for U in itertools.combinations(keys, k) if is_flat(zero + [p for c in U for p in cl[c]])]
print("V2xV2 cells: 4 x %d points, zero atom %d points; flat unions of cells: %s; flat unions with the zero atom: %s"
      % (len(cl[keys[0]]), len(zero), fl, flz))
sig2 = []
for vals in itertools.product(range(4), repeat=3):
    z = dict(zip(keys, (0,) + vals))
    supp = sorted(p for c in keys for p in cl[c])
    zval = {p: z[c] for c in keys for p in cl[c]}
    if is_stabilizer(supp, zval):
        sig2.append([G4[z[c]] for c in keys])
print("cell-constant Clifford phases on O x O (value 1 on one cell):", len(sig2))
N2 = [[sig2[j][i] for j in range(len(sig2))] for i in range(4)]
print("V2xV2: exponents of L_V/L_S by determinantal divisors:", dd_exps(N2))
odd = lambda n: (lambda x: w(x) % 2 == 1)
V2 = [make_state(4, odd(4), lambda x: 0), make_state(4, odd(4), lambda x: 2 * ((w(x) * (w(x) - 1) // 2) % 2))]
V1 = [make_state(2, lambda x: True, lambda x: 0), make_state(2, lambda x: True, lambda x: b(x, 0) + 2 * b(x, 1))]
prod = lambda A, B, nb: [tensor(s, t, nb) for s in A for t in B]
for name, sp in (("V2 x V2 (8 qubits)", prod(V2, V2, 4)), ("V1 x V2 (6 qubits)", prod(V1, V2, 4)),
                 ("V1 x V1 (4 qubits)", prod(V1, V1, 2))):
    r = sigma_and_amax(sp)
    print("%s cross-check: |Sigma| %d K %d exps %s a_max %s" % (name, r["nsigma"], r["K"], r["exps"], r["amax"]))
# ---- S0422: adjoin the point state delta_{0^n} (x) delta_1 on a new (high) qubit
for name, sp, n in (("V2", V2, 4), ("V1 x V2", prod(V1, V2, 4), 6)):
    d0 = np.array([0, -1], dtype=np.int64)
    new = [tensor(d0, s, n) for s in sp]
    pt = np.full(1 << (n + 1), -1, dtype=np.int64)
    pt[1 << n] = 0
    r0, r1 = sigma_and_amax(sp), sigma_and_amax(new + [pt])
    print("S0422 %s: exps %s (|Sigma| %d) -> V': exps %s (|Sigma| %d)" % (name, r0["exps"], r0["nsigma"], r1["exps"], r1["nsigma"]))
