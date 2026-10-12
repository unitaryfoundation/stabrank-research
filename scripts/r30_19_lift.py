"""r30_19_lift.py -- route 19 (referee of route 04): independent complete search for two-ancilla
lifts in V (S1680) of deep vectors of the L = 1 chain spans, with entries in {0..emax}.
Usage: python scripts/r30_19_lift.py trial phi(c0,c1,c2,c3) emax mind ubmin [part nparts]"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r29_50_dp as dp
import r29_50_dec as dec
import r30_19_lib as G
import r30_19_mitm as T_


def main():
    a = sys.argv[1:]
    trial, phi, emax, mind, ubmin = int(a[0]), [int(c) for c in a[1].split(",")], int(a[2]), int(a[3]), int(a[4])
    part, nparts = (int(a[5]), int(a[6])) if len(a) > 6 else (0, 1)
    C = G.chain(trial)
    cols = T_.columns(phi, 2, emax)
    D = sorted(cols)
    cr, ci, sa = dp.enumerate_V(C["atoms"], C["L"], C["w"], D)
    e = dp.depths(cr, ci, C["rows"], C["Ninv"], C["den"])
    ub = dec.bounds(cr, ci, sa, C["L"])
    sel = np.nonzero((e >= mind) & (ub >= ubmin))[0]
    t0 = time.time()
    print("trial %d phi %s emax %d: |V cap D|=%d, selected %d (depth>=%d, UB>=%d), den %d" % (
        trial, phi, emax, len(e), len(sel), mind, ubmin, len(sel) and C["den"]), flush=True)
    O = [G.options(C, l) for l in range(C["M"])]
    assert all(len(o[0]) == 129 for o in O)
    tw = T_.twist_tuples(C, O)
    den, mod = C["den"], 2 * C["den"]
    groups = {}
    for v in sel:
        Xr, Xi = G.scaled_coords(C, cr[v], ci[v])
        keys = [(tuple(Xr % mod), tuple(Xi % mod))]
        for _ in range(3):
            kr, ki = keys[-1]
            keys.append((tuple((-np.array(ki)) % mod), kr))
        k = min(keys)
        if hash(k) % nparts == part:
            groups.setdefault(k, []).append((v, Xr, Xi))
    stats, ncls = {}, 0
    tsizes = {}
    OFF, Wd = 64, 129
    for k, vs in sorted(groups.items()):
        v0, Xr, Xi = vs[0]
        pr, pi = G.point_vec(C, cr[v0], ci[v0])
        T = np.array(T_.parity_set(T_.prods(O, Xr, Xi), den, pr, pi), dtype=np.int64).reshape(-1, C["M"])
        ntw = sum(tuple(r) in tw for r in T.tolist())
        nz = int((T == 0).any(axis=1).sum()) if len(T) else 0
        tsizes[(len(T), ntw, nz)] = tsizes.get((len(T), ntw, nz), 0) + 1
        ncls += 1
        for v, Xr, Xi in vs:
            pr, pi = G.point_vec(C, cr[v], ci[v])
            br, bi = T_.bvals(T_.prods(O, Xr, Xi), den, T) if len(T) else (np.zeros((0, C["NP"]), int),) * 2
            sols = {}
            for z in (1, 2, 3):
                tab = np.zeros((C["NP"], Wd * Wd), dtype=bool)
                for p in range(C["NP"]):
                    for col in cols[(int(pr[p]), int(pi[p]))]:
                        tab[p, (col[z][0] + OFF) * Wd + col[z][1] + OFF] = True
                code = (np.clip(br, -OFF, OFF) + OFF) * Wd + np.clip(bi, -OFF, OFF) + OFF
                ok = tab[np.arange(C["NP"])[None, :], code].all(axis=1)
                sols[z] = np.nonzero(ok)[0]
            ns = [len(sols[z]) for z in (1, 2, 3)]
            found = combine(C, O, T, br, bi, pr, pi, sols, cols, phi, emax) if min(ns) else []
            st = stats.setdefault((int(e[v]), int(ub[v])), [0, 0, 0])
            st[0] += 1; st[1] += min(ns) > 0; st[2] += bool(found)
            if found and (ub[v] >= C["M"] or st[2] <= 2):
                print(" LIFT depth %d UB %d%s c=%s per-z %s slices %s" % (e[v], ub[v], " <== UB>=M" if ub[v] >= C["M"] else "",
                      list(zip(cr[v].tolist(), ci[v].tolist())), ns, found[0]), flush=True)
        if ncls % 20 == 0:
            print(" ..%d classes %.0fs %s" % (ncls, time.time() - t0, sorted(stats.items())), flush=True)
    print("class (|T|, #common twists, #with a zero option) histogram:", sorted(tsizes.items()))
    print("DONE %d classes; (depth, UB) -> [count, all z nonempty, lift in V]: %s; %.0fs" % (
        ncls, sorted(stats.items()), time.time() - t0), flush=True)


from r30_19_comb import combine

if __name__ == "__main__":
    main()
