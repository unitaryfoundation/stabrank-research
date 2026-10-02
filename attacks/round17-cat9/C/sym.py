r"""Clifford symmetry U=(SX)^{\otimes 10} of the model: commutes with every qubit permutation, preserves Even,
(U psi)(y) = i^{|y|} psi(complement y), U tgt = i*tgt (tgt(y)=i^{|y|/2} on Even).
Checks: U maps the dictionary onto itself (up to phases), and permutes the six classes (expected +X<->-X, +Z<->-Z, +-Y' fixed).
Then maps the rs hits (class indices) of class q to class U(q) and writes them as a CAND file.
usage: sym.py G [q hits.log out.log]"""
import sys, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from export import load
from ranksearch import verify
g = sys.argv[1]; S, meta, orbs, tgt, QS, cls = load(g); d = len(orbs)
oid = {x: i for i, o in enumerate(orbs) for x in o}
rep = np.array([o[0] for o in orbs]); w = np.array([bin(x).count('1') for x in rep])
U = np.zeros((d, d), complex)
for i, y in enumerate(rep): U[i, oid[y ^ 1023]] = 1j ** w[i]
# well-defined on orbits: check on all members
for o in orbs:
    for y in o: assert oid[y ^ 1023] == oid[o[0] ^ 1023]
assert np.allclose(U @ tgt, 1j * tgt), 'target not fixed'
def key(v):
    nz = np.flatnonzero(np.abs(v) > 1e-9); return (np.round(v / v[nz[0]], 6) + (0.0 + 0.0j)).tobytes()
DK = {key(v): i for i, v in enumerate(S)}
perm = np.array([DK[key(U @ s)] for s in S])
assert len(set(perm.tolist())) == len(S)
print(g, 'U maps the dictionary bijectively onto itself; U tgt = i tgt')
cmap = {}
for nm, ii in cls.items():
    imgs = set()
    for j in perm[ii]:
        imgs |= {m for m, jj in cls.items() if j in set(jj.tolist())}
    assert len(imgs) == 1; cmap[nm] = imgs.pop()
print(' class map:', cmap)
if len(sys.argv) > 2:
    q, hl, out = sys.argv[2:5]; q2 = cmap[q]; pos = {int(j): t for t, j in enumerate(cls[q2])}
    P2 = (np.eye(d) + QS[q2]) / 2; psi2 = P2 @ tgt
    with open(out, 'w') as f:
        for l in open(hl):
            if not l.startswith('CAND'): continue
            dec = [int(cls[q][int(t)]) for t in l.split()[1:]]; im = [int(perm[j]) for j in dec]
            ok, c = verify(psi2, S, im); assert ok
            f.write('CAND ' + ' '.join(str(pos[j]) for j in sorted(im, key=lambda j: pos[j])) + '\n')
            print(f' {q} dec {dec} -> {q2} dec {sorted(im)} verified {ok}')
