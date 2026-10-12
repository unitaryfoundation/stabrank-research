"""r30_19_phis.py -- route 19: (1) classes of full-support two-ancilla functionals under affine
relabelling, mu_4 scaling and conjugation; (2) depth/UB histogram of V cap D for the one-ancilla
value sets {0,+-1}, {0,1,2}, D_i, D_-i on the L = 1 chains (do deep vectors with UB >= 6 exist?)."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r30_19_lib as G
import r29_50_dp as dp
import r29_50_dec as dec

full = []
for codes in itertools.product(range(4), repeat=4):
    re = np.array([G.MU[c][0] for c in codes]); im = np.array([G.MU[c][1] for c in codes])
    if G.is_stab(re, im):
        full.append(codes)
maps = []
for A in itertools.product(range(2), repeat=4):
    a11, a12, a21, a22 = A
    if (a11 * a22 + a12 * a21) % 2 == 0:
        continue
    for t in range(4):
        def f(y, a11=a11, a12=a12, a21=a21, a22=a22, t=t):
            y0, y1 = y & 1, y >> 1
            return (((a11 * y0 + a12 * y1) % 2) | (((a21 * y0 + a22 * y1) % 2) << 1)) ^ t
        maps.append(f)
canon = lambda c: min(tuple(c[y] for y in range(4)) for y in [0])
orbits = {}
for c in full:
    imgs = set()
    for f in maps:
        for s in range(4):
            for conj in (False, True):
                d = [((-c[f(y)]) % 4 if conj else c[f(y)]) for y in range(4)]
                imgs.add(tuple((v + s) % 4 for v in d))
    orbits.setdefault(min(imgs), set()).update(imgs)
print("full-support stabilizer functionals on 2 qubits (mu_4 entries): %d; classes: %d" % (len(full), len(orbits)))
named = {"1": (0, 0, 0, 0), "(1,1,1,-1)": (0, 0, 0, 2), "(1,1,i,i)": (0, 0, 1, 1), "(1,1,i,-i)": (0, 0, 1, 3),
         "(1,1,-1,-1)": (0, 0, 2, 2), "(1,i,-1,-i)": (0, 1, 2, 3)}
for k, o in sorted(orbits.items()):
    print("  class rep %s size %d, route-04 names in it: %s" % (k, len(o), [n for n, v in named.items() if v in o]))
sets = {"{0,+-1}": [(0, 0), (1, 0), (-1, 0)], "{0,1,2}": [(0, 0), (1, 0), (2, 0)],
        "D_i": [(0, 0), (1, 0), (0, 1), (1, 1)], "D_-i": [(0, 0), (1, 0), (0, -1), (1, -1)]}
for trial in (1, 2, 3):
    C = G.chain(trial)
    for name, D in sets.items():
        cr, ci, sa = dp.enumerate_V(C["atoms"], C["L"], C["w"], D)
        e = dp.depths(cr, ci, C["rows"], C["Ninv"], C["den"])
        ub = dec.bounds(cr, ci, sa, C["L"])
        print("trial %d %s: |V cap D| %d, max UB %d, deep (e>=3) with UB>=6: %d" % (
            trial, name, len(e), ub.max(), int(((e >= 3) & (ub >= 6)).sum())), flush=True)
