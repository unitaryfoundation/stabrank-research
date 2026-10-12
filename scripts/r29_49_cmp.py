"""r29_49_cmp.py -- referee route 49: compare a chain level (6,6) with the product
(1/4) sum_{a,b} (-1)^{a e2(x) + b e2(y)} built from the formula in the same qubit order.
Usage: python3 r29_49_cmp.py LEVEL.pkl"""
import sys
import pickle
import numpy as np
from fractions import Fraction as Fr

d = pickle.load(open(sys.argv[1], 'rb'))
order, decs = d['order'], d['decs']
n = len(order)
x = np.arange(2 ** n)
wt = {'x': np.zeros(2 ** n, int), 'y': np.zeros(2 ** n, int)}
for j, lab in enumerate(order):
    wt[lab[0]] += (x >> j) & 1
e2 = {f: (wt[f] * (wt[f] - 1) // 2) % 2 for f in 'xy'}
prod = sorted(((2 * (a * e2['x'] + b * e2['y'])) % 4).astype(np.int8).tobytes()
              for a in (0, 1) for b in (0, 1))
print('order', order, 'decompositions', len(decs))
for c, p in decs:
    print('rays equal product:', sorted(r.tobytes() for r in p) == prod,
          ' coefficients:', [(str(a), str(b)) for a, b in c],
          ' all 1/4:', all(z == (Fr(1, 4), Fr(0)) for z in c))
