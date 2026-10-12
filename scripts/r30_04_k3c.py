"""r30_04_k3c.py -- route 04: exact 3-ancilla (phi = 1) lift search in V for given vectors c,
built from plane quotients (route file Lemma 5.1): every plane {0, z1, z2, z1+z2} of z-space must
carry a valid 2-ancilla lift with entries in {0,1,2}; P = all such ordered triples (exhaustive,
r30_04_comb with no cap).  Assemble tau_1..tau_7 with all 7 planes in P, then test every column
(t~ = W^-1 t' in {0,1}) and every 8-slice s'_l exactly.
Usage: python scripts/r30_04_k3c.py SEED TRIAL "c;c;..."   (c = 7 atom values, comma separated)
"""
import sys, time
import numpy as np
sys.path.insert(0, 'scripts')
import r30_04_lib as Lb
import r30_04_par as P
from r30_04_mixed import scale, bvec
from r30_04_comb import combine_fast
from r30_04_fast2 import per_vector, bvals
import r30_04_fast2 as F2

PL = [(1, 2, 3), (1, 4, 5), (2, 4, 6), (3, 4, 7), (1, 6, 7), (2, 5, 7), (3, 5, 6)]

if __name__ == '__main__':
    seed, trial = int(sys.argv[1]), int(sys.argv[2])
    targets = [[(int(v), 0) for v in s.split(",")] for s in sys.argv[3].split(";")]
    S = Lb.setup(Lb.chain(4, 1, seed, trial))
    NP, M = S["NP"], S["M"]
    opts = [Lb.options(S, l) for l in range(M)]
    perm = P.twist_perms(S, opts)
    cols2 = Lb.columns([0, 0, 0, 0], 2, 2)
    F2.REBUILD = False
    t0, cache = time.time(), {}
    for cv in targets:
        x = Lb.coords(S, cv)
        Dn, X = scale(x)
        cl = [cv[q] if q >= 0 else (0, 0) for q in S["atom"]]
        T, _ = P.parity_fast(S, opts, perm, X, Dn, cl, cache)
        ns, found, _ = per_vector(S, opts, cols2, [0, 0, 0, 0], cv, x, T)
        if not found:
            print("c=%s: no plane lift (sols %s)" % ([z[0] for z in cv], ns), flush=True)
            continue
        # the per-z set (identical for all z when phi = 1) and all plane triples
        re, im = bvals(X, Dn, opts, T)
        c0 = np.array([z[0] for z in cl])
        ok = np.all(im == 0, axis=1) & np.all(np.abs(re) <= np.minimum(c0, 8 - c0)[None, :], axis=1)
        Sz = [tuple(int(i) for i in r) for r in T[ok]]
        trip = combine_fast(S, opts, X, Dn, cl, {1: Sz, 2: Sz, 3: Sz}, cols2, cap=10 ** 9)
        idx = {s: i for i, s in enumerate(Sz)}
        Pset = {(idx[a], idx[b], idx[c]) for a, b, c in trip}
        print("c=%s: |Sol|=%d, plane triples %d (%.0fs)" % ([z[0] for z in cv], len(Sz), len(Pset), time.time() - t0), flush=True)
        B = [bvec(X, Dn, opts, s) for s in Sz]
        Bre = np.array([[v[0] for v in b] for b in B])
        third = {}
        for a, b, c in Pset:
            third.setdefault((a, b), set()).add(c)
        found3 = 0
        for (a, b), cs in third.items():
            for c in cs:
                for d in range(len(Sz)):
                    for e in third.get((a, d), set()):
                        for f in third.get((b, d), set()) & third.get((c, e), set()):
                            for g in third.get((c, d), set()) & third.get((a, f), set()) & third.get((b, e), set()):
                                tau = {1: a, 2: b, 3: c, 4: d, 5: e, 6: f, 7: g}
                                bz = [c0] + [Bre[tau[z]] for z in range(1, 8)]
                                t = [sum((1 - 2 * Lb.pc(z & y)) * bz[z] for z in range(8)) for y in range(8)]
                                if not all(np.all((v == 0) | (v == 8)) for v in t):
                                    continue
                                if all(Lb.is_stab(np.concatenate([S["R"][l]] + [opts[l][0][Sz[tau[z]][l]] for z in range(1, 8)]),
                                                  np.concatenate([S["I"][l]] + [opts[l][1][Sz[tau[z]][l]] for z in range(1, 8)]))
                                       for l in range(M)):
                                    found3 += 1
                                    print("  k=3 LIFT tau=%s" % tau, flush=True)
        print("c=%s: k=3 lifts in V found: %d (%.0fs)" % ([z[0] for z in cv], found3, time.time() - t0), flush=True)
