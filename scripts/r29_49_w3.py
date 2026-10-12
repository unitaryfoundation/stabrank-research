"""r29_49_w3.py -- referee route 49: the two 3-term decompositions of a = u' x u' from the
spans of S0583, as a mini base pickle (W only) for the class counts of r29_49_fam.py.
Usage: python r29_49_w3.py PREP.npz OUT.pkl"""
import sys
import pickle
import numpy as np
from r29_49_lib import ray_index, normalise
from r29_49_base import decomps3

prep = np.load(sys.argv[1])
rays, a = prep['rays'], prep['a']
idx = ray_index(rays)
x = np.arange(16)
q1, q2 = (x & 1) * ((x >> 1) & 1), ((x >> 2) & 1) * ((x >> 3) & 1)
vecs = {'one': np.zeros(16, int), 'q1': 2 * q1, 'q2': 2 * q2, 'q12': 2 * ((q1 + q2) % 2),
        'd': np.where(x == 15, 0, -1)}
ix = {k: idx[normalise(np.array([v], np.int8))[0].tobytes()] for k, v in vecs.items()}
dec = {}
for S in ((ix['one'], ix['q12'], ix['d']), (ix['q1'], ix['q2'], ix['d'])):
    for q, c in decomps3(S, rays, a):
        dec[q] = c
        print(q, [(str(u), str(v)) for u, v in c])
pickle.dump({'W': ([], dec), 'U': ([], {})}, open(sys.argv[2], 'wb'))
