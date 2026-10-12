"""r30_04_fast.py -- route 04: complete search for lifts in V (route file Lemma 0.1) of the deep
vectors of V cap D_phi^atoms, class-based.  By Lemma 0.2 every z-slice tuple satisfies
sum_l x_l o_l = c mod 2, a condition depending only on c mod 2 L_B; that tuple set is computed once
per class (r30_04_zsearch, |b| <= BOUND asserted), then filtered by B_z(c) for each c, combined
(columns exact, every s'_l through is_stab) and rebuilt (t~ = W^-1 t' checked 0/1, Phi t~ = c).
Usage: python scripts/r30_04_fast.py m L seed trial PHI mind ubmin [part nparts]
"""
import sys, time
import numpy as np
sys.path.insert(0, 'scripts')
import r30_04_lib as Lb
import r30_04_vals as V
import r30_04_zsearch as Z
from r30_04_mixed import scale, combine, bvec, rebuild

BOUND = 40


def parity_set(S, opts, X, Dn, cl):
    assert sum(abs(complex(a, b)) for a, b in X) / Dn < BOUND - 1, "|b| could exceed BOUND"
    cvec = (np.array([z[0] for z in cl]), np.array([z[1] for z in cl]))
    allowed = [{(Dn * u, Dn * w) for u in range(-BOUND, BOUND + 1) for w in range(-BOUND, BOUND + 1)
                if (u - cl[p][0]) % 2 == 0 and (w - cl[p][1]) % 2 == 0} for p in range(S["NP"])]
    sols = Z.search_z(X, Dn, opts, cvec, allowed, (0, 1, 2), (3, 4, 5))
    return np.array(sols, dtype=np.int64).reshape(-1, S["M"])


def bvals(X, Dn, opts, T):
    re = sum(X[l][0] * opts[l][0][T[:, l]].astype(np.int64) - X[l][1] * opts[l][1][T[:, l]] for l in range(len(X)))
    im = sum(X[l][0] * opts[l][1][T[:, l]].astype(np.int64) + X[l][1] * opts[l][0][T[:, l]] for l in range(len(X)))
    assert np.all(re % Dn == 0) and np.all(im % Dn == 0)
    re, im = re // Dn, im // Dn
    assert np.abs(re).max(initial=0) < BOUND and np.abs(im).max(initial=0) < BOUND, "BOUND too small"
    return re, im


def const_modulus(cv):
    mods = {z[0] ** 2 + z[1] ** 2 for z in cv if z != (0, 0)}
    return len(mods) == 1


def main():
    a = sys.argv[1:]
    m, L, seed, trial = map(int, a[:4])
    spec, mind, ubmin = a[4], int(a[5]), int(a[6])
    part, nparts = (int(a[7]), int(a[8])) if len(a) > 8 else (0, 1)
    phi = [int(c) for c in spec.split(":")[1].split(",")]
    D, cols = V.dset(spec), Lb.columns(phi, 2)
    S = Lb.setup(Lb.chain(m, L, seed, trial))
    NP, M = S["NP"], S["M"]
    opts = [Lb.options(S, l) for l in range(M)]
    t0 = time.time()
    print("m=%d L=%d seed=%d trial=%d phi=%s |D|=%d n=%d M=%d part %d/%d" % (m, L, seed, trial, phi, len(D), S["n"], M, part, nparts), flush=True)
    W = 2 * BOUND + 1
    classes, stats, nseen, shown = {}, {}, 0, 0
    for cv in Lb.vectors(S, D):
        e = Lb.depth(S, cv)
        if e < mind:
            continue
        ub = Lb.dp_ub(S, cv)
        if ub < ubmin:
            continue
        x = Lb.coords(S, cv)
        key = tuple((u % 2, w % 2) for u, w in x)
        rots = [key]
        for _ in range(3):                      # c -> i c keeps the parity tuple set (2Z[i] is i-stable)
            rots.append(tuple(((-w) % 2, u) for u, w in rots[-1]))
        key = min(rots)
        if hash(key) % nparts != part:          # partition by class (deterministic hash of Fractions)
            continue
        Dn, X = scale(x)
        cl = [cv[q] if q >= 0 else (0, 0) for q in S["atom"]]
        if key not in classes:
            classes[key] = parity_set(S, opts, X, Dn, cl)
            print(" class %d: %d parity tuples (%.0fs)" % (len(classes), len(classes[key]), time.time() - t0), flush=True)
        T = classes[key]
        re, im = bvals(X, Dn, opts, T) if len(T) else (np.zeros((0, NP), int), np.zeros((0, NP), int))
        code = (re + BOUND) * W + (im + BOUND)
        sols = {}
        for z in (1, 2, 3):
            tab = np.zeros((NP, W * W), dtype=bool)
            for p in range(NP):
                for col in cols.get(cl[p], ()):
                    tab[p, (col[z][0] + BOUND) * W + col[z][1] + BOUND] = True
            ok = tab[np.arange(NP)[None, :], code].all(axis=1) if len(T) else np.zeros(0, bool)
            sols[z] = [tuple(int(i) for i in r) for r in T[ok]]
            if not sols[z]:
                break
        ns = tuple(len(sols.get(z, ())) for z in (1, 2, 3))
        found = combine(S, opts, X, Dn, cl, sols, cols, phi) if min(ns) > 0 else []
        st = stats.setdefault((e, ub), [0, 0, 0, 0])
        st[0] += 1
        st[1] += min(ns) > 0
        st[2] += bool(found)
        if found:
            t = rebuild(S, cl, [bvec(X, Dn, opts, s) for s in found[0]], phi)
            st[3] += const_modulus(cv)
            if shown < 6 or ub >= M:
                shown += 1
                print(" LIFT depth=%d UB=%d%s c=%s sols=%s const-modulus=%s slices %s" % (
                    e, ub, "  <== CANDIDATE (UB >= M)" if ub >= M else "", cv, ns, const_modulus(cv),
                    [int(t[:, y].sum()) for y in range(4)]), flush=True)
    print("DONE %d vectors, %d classes; (depth, UB) -> [count, per-z all nonempty, lift found, lifted c of constant modulus]: %s; %.0fs"
          % (sum(v[0] for v in stats.values()), len(classes), sorted(stats.items()), time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
