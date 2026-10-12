"""r30_18_pre.py -- precompute complete optimal lists for every AGL(n,2)-class of nonzero 0/1
targets on n = 3, 4 qubits (r30_18_base.base_list), in parallel; writes the BASE pickle used by
r30_18_eng.  Usage: python scripts/r30_18_pre.py NPROC
Also cross-checks S0589: 32 classes on 4 qubits, 11 of rank 3 (sizes 5,7,7,8,9,9,10,11,11,12,13).
"""
import sys, os, time, pickle
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_18_lib import agl, canon                     # noqa: E402
from r30_18_base import base_list                     # noqa: E402
import r30_18_eng as E                                # noqa: E402


def classes(n):
    P = agl(n)
    N = 1 << n
    seen = np.zeros(1 << N, bool)
    seen[0] = True
    reps = []
    for mask in range(1 << N):
        if seen[mask]:
            continue
        v = np.array([(mask >> x) & 1 for x in range(N)])
        imgs = np.zeros(len(P), np.int64)
        for x in range(N):
            if v[x]:
                imgs |= (1 << P[:, x])
        seen[imgs] = True
        reps.append(v)
    return reps


def work(arg):
    n, v = arg
    t = v.astype(np.complex128)
    ck, p = canon(t, n)
    from r30_18_lib import act
    c = act(p, t)
    t0 = time.time()
    r, decs = base_list(c, n)
    return n, ck, int(v.sum()), r, decs, time.time() - t0


if __name__ == "__main__":
    nproc = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    jobs = [(n, v) for n in (3, 4) for v in classes(n)]
    print("classes: n=3 %d, n=4 %d" % (sum(1 for j in jobs if j[0] == 3),
                                       sum(1 for j in jobs if j[0] == 4)), flush=True)
    jobs = [j for j in jobs if (j[0], canon(j[1].astype(np.complex128), j[0])[0]) not in E.BASE]
    with Pool(nproc) as pool:
        for n, ck, size, r, decs, dt in pool.imap_unordered(work, jobs):
            E.BASE[(n, ck)] = (r, decs)
            E.save_base()
            print("n=%d |S|=%2d chi=%d decs=%d (%.0fs)" % (n, size, r, len(decs), dt), flush=True)
    print("done; BASE has %d classes" % len(E.BASE), flush=True)
