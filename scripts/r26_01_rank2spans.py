"""r26_01_rank2spans.py -- (1) all rank-2 decompositions of a target on <= 4 qubits
and the number of stabilizer rays in each optimal span; (2) exhaustive exclusion of
rank <= 2 for psi (x) psi (4 qubits).

Usage: python3 scripts/r26_01_rank2spans.py
Targets:
  t1   = (0, i, i-1, -1)                (2 qubits, order x1 + 2 x2)
  u'   = 1_{00,10,01}                   (2 qubits)
  u    = 1_{|y|<=1}                     (3 qubits) = t_2 at n0 = 4 on the odd hyperplane
  t2_5 = 1_{|x| = 1 mod 4} on the odd hyperplane of 5 bits (4 qubits, coords x1..x4,
         x5 = 1 + x1 + ... + x4)
"""
import sys, itertools
import numpy as np
sys.path.insert(0, 'scripts')
from r26_01_stab import enum_stab, canon, quotient, exact_rank


def rank2_spans(t, S):
    """Return list of optimal 2-dim spans {frozenset of ray indices in span}."""
    x0 = int(np.nonzero(np.abs(t) > 0.5)[0][0])
    cand = np.nonzero(np.abs(S[:, x0]) > 0.5)[0]
    spans = set()
    for i1 in cand:
        s1 = S[i1]
        if exact_rank([t, s1]) < 2:
            raise ValueError("t is a stabilizer state")
        K1 = canon(quotient(S, [t, s1]))
        z = np.nonzero(~K1.any(axis=1))[0]   # rays in span(t, s1) (incl. s1)
        if len(z) >= 2:
            spans.add(frozenset(int(j) for j in z))
    return spans


def odd_hyperplane_t2(n0):
    n = n0 - 1
    t = np.zeros(2 ** n, complex)
    for x in range(2 ** n):
        bits = [(x >> j) & 1 for j in range(n)]
        w = sum(bits) + (1 + sum(bits)) % 2
        if w % 4 == 1:
            t[x] = 1
    return t


S = {n: enum_stab(n) for n in (2, 3, 4)}
t1 = np.array([0, 1j, 1j - 1, -1])
up = np.array([1, 1, 1, 0], complex)
targets = [('t1', t1, 2), ("u'", up, 2), ('u = t2 at n0=4', odd_hyperplane_t2(4), 3),
           ('t2 at n0=5', odd_hyperplane_t2(5), 4)]
for name, t, n in targets:
    sp = rank2_spans(t, S[n])
    print(name, ": number of optimal 2-dim spans =", len(sp),
          "; rays per span:", sorted(len(x) for x in sp), flush=True)
    for x in sp:
        if len(x) >= 3:
            print("   non-rigid span, rays:", [S[n][j].round(3).tolist() for j in sorted(x)])
            break

# (2) exhaustive rank <= 2 exclusion for psi (x) psi
S4 = S[4]
for name, psi in [('t1', t1), ("u'", up)]:
    t = np.kron(psi, psi)
    x0 = int(np.nonzero(np.abs(t) > 0.5)[0][0])
    cand = np.nonzero(np.abs(S4[:, x0]) > 0.5)[0]
    found = 0
    for i1 in cand:
        K1 = canon(quotient(S4, [t, S4[i1]]))
        if (~K1.any(axis=1)).sum() >= 2:
            found += 1
    print(name, "(x)2: number of s1 (covering x0) with a rank-2 partner:", found,
          "->", "chi >= 3" if found == 0 else "chi <= 2", flush=True)
