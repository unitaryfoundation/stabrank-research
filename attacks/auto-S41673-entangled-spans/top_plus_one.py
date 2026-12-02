"""Exact test: can a 2-qubit letter a join a set of top letters in a partition certificate?

If L = (top letters U) + {a}, every off-diagonal pair of L contains a top letter, whose
row of k - M must vanish (k(top,top) = Xi = sum of weights). So a certificate exists iff
  (i)  k(x,y) is real for all x != y in L, and
  (ii) d = Xi - k on L is a nonnegative combination sum_P w_P d_P of partition
       semimetrics d_P(x,y) = [x, y in different classes] with sum_P w_P <= Xi
(the residual k(a,a) - Xi >= 0 is automatic). (ii) is a linear program; a failed triangle
inequality of d already refutes it. Prints, for each letter a and each U (all 4 tops,
and every subset), which test fails.

usage: top_plus_one.py
"""
from itertools import combinations
import numpy as np
from scipy.optimize import linprog
from block_search import stab_states, W8, F
from block_cert import partitions
from block_sector import is_product

S = stab_states(2)
t = np.kron(np.array([1, W8]) / np.sqrt(2), np.array([1, W8]) / np.sqrt(2))
ov = S.conj() @ t
good = np.flatnonzero(np.abs(ov) > 1e-9)
S, ov = S[good], ov[good]
Xi = F ** -2
K = (S.conj() @ S.T) / (ov[:, None] * ov.conj()[None, :])
fid = np.abs(ov) ** 2 / F ** 2
top = [int(a) for a in np.flatnonzero(fid > 1 - 1e-9)]


def test(L):
    sub = K[np.ix_(L, L)]
    n = len(L)
    if np.max(np.abs(sub.imag)) > 1e-9:
        return "complex"
    d = Xi - sub.real
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    for i, j in pairs:
        for k in range(n):
            if k not in (i, j) and d[i, j] > d[i, k] + d[k, j] + 1e-9:
                return "triangle"
    Ps = [P for P in partitions(list(range(n))) if len(P) > 1]
    A = np.array([[0.0 if any(i in c and j in c for c in P) else 1.0 for P in Ps]
                  for i, j in pairs])
    res = linprog(np.ones(len(Ps)), A_eq=A, b_eq=[d[i, j] for i, j in pairs],
                  bounds=(0, None), method="highs")
    if res.status != 0:
        return "not-partition"
    if res.fun > Xi + 1e-9:
        return f"weight {res.fun:.6f} > Xi"
    return f"ok slack {Xi - res.fun:+.6f}"


print("top letters", top, "Xi", Xi)
for a in sorted(set(range(len(S))) - set(top), key=lambda a: -fid[a]):
    tag = "prod" if is_product(S[a], 2) else "ENT "
    full = test(top + [a])
    oks = [U for s in (1, 2, 3) for U in combinations(top, s) if test(list(U) + [a]).startswith("ok")]
    print(f"{tag} {a:2d} fid/F^2 {fid[a]:.4f}  4 tops: {full:14s} admissible top subsets: {oks}")
