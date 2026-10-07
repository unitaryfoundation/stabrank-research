#!/usr/bin/env python3
"""Round 28 route 01: the two deep real M=6 pattern classes without an injective 3-projection, on F_2^n.
Class J (J-2I): P = {0} u {weight-4 vectors}: a realisation is five quadrics Z_1..Z_5 (level sets of
quadratic functions, constants allowed) with Z_j n Z_l = G for all j != l and union Z_j = F_2^n
(then q_j = 1 - 1_{Z_j}, cells G = F_0 and F_j = Z_j \\ G).
Class K: P = {0, e0+e1, e0+e2, e0+e3, e0+e4, 11110}: four quadrics U_1..U_4 with pairwise
intersection G and q_0 = 1_{(U_1 u ... u U_4) \\ G} quadratic (q_j = 1_{U_j}).
Enumeration: U_1 over AGL(n,2)-orbit representatives (a_max is invariant), U_2 over all quadratic
functions, U_3 and U_4 vectorised with mask tests, the last set determined; every hit is evaluated
exactly by sigma_and_amax.  Usage: python scripts/r28_01_realM6_special.py n [procs]
"""
import functools, itertools, multiprocessing, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import sigma_and_amax

n = int(sys.argv[1]); procs = int(sys.argv[2]) if len(sys.argv) > 2 else 1
N = 1 << n; FULL = (1 << N) - 1; t0 = time.time()
mons = [FULL] + [sum(((x >> j) & 1) << x for x in range(N)) for j in range(n)] + \
       [sum((((x >> j) & (x >> l)) & 1) << x for x in range(N)) for j in range(n) for l in range(j + 1, n)]
quads = sorted({functools.reduce(lambda u, w: u ^ w, (m for k, m in enumerate(mons) if (c >> k) & 1), 0) for c in range(1 << len(mons))})
qset = set(quads); Q = np.array(quads, dtype=np.int64)        # 1-sets of all quadratic functions (incl. constants)
b = lambda x, j: (x >> j) & 1
def tt(f): return sum(f(x) << x for x in range(N))
reps = [tt(lambda x: b(x, 0)), tt(lambda x: b(x, 0) & b(x, 1)), tt(lambda x: (b(x, 0) & b(x, 1)) ^ b(x, 2)),
        tt(lambda x: (b(x, 0) & b(x, 1)) ^ (b(x, 2) & b(x, 3)))]
if n >= 5: reps.append(tt(lambda x: (b(x, 0) & b(x, 1)) ^ (b(x, 2) & b(x, 3)) ^ b(x, 4)))
reps = [r for r in reps for r in (r, r ^ FULL)]                 # a level set and its complement
popc = np.array([bin(q).count("1") for q in quads])


def amax_of(fam):
    r = sigma_and_amax([np.array([2 * ((q >> x) & 1) for x in range(N)], dtype=np.int64) for q in fam])
    return r["amax"], tuple(r["exps"]), r["nsigma"]


def work(args):
    cls, U1 = args
    hist = {}
    for U2 in quads:
        G = U1 & U2
        if U2 == U1 or bin(G).count("1") < 1: continue
        ok3 = np.nonzero(((Q & U1) == G) & ((Q & U2) == G) & (Q != G))[0]
        for k3 in ok3:
            U3 = quads[k3]
            ok4 = np.nonzero(((Q & U1) == G) & ((Q & U2) == G) & ((Q & U3) == G) & (Q != G))[0]
            for k4 in ok4:
                U4 = quads[k4]
                if cls == "J":
                    U5 = G | (FULL & ~(U1 | U2 | U3 | U4))
                    if U5 in qset and (U5 & U1) == G and len({U1, U2, U3, U4, U5}) == 5:
                        fam = [0] + [FULL & ~Z for Z in (U1, U2, U3, U4, U5)]
                    else: continue
                else:
                    q0 = (U1 | U2 | U3 | U4) & ~G
                    if q0 in qset and len({q0, U1, U2, U3, U4}) == 5: fam = [0, q0, U1, U2, U3, U4]
                    else: continue
                # normalise: make every q vanish at 0 (multiply by a unit) so the family contains 1
                fam = [f ^ (FULL if (f & 1) else 0) for f in fam]
                if len(set(fam)) < 6: continue
                try:
                    key = (cls,) + amax_of(fam)
                except ValueError:
                    continue
                hist[key] = hist.get(key, 0) + 1
    return hist


if __name__ == "__main__":
    jobs = [(cls, U1) for cls in ("J", "K") for U1 in reps]
    hist = {}
    with multiprocessing.get_context("fork").Pool(procs) as pool:
        for h in pool.imap_unordered(work, jobs):
            for k, v in h.items(): hist[k] = hist.get(k, 0) + v
            print("   job done (%.0fs), running max a_max %s" % (time.time() - t0, max((k[1] for k in hist), default=None)), flush=True)
    for k in sorted(hist): print("   class %s a_max=%s exps=%s |Sigma|=%d : %d" % (k[0], k[1], list(k[2]), k[3], hist[k]))
    print("n=%d done %.0fs; max a_max %s" % (n, time.time() - t0, max((k[1] for k in hist), default=None)))
