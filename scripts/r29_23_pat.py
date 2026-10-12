#!/usr/bin/env python3
"""Round 29 route 23: print the cell patterns of the deep, block-unexcluded 0/1 vectors of a quarter
chain (r29_23_quarter.build).  For each recorded vector: e^min(V,t), and per level the sets
(support of t at that level) described by cell names: level-k cells are Z / N of each strand block
(k >= 1) and F1, F2, N0 at level 0.
Usage: uv run --with numpy python scripts/r29_23_pat.py m L strands seed trial [zero|rand]
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r29_23_quarter as q
import r29_16_zo as zo

m, L, strands, seed, trial = (int(a) for a in sys.argv[1:6])
zero = len(sys.argv) > 6 and sys.argv[6] == "zero"
rng = random.Random(seed)
for tr in range(trial + 1):
    ch = q.build(m, L, strands, rng, zero)
st = ch["states"]
rec = []
orig = zo.emin_list


def wrap(res, xs):
    out = orig(res, xs)
    rec.append((out[0], xs[0]))
    return out
zo.emin_list = wrap
rows = zo.analyse(st, m, "pattern run")
# cell names from the pieces: level-0 cells via (u'^0 value, which B^0 contains the point)
names = {}
N = len(st[0])
for p in range(N):
    k = p >> m
    sig = tuple(int(s[p]) for s in st)
    if all(v < 0 for v in sig):
        continue
    names[p] = (k, sig)
cls = {}
for p, (k, sig) in names.items():
    cls.setdefault((k, sig), []).append(p)
lab = {key: "L%d.c%d(|%d|)" % (key[0], i, len(v)) for i, (key, v) in enumerate(sorted(cls.items()))}
print("cells:", sorted(lab.values()))
for i, s in enumerate(st):
    cells = sorted({lab[names[p]] for p in np.nonzero(s >= 0)[0]})
    print("piece %d on cells %s" % (i, cells))
for e, x in rec:
    if rows is None:
        break
    ub = [r for r in rows if r[0] == e]
    if e is not None and e >= 2 * L + 2:
        cells = sorted({lab[names[p]] for p in x})
        print("deep 0/1 vector e=%d cells=%s" % (e, cells))
for r in rows:
    if r[1] is not None and r[1] >= len(st):
        print("not excluded: e=%d UB=%d |atoms|=%d" % r)
