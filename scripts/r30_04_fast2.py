"""r30_04_fast2.py -- route 04: r30_04_fast.py with the exact fast parity sets of r30_04_par.py
(G_c-orbit reduction, cached group-B table; validated by r30_04_parcheck.py).  Collects the deep
vectors with edge-DP bound >= ubmin, groups them by class c mod 2 L_B, processes the classes in
order of the group-B key; per vector: B_z filter, combination, rebuild (as in r30_04_fast.py).
Usage: python scripts/r30_04_fast2.py m L seed trial PHI mind ubmin [part nparts]
"""
import sys, time
import numpy as np
sys.path.insert(0, 'scripts')
import r30_04_lib as Lb
import r30_04_vals as V
import r30_04_par as P
from r30_04_mixed import scale, bvec, rebuild, combine
from r30_04_fast import bvals, const_modulus, BOUND


def per_vector(S, opts, cols, phi, cv, x, T):
    NP, W = S["NP"], 2 * BOUND + 1
    Dn, X = scale(x)
    cl = [cv[q] if q >= 0 else (0, 0) for q in S["atom"]]
    re, im = bvals(X, Dn, opts, T)
    code = (re + BOUND) * W + (im + BOUND)
    sols = {}
    for z in (1, 2, 3):
        tab = np.zeros((NP, W * W), dtype=bool)
        for p in range(NP):
            for col in cols.get(cl[p], ()):
                tab[p, (col[z][0] + BOUND) * W + col[z][1] + BOUND] = True
        ok = tab[np.arange(NP)[None, :], code].all(axis=1)
        sols[z] = [tuple(int(i) for i in r) for r in T[ok]]
        if not sols[z]:
            break
    ns = tuple(len(sols.get(z, ())) for z in (1, 2, 3))
    found = combine(S, opts, X, Dn, cl, sols, cols, phi) if min(ns) > 0 else []
    if found and REBUILD:
        t = rebuild(S, cl, [bvec(X, Dn, opts, s) for s in found[0]], phi)
    else:
        t = np.zeros((NP, 4), dtype=int) if found else None
    return ns, found, t


REBUILD = True


def main():
    a = sys.argv[1:]
    m, L, seed, trial = map(int, a[:4])
    spec, mind, ubmin = a[4], int(a[5]), int(a[6])
    part, nparts = (int(a[7]), int(a[8])) if len(a) > 8 else (0, 1)
    emax = int(a[9]) if len(a) > 9 else 1    # entries of the lift in {0..emax} (Section 5)
    phi = [int(c) for c in spec.split(":")[1].split(",")]
    cols = Lb.columns(phi, 2, emax)
    global REBUILD
    REBUILD = emax == 1
    S = Lb.setup(Lb.chain(m, L, seed, trial))
    M = S["M"]
    opts = [Lb.options(S, l) for l in range(M)]
    t0 = time.time()
    perm = P.twist_perms(S, opts)
    groups = {}
    for cv in Lb.vectors(S, sorted(cols)):
        e = Lb.depth(S, cv)
        if e < mind:
            continue
        ub = Lb.dp_ub(S, cv)
        if ub < ubmin:
            continue
        x = Lb.coords(S, cv)
        key = tuple((u % 2, w % 2) for u, w in x)
        rots = [key]
        for _ in range(3):         # the parity tuple set of i c equals that of c (2Z[i] is i-stable)
            rots.append(tuple(((-w) % 2, u) for u, w in rots[-1]))
        key = min(rots)
        if hash(key) % nparts == part:
            groups.setdefault(key, []).append((cv, x, e, ub))
    print("m=%d L=%d seed=%d trial=%d phi=%s part %d/%d: %d vectors, %d classes (%.0fs)" % (
        m, L, seed, trial, phi, part, nparts, sum(map(len, groups.values())), len(groups), time.time() - t0), flush=True)
    def bkey(k):      # the group-B cache key of the representative actually used (r30_04_par)
        x = groups[k][0][1]
        return (scale(x)[0],) + tuple((u % 2, w % 2) for u, w in x[3:]), k
    order = sorted(groups, key=bkey)
    print(" distinct group-B keys: %d" % len({bkey(k)[0] for k in order}), flush=True)
    cache, stats, shown = {}, {}, 0
    for ic, key in enumerate(order):
        cv0, x0 = groups[key][0][:2]
        Dn, X = scale(x0)
        T, ng = P.parity_fast(S, opts, perm, X, Dn, [cv0[q] if q >= 0 else (0, 0) for q in S["atom"]], cache)
        for cv, x, e, ub in groups[key]:
            ns, found, t = per_vector(S, opts, cols, phi, cv, x, T)
            st = stats.setdefault((e, ub), [0, 0, 0, 0])
            st[0] += 1
            st[1] += min(ns) > 0
            st[2] += bool(found)
            st[3] += bool(found) and const_modulus(cv)
            if found and (shown < 6 or ub >= M):
                shown += 1
                print(" LIFT depth=%d UB=%d%s c=%s sols=%s slices %s" % (e, ub, "  <== CANDIDATE" if ub >= M else "",
                      cv, ns, [int(t[:, y].sum()) for y in range(4)]), flush=True)
        if ic % 200 == 0:
            print(" ..class %d/%d |T|=%d |G_c|=%d %s %.0fs" % (ic, len(order), len(T), ng, sorted(stats.items()), time.time() - t0), flush=True)
    print("DONE %d vectors, %d classes; (depth, UB) -> [count, per-z all nonempty, lift found, lifted c of constant modulus]: %s; %.0fs"
          % (sum(v[0] for v in stats.values()), len(order), sorted(stats.items()), time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
