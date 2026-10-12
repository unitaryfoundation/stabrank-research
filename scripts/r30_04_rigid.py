"""r30_04_rigid.py -- route 04 rigidity test (Conjecture R of the route file).  For deep c in a
two-strand chain span V (L = 1), enumerate ALL tuples (o_l), o_l in {0} u {mu P r_l}, with
sum_l x_l(c) o_l integral (no value bound, no parity), and test whether each is a common twist
o_l = mu X^a Z^b r_l with one (mu, a, b) for every l.
Usage: python scripts/r30_04_rigid.py SEED TRIAL PHI MIND UBMIN NVEC [STEP]
"""
import sys, time
import numpy as np
sys.path.insert(0, 'scripts')
import r30_04_lib as Lb
import r30_04_vals as V
import r30_04_zsearch as Z
from r30_04_mixed import scale


def twist_tuples(S, opts):
    NP, M = S["NP"], S["M"]
    index = [{(opts[l][0][j].tobytes(), opts[l][1][j].tobytes()): j for j in range(len(opts[l][0]))} for l in range(M)]
    xs = np.arange(NP)
    out = set()
    for a in range(NP):
        for b in range(NP):
            sg = np.array([1 - 2 * Lb.pc(b & (x ^ a)) for x in range(NP)])
            for (ur, ui) in Lb.MU:
                tup = []
                for l in range(M):
                    br, bi = sg * S["R"][l][xs ^ a], sg * S["I"][l][xs ^ a]
                    vr, vi = (ur * br - ui * bi).astype(np.int8), (ur * bi + ui * br).astype(np.int8)
                    tup.append(index[l][(vr.tobytes(), vi.tobytes())])
                out.add(tuple(tup))
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    seed, trial, spec, mind, ubmin, nvec = int(a[0]), int(a[1]), a[2], int(a[3]), int(a[4]), int(a[5])
    step = int(a[6]) if len(a) > 6 else 1
    D = V.dset(spec)
    S = Lb.setup(Lb.chain(4, 1, seed, trial))
    opts = [Lb.options(S, l) for l in range(S["M"])]
    tw = twist_tuples(S, opts)
    print("seed %d trial %d: %d distinct common twists (as option tuples)" % (seed, trial, len(tw)), flush=True)
    t0, done, bad, k = time.time(), 0, 0, -1
    for cv in Lb.vectors(S, D):
        if Lb.depth(S, cv) < mind or Lb.dp_ub(S, cv) < ubmin:
            continue
        k += 1
        if k % step:
            continue
        Dn, X = scale(Lb.coords(S, cv))
        cl = [cv[q] if q >= 0 else (0, 0) for q in S["atom"]]
        cvec = (np.array([z[0] for z in cl]), np.array([z[1] for z in cl]))
        # Conjecture R (parity form): sum_l x_l o_l integral AND = c mod 2 (Lemma 0.2), no bound
        allowed = [{(Dn * u, Dn * w) for u in range(-14, 15) for w in range(-14, 15)
                    if (u - cl[p][0]) % 2 == 0 and (w - cl[p][1]) % 2 == 0} for p in range(S["NP"])]
        sols = Z.search_z(X, Dn, opts, cvec, allowed, (0, 1, 2), (3, 4, 5))
        ntw = sum(tuple(int(i) for i in s) in tw for s in sols)
        done += 1
        if ntw != len(sols):
            bad += 1
            ex = next(s for s in sols if tuple(int(i) for i in s) not in tw)
            print(" NON-TWIST: c=%s depth=%d sols=%d twists=%d example=%s" % (cv, Lb.depth(S, cv), len(sols), ntw, ex), flush=True)
        if done % 20 == 0 or done == 1:
            print(" ..%d vectors (last: integral solutions %d, all twists %s), %d with non-twists, %.0fs" %
                  (done, len(sols), ntw == len(sols), bad, time.time() - t0), flush=True)
        if done >= nvec:
            break
    print("DONE %d deep vectors tested, %d with non-twist integral solutions" % (done, bad), flush=True)
