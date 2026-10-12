#!/usr/bin/env python3
"""Round 29 route 25: referee checks for round 26 route 01 (S0374, S0375, S0378).
uv run --with numpy python scripts/r29_25_r01.py
Own state enumeration (r29_25_lib); rank <= 2 decided by the projective collision test."""
import os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_25_lib import all_states, to_complex, rank2_groups  # noqa: E402

t0 = time.time()
S = {n: to_complex(all_states(n)) for n in (2, 3, 4)}
print("stabilizer rays n=2,3,4:", [len(S[n]) for n in (2, 3, 4)],
      "distinct:", [len({tuple(np.round(r, 6)) for r in S[n]}) for n in (2, 3, 4)], "(%.0fs)" % (time.time() - t0))
b = lambda x, j: x >> j & 1
w = 1 + 1j
# 2-qubit vectors, point x = x1 + 2 x2 (x1 = bit 0)
t1 = np.array([(1j ** b(x, 0) * (-1) ** b(x, 1) - 1) / w for x in range(4)])
h1 = np.array([1.0 if b(x, 0) ^ b(x, 1) else 0 for x in range(4)])
h2 = np.array([1.0 if b(x, 1) else 0 for x in range(4)])
h3 = np.array([(-1.0) ** b(x, 1) if b(x, 0) else 0 for x in range(4)])
print("t1 values (00,10,01,11):", np.round(t1, 12), " h1 = h2 + h3:", np.allclose(h1, h2 + h3),
      " t1 = (i-1)h2 + i h3:", np.allclose(t1, (1j - 1) * h2 + 1j * h3))
lhs = np.kron(t1, t1)
rhs = -(1 + 1j) * np.kron(h1, h1) + (1 - 1j) * np.kron(h2, h2) + 1j * np.kron(h3, h3)
print("S0375 identity t1 x t1 = -(1+i)h1h1 + (1-i)h2h2 + i h3h3:", np.allclose(lhs, rhs))
up = np.array([0.0 if x == 3 else 1.0 for x in range(4)])
par = np.array([(-1.0) ** (b(x, 0) * b(x, 1)) for x in range(4)])
d11 = np.array([1.0 if x == 3 else 0 for x in range(4)])
rhs_u = 0.5 * np.ones(16) + 0.5 * np.kron(par, par) - np.kron(d11, d11)
print("Cor 2.3 identity u' x u' = 1/2 + 1/2 (-1)^(x1x2+x3x4) - delta_1111:", np.allclose(np.kron(up, up), rhs_u))
u = np.array([1.0 if bin(y).count("1") <= 1 else 0 for y in range(8)])
odd5 = [x for x in range(32) if bin(x).count("1") % 2 == 1]
t2_5 = np.array([1.0 if bin(x).count("1") % 4 == 1 else 0 for x in odd5])  # coords x1..x4 = low bits
t2_5 = np.array([t2_5[[o & 15 for o in odd5].index(y)] for y in range(16)])
targets = [("t1", t1, 2), ("u'", up, 2), ("u", u, 3), ("t2 n0=5 on odd hyperplane", t2_5, 4),
           ("t1 (x) t1", lhs, 4), ("u' (x) u'", np.kron(up, up), 4)]
for name, t, n in targets:
    g, k = rank2_groups(t, S[n])
    print("%-28s rank-1: %s  optimal 2-dim spans: %d  rays per span: %s"
          % (name, len(k) > 0, len(g), sorted(len(x) for x in g)))
# S0378 restriction chain at the level of vectors
t2_4 = np.array([1.0 if bin(x).count("1") % 4 == 1 else 0 for x in range(16)])
t2_6 = np.array([1.0 if bin(x).count("1") % 4 == 1 else 0 for x in range(64)])
print("t2^(6) on {x5=x6=0} == t2^(4):", np.array_equal(t2_6[:16], t2_4))
odd4 = [x for x in range(16) if bin(x).count("1") % 2 == 1]
img = {x & 7: t2_4[x] for x in odd4}  # H -> F_2^3 drops the top bit; bijective on H
print("t2^(4) on odd H, coordinates (x1,x2,x3) == u:", len(img) == 8 and all(img[y] == u[y] for y in range(8)),
      " t2^(4) vanishes off H:", all(t2_4[x] == 0 for x in range(16) if x not in odd4))
print("u on {y_top=0} == u' (low two bits):", np.array_equal(u[:4], up))
print("done %.0fs" % (time.time() - t0))
