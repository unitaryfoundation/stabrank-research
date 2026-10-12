"""r30_04_parcheck.py -- route 04: check r30_04_par.parity_fast against r30_04_fast.parity_set
(exact set equality of parity tuple sets) on the first NCL deep classes for a functional PHI.
Usage: python scripts/r30_04_parcheck.py SEED TRIAL PHI NCL
"""
import sys, time
import numpy as np
sys.path.insert(0, 'scripts')
import r30_04_lib as Lb
import r30_04_vals as V
import r30_04_par as P
from r30_04_mixed import scale
from r30_04_fast import parity_set

if __name__ == '__main__':
    seed, trial, spec, ncl = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
    S = Lb.setup(Lb.chain(4, 1, seed, trial))
    opts = [Lb.options(S, l) for l in range(S["M"])]
    t0 = time.time()
    perm = P.twist_perms(S, opts)
    print("twist perms %.0fs" % (time.time() - t0), flush=True)
    seen, cache = set(), {}
    for cv in Lb.vectors(S, V.dset(spec)):
        if Lb.depth(S, cv) < 3:
            continue
        x = Lb.coords(S, cv)
        key = tuple((u % 2, w % 2) for u, w in x)
        if key in seen:
            continue
        seen.add(key)
        Dn, X = scale(x)
        cl = [cv[q] if q >= 0 else (0, 0) for q in S["atom"]]
        t1 = time.time()
        A = parity_set(S, opts, X, Dn, cl)
        t2 = time.time()
        B, ng = P.parity_fast(S, opts, perm, X, Dn, cl, cache)
        t3 = time.time()
        sa = {tuple(int(v) for v in r) for r in A}
        sb = {tuple(int(v) for v in r) for r in B}
        print(" c=%s |old|=%d |fast|=%d equal=%s |G_c|=%d times %.1fs / %.1fs" %
              (cv, len(sa), len(sb), sa == sb, ng, t2 - t1, t3 - t2), flush=True)
        if len(seen) >= ncl:
            break
