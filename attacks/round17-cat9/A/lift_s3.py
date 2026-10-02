"""Lift the S_3^3 rank-10 cat_9 hit (mu_8-phased) through Lemma P to a termwise S_3^3 x 1 invariant 10-term cat_10 decomposition:
the positive control that the S_3^3 x 1 cat_10 runs (s3_cat10_r10.log) should have found."""
import sys, os, itertools, numpy as np
from common import *
from s3model import target
from lemmaP import lift, mu8_phase
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__))

def dicke3():
    D = np.zeros((4, 8))
    for x in range(8): D[bin(x).count('1'), x] = 1
    return D / np.sqrt([comb(3, w) for w in range(4)])[:, None]
def to_full(u):   # sym coords (64) -> 9 qubits
    D = dicke3(); return np.einsum('abc,ai,bj,ck->ijk', u.reshape(4, 4, 4), D, D, D).reshape(-1)

V = np.load(os.path.join(HERE, 'S3HIT_b3s0_r10.npy')); psi = target(3, 0)
c = np.linalg.lstsq(V.T, psi, rcond=None)[0]
vs = [to_full(ck * v) for ck, v in zip(c, V)]
cat9 = cat_full(9); sc = np.vdot(cat9, sum(vs)) / np.vdot(cat9, cat9)   # target was normalised
vs = [v / sc for v in vs]
print('sum = cat_9:', np.linalg.norm(sum(vs) - cat9), '; terms stabilizer & mu_8:', [mu8_phase(v)[:2] for v in vs].count((True, True)), '/ 10')
Ls = [lift(v, 9) for v in vs]
print('lifted: all stabilizer', all(is_stabilizer(l) for l in Ls), '; |sum - cat_10| =', np.linalg.norm(sum(Ls) - cat_full(10)))
# termwise invariance under S_3^3 x 1 on the 10 qubits: check transpositions (0 1), (1 2), (3 4), ... on each lifted term
def perm(v, p, n):
    return np.transpose(v.reshape([2] * n), p).reshape(-1)
inv = True
for L in Ls:
    for a in (0, 3, 6):
        for sw in [(a, a + 1), (a + 1, a + 2)]:
            p = list(range(10)); p[sw[0]], p[sw[1]] = p[sw[1]], p[sw[0]]
            inv &= np.allclose(perm(L, p, 10), L)
print('lifted terms termwise S_3^3 x 1 invariant:', inv)
np.save(os.path.join(HERE, 'lifted_S3_cat10_r10.npy'), np.array(Ls))
