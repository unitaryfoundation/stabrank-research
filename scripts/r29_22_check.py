"""r29_22_check.py -- closure of a list of 4-term decompositions of w_k (x) w_l under monomial
symmetries of the target: affine bit maps preserving each factor's support and diagonal
phases (-1)^{y_i y_j} inside one factor (equal to 1 on supp w_k for k <= 3 only, so phases are
used only when requested).  The slice lemma singles out the sliced qubit, so closure under
symmetries moving it is an independent consistency check of the case split A1/A2/A3.
Usage: python scripts/r29_22_check.py IN.pkl [--phases]
"""
import sys, pickle, itertools
import numpy as np
sys.path.insert(0, 'scripts')
from r29_22_lib import wvec, ray_norm, rkey


def apply(vec, perm, ph):
    out = np.zeros_like(vec)
    out[perm] = vec * ph
    return out


def gens_for(fac, phases):
    n = len(fac)
    N = 2 ** n
    xs = np.arange(N)
    gens = []
    for f in sorted(set(fac)):
        bits = [j for j in range(n) if fac[j] == f]
        for i, j in itertools.combinations(bits, 2):      # transpositions inside a factor
            perm = xs.copy()
            bi, bj = (xs >> i) & 1, (xs >> j) & 1
            perm = xs ^ ((bi ^ bj) << i) ^ ((bi ^ bj) << j)
            gens.append(("swap%d%d" % (i, j), perm, np.ones(N)))
        if phases:
            for i, j in itertools.combinations(bits, 2):
                ph = (-1.0) ** (((xs >> i) & 1) * ((xs >> j) & 1))
                gens.append(("Z%d%d" % (i, j), xs.copy(), ph))
    return gens


def key_of(rays):
    return frozenset(rkey(ray_norm(r)[0]) for r in rays)


if __name__ == '__main__':
    dat = pickle.load(open(sys.argv[1], 'rb'))
    decs, fac = dat['decs'], list(dat.get('fac', [0, 0, 1, 1, 1]))
    t = wvec(fac)
    keys = {key_of(d[0]) for d in decs}
    print("decompositions", len(decs), "fac", fac, flush=True)
    for name, perm, ph in gens_for(fac, '--phases' in sys.argv):
        tt = apply(t, perm, ph)
        if not np.array_equal(tt, t):
            print("  generator", name, "does not fix the target; skipped")
            continue
        img = {key_of([apply(r, perm, ph) for r in d[0]]) for d in decs}
        print("  generator %-8s closed: %s (missing %d)" % (name, img == keys, len(img - keys)), flush=True)
