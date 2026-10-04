"""Tight case m = 5, two-qubit images (d = 2), r = 2.

A d = 2 term is A Phi_2(x) = u + x (P1 + P2) u + x^2 P1 P2 u with u a
stabilizer state, P1, P2 commuting Paulis (with phases) such that P1, P2,
P1 P2 are not in the stabilizer group of u up to phase (then span(u, P1 u,
P2 u, P1 P2 u) is a [[n,2]] code and A is a Clifford isometry).  The count
3 r = 6 = dim Sym_5 is tight, so all of u, (P1+P2)u, P1P2u are symmetric
stabilizer states.  This script enumerates all such terms on 5 qubits and
tests every pair for Phi_5(x) in the C(x)-span.
"""
import itertools, json, sys
import numpy as np
from stab import *

n = 5
N = 1 << n
sym = symmetric_stabilizer_states(n)
names = list(sym)
V = np.column_stack([sym[k] for k in names])
Psym = V @ np.linalg.pinv(V)          # projector onto V_5 = Sym_5


def is_sym(v, tol=1e-9):
    return np.linalg.norm(Psym @ v - v) < tol * max(1, np.linalg.norm(v))


def which_sym(v):
    for k in names:
        s = sym[k]
        c = np.vdot(s, v) / np.vdot(s, s)
        if np.linalg.norm(v - c * s) < 1e-9:
            return k, c
    return None


terms = []
groups = {k: stabilizer_codes(n, sym[k]) for k in names}
for uk in names:
    u = sym[uk]
    G = groups[uk]
    # P with P u symmetric (P not in G)
    Ps = [c for c in range(4 ** n) if c not in G and is_sym(apply_pauli(n, c, u))]
    for P in Ps:
        Pu = apply_pauli(n, P, u)
        for P1 in range(4 ** n):
            if P1 in G or not paulis_commute(n, P1, P):
                continue
            P2, ph = pauli_mul(n, P1, P)
            if P2 in G:
                continue
            P1u = apply_pauli(n, P1, u)
            P2u = apply_pauli(n, P2, u)
            for a in range(4):
                for b in range(4):
                    v = (1j) ** a * P1u + (1j) ** b * P2u
                    if is_sym(v):
                        w = (1j) ** (a + b) * ph * Pu  # (i^a P1)(i^b P2) u = i^{a+b} P1 P2 u
                        terms.append((uk, P, P1, a, b, u, v, w))
print("symmetric d=2 terms on 5 qubits:", len(terms))
# deduplicate by the C-span of (u, v, w) with the x-structure: key on (u, v, w) up to scalars
uniq = {}
for t in terms:
    uk, P, P1, a, b, u, v, w = t
    kv, cv = which_sym(v)
    kw, cw = which_sym(w)
    key = (uk, kv, complex(np.round(cv, 6)), kw, complex(np.round(cw, 6)))
    uniq.setdefault(key, t)
print("distinct (u, v, w) triples:", len(uniq))
for key in sorted(uniq, key=str):
    print("  ", key)
T = list(uniq.values())
hits = []
rng = np.random.default_rng(1)
for t1, t2 in itertools.combinations_with_replacement(T, 2):
    f1 = lambda x, t=t1: t[5] + x * t[6] + x * x * t[7]
    f2 = lambda x, t=t2: t[5] + x * t[6] + x * x * t[7]
    if cx_rank_test([f1, f2], lambda x: phi_pow(n, x), rng=rng):
        hits.append((t1[:5], t2[:5]))
print("pairs with Phi_5 in the C(x)-span:", len(hits))
for h in hits:
    print(h)
