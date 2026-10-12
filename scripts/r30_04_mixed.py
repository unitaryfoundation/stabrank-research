"""r30_04_mixed.py -- round 30 route 04 (S1546): complete search for lifts in V (route file
Lemma 0.1) of vectors c of a two-strand chain span V through a full-support 2-ancilla phi.
A lift = stabilizer states s'_l on n+2 qubits, slice 0 = r_l (piece), with columns of
t' = sum_l x_l(c) s'_l equal to W(0/1 column).  Step 1 per z (r30_04_zsearch), step 2 combine
(columns exact, every s'_l tested with r30_04_lib.is_stab), step 3 rebuild t~ = W^-1 t' and check.
Usage: python scripts/r30_04_mixed.py m L seed trial PHI mind maxc [every]
  PHI = phi:c0,c1,c2,c3 (phi(y) = i^c_y); mind = least depth searched; maxc = cap on vectors.
"""
import sys, time
from math import lcm
import numpy as np
sys.path.insert(0, 'scripts')
import r30_04_lib as Lb
import r30_04_zsearch as Z
import r30_04_vals as V


def scale(x):
    Dn = 1
    for a, b in x:
        Dn = lcm(Dn, a.denominator, b.denominator)
    return Dn, [(int(a * Dn), int(b * Dn)) for a, b in x]


def bvec(X, Dn, opts, sol):
    re = sum(X[l][0] * opts[l][0][sol[l]].astype(np.int64) - X[l][1] * opts[l][1][sol[l]] for l in range(len(X)))
    im = sum(X[l][0] * opts[l][1][sol[l]].astype(np.int64) + X[l][1] * opts[l][0][sol[l]] for l in range(len(X)))
    assert np.all(re % Dn == 0) and np.all(im % Dn == 0)
    return [(int(a) // Dn, int(b) // Dn) for a, b in zip(re, im)]


def combine(S, opts, X, Dn, cl, sols, cols, phi, cap=5):
    NP, M = S["NP"], S["M"]
    B = {z: [bvec(X, Dn, opts, s) for s in sols[z]] for z in (1, 2, 3)}
    pref = [{(col[1], col[2]) for col in cols[cl[p]]} for p in range(NP)]
    full = [set(cols[cl[p]]) for p in range(NP)]
    found = []
    for i1, b1 in enumerate(B[1]):
        for i2, b2 in enumerate(B[2]):
            if not all((b1[p], b2[p]) in pref[p] for p in range(NP)):
                continue
            for i3, b3 in enumerate(B[3]):
                if not all((cl[p], b1[p], b2[p], b3[p]) in full[p] for p in range(NP)):
                    continue
                trip = (sols[1][i1], sols[2][i2], sols[3][i3])
                if all(Lb.is_stab(np.concatenate([S["R"][l]] + [opts[l][0][t[l]] for t in trip]),
                                  np.concatenate([S["I"][l]] + [opts[l][1][t[l]] for t in trip]))
                       for l in range(M)):
                    found.append(trip)
                    if len(found) >= cap:
                        return found
    return found


def rebuild(S, cl, B3, phi):
    """t~(x,y) = (1/4) phi(y)^-1 sum_z (-1)^{z.y} b_z(x); returns 0/1 array or raises."""
    NP = S["NP"]
    t = np.zeros((NP, 4), dtype=int)
    for p in range(NP):
        bz = [cl[p]] + [B3[z][p] for z in range(3)]
        for y in range(4):
            sr = sum((1 - 2 * Lb.pc(z & y)) * bz[z][0] for z in range(4))
            si = sum((1 - 2 * Lb.pc(z & y)) * bz[z][1] for z in range(4))
            u = Lb.MU[phi[y]]
            vr, vi = (sr * u[0] + si * u[1]), (si * u[0] - sr * u[1])   # times conj(u)
            assert vi == 0 and vr in (0, 4), "not 0/1"
            t[p, y] = vr // 4
        got = sum(Lb.MU[phi[y]][0] * t[p, y] for y in range(4)), sum(Lb.MU[phi[y]][1] * t[p, y] for y in range(4))
        assert got == cl[p]
    return t


def main():
    a = sys.argv[1:]
    m, L, seed, trial = map(int, a[:4])
    spec, mind, maxc = a[4], int(a[5]), int(a[6])
    every = int(a[7]) if len(a) > 7 else 50
    ubmin = int(a[8]) if len(a) > 8 else 0          # search only c with DP upper bound >= ubmin
    part, nparts = (int(a[9]), int(a[10])) if len(a) > 10 else (0, 1)
    phi = [int(c) for c in spec.split(":")[1].split(",")]
    D = V.dset(spec)
    cols = Lb.columns(phi, 2)
    ch = Lb.chain(m, L, seed, trial)
    S = Lb.setup(ch)
    NP = S["NP"]
    opts = [Lb.options(S, l) for l in range(S["M"])]
    t0 = time.time()
    print("m=%d L=%d seed=%d trial=%d phi=%s |D|=%d n=%d M=%d" % (m, L, seed, trial, phi, len(D), S["n"], S["M"]), flush=True)
    stats, nc, shown, nseen = {}, 0, 0, 0
    for cv in Lb.vectors(S, D):
        e = Lb.depth(S, cv)
        if e < mind:
            continue
        ub = Lb.dp_ub(S, cv)
        if ub < ubmin:
            continue
        nseen += 1
        if (nseen - 1) % nparts != part:
            continue
        nc += 1
        if nc > maxc:
            break
        Dn, X = scale(Lb.coords(S, cv))
        cl = [cv[q] if q >= 0 else (0, 0) for q in S["atom"]]
        cvec = (np.array([z[0] for z in cl]), np.array([z[1] for z in cl]))
        sols = {}
        for z in (1, 2, 3):
            allowed = [{(Dn * u, Dn * w) for (u, w) in {col[z] for col in cols.get(cl[p], ())}} for p in range(NP)]
            sols[z] = Z.search_z(X, Dn, opts, cvec, allowed, (0, 1, 2), (3, 4, 5)) if all(allowed) else []
            if not sols[z]:
                break                     # one empty z already excludes every lift in V
        ns = tuple(len(sols.get(z, ())) for z in (1, 2, 3))
        found = combine(S, opts, X, Dn, cl, sols, cols, phi) if min(ns) > 0 else []
        st = stats.setdefault((e, ub), [0, 0, 0])
        st[0] += 1
        st[1] += min(ns) > 0
        st[2] += bool(found)
        if found:
            trip = found[0]
            B3 = [bvec(X, Dn, opts, s) for s in trip]
            t = rebuild(S, cl, B3, phi)
            if shown < 5:
                shown += 1
                print(" LIFT depth=%d UB=%d c(atoms)=%s per-z sols=%s lifts>=%d |t~|=%d slices %s" %
                      (e, ub, [z[0] if z[1] == 0 else z for z in cv], ns, len(found), t.sum(),
                       [int(t[:, y].sum()) for y in range(4)]), flush=True)
        elif e >= 3 and min(ns) > 0:
            print(" deep c with per-z solutions but no lift: depth=%d UB=%d c=%s sols=%s" % (e, ub, cv, ns), flush=True)
        if nc % every == 0:
            print(" ..%d vectors, %s, %.0fs" % (nc, sorted(stats.items()), time.time() - t0), flush=True)
    print("DONE part %d/%d vectors searched %d; (depth, UB) -> [count, all per-z steps nonempty, lift found]: %s; %.0fs" %
          (part, nparts, nc - (nc > maxc), sorted(stats.items()), time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
