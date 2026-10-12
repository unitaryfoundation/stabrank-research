"""r30_04_struct.py -- route 04: structure of the per-z parity tuple sets (sum_l x_l o_l = c mod 2).
For each tuple, label each o_l by the set of twists (mu, a, b) with o_l = mu X^a Z^b r_l, and
report the coarsest grouping of pieces sharing a twist (pieces 0..5 = u0, u'0, B_1, B_2, u'_1,
u'_2), whether |b| = |c(. + a)| holds for a common X-part, and the B_1 (phi = 1) admissibility.
Usage: python scripts/r30_04_struct.py SEED TRIAL NCLASS
"""
import sys
from collections import Counter
import numpy as np
sys.path.insert(0, 'scripts')
import r30_04_lib as Lb
import r30_04_vals as V
from r30_04_mixed import scale
from r30_04_fast import parity_set, bvals


def labels(S, opts):
    NP, M = S["NP"], S["M"]
    xs = np.arange(NP)
    lab = [dict() for _ in range(M)]
    for a in range(NP):
        for b in range(NP):
            sg = np.array([1 - 2 * Lb.pc(b & (x ^ a)) for x in range(NP)])
            for u, (ur, ui) in enumerate(Lb.MU):
                for l in range(M):
                    br, bi = sg * S["R"][l][xs ^ a], sg * S["I"][l][xs ^ a]
                    key = ((ur * br - ui * bi).astype(np.int8).tobytes(), (ur * bi + ui * br).astype(np.int8).tobytes())
                    lab[l].setdefault(key, set()).add((u, a, b))
    idx = [{j: lab[l][(opts[l][0][j].tobytes(), opts[l][1][j].tobytes())] for j in range(1, len(opts[l][0]))} for l in range(M)]
    return idx


def grouping(tup, idx):
    """greedy grouping (pieces in order); zero options listed as 'z<l>'."""
    groups, zeros = [], []
    for l in range(len(tup)):
        if tup[l] == 0:
            zeros.append("z%d" % l)
            continue
        lab = idx[l][tup[l]]
        for g in groups:
            if g[0] & lab:
                g[0] = g[0] & lab
                g[1].append(l)
                break
        else:
            groups.append([set(lab), [l]])
    return tuple(["".join(map(str, g[1])) for g in groups] + zeros)


if __name__ == '__main__':
    seed, trial, ncl = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    S = Lb.setup(Lb.chain(4, 1, seed, trial))
    opts = [Lb.options(S, l) for l in range(S["M"])]
    idx = labels(S, opts)
    D = V.dset("phi:0,0,0,0")
    seen = {}
    for cv in Lb.vectors(S, D):
        if Lb.depth(S, cv) < 3:
            continue
        x = Lb.coords(S, cv)
        key = tuple((u % 2, w % 2) for u, w in x)
        if key in seen:
            continue
        Dn, X = scale(x)
        cl = [cv[q] if q >= 0 else (0, 0) for q in S["atom"]]
        T = parity_set(S, opts, X, Dn, cl)
        re, im = bvals(X, Dn, opts, T)
        okB = [all(abs(int(re[i, p])) <= min(cl[p][0], 4 - cl[p][0]) for p in range(S["NP"])) for i in range(len(T))]
        pats = Counter(grouping(tuple(int(v) for v in t), idx) for t in T)
        seen[key] = 1
        print("c=%s x=%s tuples=%d B-admissible=%d" % ([z[0] for z in cv], [str(a) for a, _ in x], len(T), sum(okB)))
        for p, n in pats.most_common(6):
            print("   grouping %s: %d" % (p, n))
        if len(seen) >= ncl:
            break
