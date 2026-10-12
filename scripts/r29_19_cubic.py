#!/usr/bin/env python3
"""Round 29 route 19: Example 3.4 (sign chain with about (M/3)^3 atoms), s = 2.

m = 8 base bits: y1 = bits 0,1; y2 = bits 2,3; y3 = bits 4,5; z1 = bit 6; z2 = bit 7; level = bits 8,9.
L = 2, p = 4. Prints M, dim V, the number of nonzero atoms and how many are flats.
Usage: uv run --with numpy python scripts/r29_19_cubic.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import make_state, atoms_of, bit
from r29_03_halving import is_flat

n = 10
lev = lambda x: (x >> 8) & 3
y = lambda x, b: (x >> (2 * (b - 1))) & 3
z1 = lambda x: bit(x, 6)
z2 = lambda x: bit(x, 7)
st = lambda sup, ph=lambda x: 0: make_state(n, sup, ph)
pieces = [st(lambda x: lev(x) == 0), st(lambda x: lev(x) == 0, lambda x: 2 * (z1(x) & z2(x)))]
rest = lambda x: z1(x) == 1 and z2(x) == 0
for v in range(4):   # F^0 cells, B^0 pieces on levels 0 and 1
    pieces.append(st(lambda x, v=v: lev(x) in (0, 1) and z1(x) == 0 and y(x, 1) == v))
pieces.append(st(lambda x: lev(x) in (0, 1) and rest(x)))
for w in range(4):   # T^1 cells, q = 0
    pieces.append(st(lambda x, w=w: lev(x) == 1 and z1(x) == 0 and y(x, 2) == w))
pieces.append(st(lambda x: lev(x) == 1 and rest(x)))
for u in range(4):   # F^1 cells, B^1 pieces on levels 1 and 2
    pieces.append(st(lambda x, u=u: lev(x) in (1, 2) and z1(x) == 0 and y(x, 3) == u))
pieces.append(st(lambda x: lev(x) in (1, 2) and rest(x)))
pieces.append(st(lambda x: lev(x) == 2 and z1(x) == 0))   # T^2 cells
pieces.append(st(lambda x: lev(x) == 2 and rest(x)))
atom, sig = atoms_of(pieces)
classes = {}
for x, a in enumerate(atom):
    if any(v >= 0 for v in sig[a]):
        classes.setdefault(a, []).append(x)
A = np.array([[0.0 if s[x] < 0 else (1.0 if s[x] == 0 else -1.0) for x in range(1 << n)]
              for s in pieces])  # all pieces are real here (codes 0 and 2 only)
print("M = %d, dim V = %d, nonzero atoms = %d, flat atoms = %d" % (
    len(pieces), np.linalg.matrix_rank(A), len(classes), sum(is_flat(p) for p in classes.values())))
