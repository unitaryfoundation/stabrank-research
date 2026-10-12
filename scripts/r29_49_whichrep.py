"""r29_49_whichrep.py -- which orbit representative (and which of K processes) covers the
given ray indices.  Usage: python r29_49_whichrep.py PREP.npz K RAY ..."""
import sys
import numpy as np

p = np.load(sys.argv[1])
reps = list(p['reps'])
K = int(sys.argv[2])
for r in sys.argv[3:]:
    root = int(p['roots'][int(r)])
    if root in reps:
        i = reps.index(root)
        print('ray', r, 'orbit rep', root, 'rep index', i, 'process', i % K)
    else:
        print('ray', r, 'orbit rep', root, 'does not meet supp a')
