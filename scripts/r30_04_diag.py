"""r30_04_diag.py -- route 04 diagnostics on L = 1 chains: the deep vectors with edge-DP bound >= M
as atom patterns (alpha_1, h_1, n_1 | alpha_2, h_2, n_2 | gamma), their piece coordinates, and
the per-z relaxations R1 (b = sum x_l o_l integral, b = c mod 2, |b| <= 4) vs R2 (b in B_z(c)).
Usage: python scripts/r30_04_diag.py SEED TRIAL PHI NSHOW NR1
"""
import sys
from collections import Counter
import numpy as np
sys.path.insert(0, 'scripts')
import r30_04_lib as Lb
import r30_04_vals as V
import r30_04_zsearch as Z
from r30_04_mixed import scale

if __name__ == '__main__':
    seed, trial, spec, nshow, nr1 = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    phi = [int(c) for c in spec.split(":")[1].split(",")]
    D = V.dset(spec)
    cols = Lb.columns(phi, 2)
    S = Lb.setup(Lb.chain(4, 1, seed, trial))
    cs = S["cs"]
    sat = [[F] + [x for hn in lv for x in hn] for F, lv in cs["strands"]]
    order = sat[0] + sat[1] + [cs["nu"]]
    deep = []
    for cv in Lb.vectors(S, D):
        if Lb.depth(S, cv) >= 3 and Lb.dp_ub(S, cv) >= S["M"]:
            deep.append(cv)
    pat = Counter(tuple(sorted({cv[a] for a in range(S["K"])})) for cv in deep)
    print("deep vectors with UB >= M: %d; value sets: %s" % (len(deep), pat.most_common(8)))
    for cv in deep[:nshow]:
        x = Lb.coords(S, cv)
        print(" c=", [cv[a][0] if cv[a][1] == 0 else cv[a] for a in order], "x=", [str(a) if b == 0 else (str(a), str(b)) for a, b in x])
    opts = [Lb.options(S, l) for l in range(S["M"])]
    for cv in deep[:nr1]:
        Dn, X = scale(Lb.coords(S, cv))
        cl = [cv[q] if q >= 0 else (0, 0) for q in S["atom"]]
        cvec = (np.array([z[0] for z in cl]), np.array([z[1] for z in cl]))
        allowed = [{(Dn * u, Dn * w) for u in range(-4, 5) for w in range(-4, 5)
                    if (u - cl[p][0]) % 2 == 0 and (w - cl[p][1]) % 2 == 0} for p in range(S["NP"])]
        sols = Z.search_z(X, Dn, opts, cvec, allowed, (0, 1, 2), (3, 4, 5))
        viol = Counter()
        for s in sols:
            b = [(sum(int(X[l][0] * opts[l][0][s[l]][p] - X[l][1] * opts[l][1][s[l]][p]) for l in range(6)) // Dn,
                  sum(int(X[l][0] * opts[l][1][s[l]][p] + X[l][1] * opts[l][0][s[l]][p]) for l in range(6)) // Dn)
                 for p in range(S["NP"])]
            viol[sum(b[p] not in {col[1] for col in cols[cl[p]]} for p in range(S["NP"]))] += 1
        print(" R1 solutions %d; histogram of #points violating B_1: %s" % (len(sols), sorted(viol.items())[:6]), flush=True)
