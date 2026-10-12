"""r30_04_k3.py -- route 04, k ancillas with phi = (1,...,1): per-z step only.  For phi = 1 every
z != 0 has the same pointwise set B(c0) = {b = c0 mod 2, |b| <= min(c0, 2^k - c0)} (hyperplane
split 2^(k-1) / 2^(k-1)), so one tuple set Sol serves all z; Sol empty excludes every lift in V.
Values D = {0..2^k}; class parity tuples as in r30_04_fast.  Reports, per (depth, UB), the number
of vectors and how many have Sol nonempty, and lists the deep ones with UB >= M and Sol nonempty.
Usage: python scripts/r30_04_k3.py m L seed trial k mind ubmin [part nparts]
"""
import sys, time
import numpy as np
sys.path.insert(0, 'scripts')
import r30_04_lib as Lb
from r30_04_mixed import scale
from r30_04_fast import parity_set, bvals
import r30_04_k3comb as K3

if __name__ == '__main__':
    a = sys.argv[1:]
    m, L, seed, trial, k, mind, ubmin = map(int, a[:7])
    part, nparts = (int(a[7]), int(a[8])) if len(a) > 8 else (0, 1)
    docomb = len(a) > 9 and a[9] == "comb"
    S = Lb.setup(Lb.chain(m, L, seed, trial))
    NP, M = S["NP"], S["M"]
    opts = [Lb.options(S, l) for l in range(M)]
    K = 1 << k
    D = [(v, 0) for v in range(K + 1)]
    t0 = time.time()
    print("m=%d L=%d seed=%d trial=%d k=%d phi=1 part %d/%d" % (m, L, seed, trial, k, part, nparts), flush=True)
    classes, stats, shown = {}, {}, 0
    for cv in Lb.vectors(S, D):
        e = Lb.depth(S, cv)
        if e < mind:
            continue
        ub = Lb.dp_ub(S, cv)
        if ub < ubmin:
            continue
        x = Lb.coords(S, cv)
        key = tuple((u % 2, w % 2) for u, w in x)
        if hash(key) % nparts != part:
            continue
        Dn, X = scale(x)
        cl = [cv[q] if q >= 0 else (0, 0) for q in S["atom"]]
        if key not in classes:
            classes[key] = parity_set(S, opts, X, Dn, cl)
        T = classes[key]
        re, im = bvals(X, Dn, opts, T)
        c0 = np.array([z[0] for z in cl])
        lim = np.minimum(c0, K - c0)
        ok = np.all(im == 0, axis=1) & np.all(np.abs(re) <= lim[None, :], axis=1)
        nsol = int(ok.sum())
        st = stats.setdefault((e, ub), [0, 0, 0, 0])   # count, Sol nonempty, energy-feasible, lift
        st[0] += 1
        st[1] += nsol > 0
        if nsol:   # Parseval: sum_{z != 0} ||b_z||^2 = 2^k sum c - ||c||^2 (energy prefilter)
            E = (re[ok] ** 2).sum(axis=1)
            target = K * int(c0.sum()) - int((c0 ** 2).sum())
            if not ((K - 1) * E.min() <= target <= (K - 1) * E.max()):
                nsol = 0
        st[2] += nsol > 0
        if nsol and k == 3 and docomb:
            Sol = [tuple(int(i) for i in r) for r in T[ok]]
            found = K3.combine3(S, opts, c0, Sol, re[ok])
            st[3] += bool(found)
            if found:
                print(" k=3 LIFT depth=%d UB=%d c=%s |Sol|=%d" % (e, ub, [z[0] for z in cv], nsol), flush=True)
        if nsol and ub >= M and shown < 20:
            shown += 1
            print(" deep UB>=M with Sol nonempty: depth=%d UB=%d c=%s |Sol|=%d" % (e, ub, [z[0] for z in cv], nsol), flush=True)
        if sum(v[0] for v in stats.values()) % 20000 == 0:
            print(" ..%s classes=%d %.0fs" % (sorted(stats.items()), len(classes), time.time() - t0), flush=True)
    print("DONE k=%d classes=%d; (depth, UB) -> [count, Sol nonempty, energy-feasible, k=3 lift (if comb)]: %s; %.0fs" %
          (k, len(classes), sorted(stats.items()), time.time() - t0), flush=True)
