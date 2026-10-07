#!/usr/bin/env python3
"""Round 28 route 02, part 2: a generalised quadric chain of multiplicity 3 whose level-1
protrusion w is NOT a stabilizer state (a sign flip on a single point of G_2), as a test of the
K <= 3 lattice lemma S0388 (does L_S(V) still catch up?).  Exact a_max via r26_04_amax.
Qubits: y1 y2 y3 y4 z (z = bit 4).  G_1 = {z=0}, q_1 = y1 y2 + y3 y4, Z_1 = {q_1 = 0} in G_1,
partition Z_1 = F1(4) + F2(2) + F3(2) + {pa} + {pb}; H = {y3 = 0}; G_2 = H x {z=1};
protrusions F1, F2 (translated by 0), pa -> (1,1,0,0), pb -> (1,1,0,1), F3 dead end.
Usage: python3 scripts/r28_02_genchain.py [q2variant]
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import sigma_and_amax

n = 5
N = 1 << n


def pt(y1, y2, y3, y4, z):
    return y1 | (y2 << 1) | (y3 << 2) | (y4 << 3) | (z << 4)


def bits(x):
    return [(x >> j) & 1 for j in range(5)]


def state(support, phase):
    s = np.full(N, -1, dtype=np.int64)
    for x in support:
        s[x] = phase(x) % 4
    return s


G1 = [x for x in range(N) if bits(x)[4] == 0]
def q1(x):
    y = bits(x); return (y[0] * y[1] + y[2] * y[3]) % 2
Z1 = [x for x in G1 if q1(x) == 0]
F1 = [x for x in G1 if bits(x)[0] == 0 and bits(x)[2] == 0]
F2 = [x for x in G1 if bits(x)[0] == 1 and bits(x)[1] == 0 and bits(x)[2] == 0]
F3 = [x for x in G1 if bits(x)[0] == 0 and bits(x)[2] == 1 and bits(x)[3] == 0]
pa, pb = pt(1, 0, 1, 0, 0), pt(1, 1, 1, 1, 0)
assert sorted(F1 + F2 + F3 + [pa, pb]) == sorted(Z1)
G2 = [x for x in range(N) if bits(x)[4] == 1 and bits(x)[2] == 0]
F1p = [x | 16 for x in F1]
F2p = [x | 16 for x in F2]
pap, pbp = pt(1, 1, 0, 0, 1), pt(1, 1, 0, 1, 1)
assert sorted(F1p + F2p + [pap, pbp]) == sorted(G2)

variant = int(sys.argv[1]) if len(sys.argv) > 1 else 0
def q2(x):
    y = bits(x)
    if variant == 0:
        return (y[0] * y[1]) % 2                 # q2(pb') = 1*1 = 1
    if variant == 1:
        return (y[0] * y[3] + y[1]) % 2          # q2(pb') = 1 + 1 = 0
    return (y[0] * y[1] + y[3]) % 2              # q2(pb') = 1 + 1 = 0

u1 = state(G1, lambda x: 0)
u1p = state(G1, lambda x: 2 * q1(x))
B1 = state(F1 + F1p, lambda x: 0)
B2 = state(F2 + F2p, lambda x: 0)
B3 = state(F3, lambda x: 0)
Ba = state([pa, pap], lambda x: 0)
Bb = state([pb, pbp], lambda x: 2 * bits(x)[4])     # sign -1 on the protruding point
u2p = state(G2, lambda x: 2 * q2(x))
states = [u1, u1p, B1, B2, B3, Ba, Bb, u2p]
mult = sum((s >= 0).astype(int) for s in states).max()
print("variant", variant, "M =", len(states), "multiplicity =", mult, "q2(pb') =", q2(pbp))
# the target t = 1/4 (u1 + u1p) - 1/2 (B1+B2+B3+Ba+Bb + u2p); check integrality
vals = {0: 1, 1: 1j, 2: -1, 3: -1j}
def cvec(s):
    return np.array([vals[int(k)] if k >= 0 else 0 for k in s])
t = 0.25 * (cvec(u1) + cvec(u1p)) - 0.5 * (cvec(B1) + cvec(B2) + cvec(B3) + cvec(Ba) + cvec(Bb) + cvec(u2p))
print("target integral:", np.allclose(t, np.round(t.real)) , "support size", int((np.abs(t) > 1e-9).sum()))
res = sigma_and_amax(states)
print({k: v for k, v in res.items() if k != "sigma"})
