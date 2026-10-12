"""r30_04_count.py -- route 04: number of deep vectors and of classes c mod 2 L_B (the unit of work
of r30_04_fast.py) in V cap D_phi^atoms, overall and among those with edge-DP bound >= ubmin;
also the classes up to the symmetry c -> i c (the parity tuple set is invariant under it).
Usage: python scripts/r30_04_count.py m L seed trial PHI ubmin
"""
import sys
import numpy as np
sys.path.insert(0, 'scripts')
import r30_04_lib as Lb
import r30_04_vals as V

if __name__ == '__main__':
    a = sys.argv[1:]
    m, L, seed, trial = map(int, a[:4])
    spec, ubmin = a[4], int(a[5])
    S = Lb.setup(Lb.chain(m, L, seed, trial))
    N, den = S["N"], S["den"]
    D = V.dset(spec)
    keys, keys_ub, nd, nub = set(), set(), 0, 0
    for cv in Lb.vectors(S, D):
        if Lb.depth(S, cv) < 3:
            continue
        nd += 1
        re = N @ np.array([z[0] for z in cv], dtype=np.int64)
        im = N @ np.array([z[1] for z in cv], dtype=np.int64)
        key = tuple(int(v) % (2 * den) for v in re) + tuple(int(v) % (2 * den) for v in im)
        keys.add(key)
        if Lb.dp_ub(S, cv) >= ubmin:
            nub += 1
            keys_ub.add(key)

    def rot(k):  # multiply by i: (re, im) -> (-im, re)
        h = len(k) // 2
        return tuple((-v) % (2 * den) for v in k[h:]) + k[:h]
    orb = set()
    for k in keys_ub:
        orb.add(min(k, rot(k), rot(rot(k)), rot(rot(rot(k)))))
    print("phi=%s deep vectors %d, classes %d; with UB >= %d: %d vectors, %d classes, %d up to c -> i c"
          % (spec, nd, len(keys), ubmin, nub, len(keys_ub), len(orb)), flush=True)
