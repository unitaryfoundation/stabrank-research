"""r30_19_mitm.py -- route 19: parity tuple sets by plain meet in the middle, common twists,
columns W(beta), per-z filter.  Everything scaled by den (X = den x)."""
import itertools
import numpy as np
from r30_19_lib import MU, par


def prods(O, Xr, Xi):
    """P[l] = X_l * O_l as (re, im) int64 arrays (n_opt, NP)."""
    return [(Xr[l] * O[l][0] - Xi[l] * O[l][1], Xr[l] * O[l][1] + Xi[l] * O[l][0]) for l in range(len(O))]


def _hash(re, im, mod, wts):
    return (((re % mod) * mod + (im % mod)).astype(np.uint64) * wts[None, :]).sum(axis=1)


def parity_set(Pr, den, cpr, cpi):
    """all (j_0..j_5) with sum_l X_l o_l = den c (mod 2 den), exactly."""
    mod, NP = 2 * den, len(cpr)
    wts = np.random.default_rng(2026).integers(1, 2 ** 62, size=NP).astype(np.uint64)
    no = [len(p[0]) for p in Pr]
    pair = lambda a, b: ((Pr[a][0][:, None, :] + Pr[b][0][None, :, :]).reshape(-1, NP),
                         (Pr[a][1][:, None, :] + Pr[b][1][None, :, :]).reshape(-1, NP))
    R45r, R45i = pair(4, 5)
    hR = np.concatenate([_hash(-(Pr[3][0][j] + R45r), -(Pr[3][1][j] + R45i), mod, wts) for j in range(no[3])])
    order = np.argsort(hR, kind="stable")
    hRs = hR[order]
    L12r, L12i = pair(1, 2)
    out = []
    for j0 in range(no[0]):
        ar = Pr[0][0][j0] + L12r - den * cpr
        ai = Pr[0][1][j0] + L12i - den * cpi
        hL = _hash(ar, ai, mod, wts)
        lo, hi = np.searchsorted(hRs, hL, "left"), np.searchsorted(hRs, hL, "right")
        for i in np.nonzero(hi > lo)[0]:
            for q in order[lo[i]:hi[i]]:
                j3, r45 = divmod(int(q), no[4] * no[5])
                br, bi = Pr[3][0][j3] + R45r[r45], Pr[3][1][j3] + R45i[r45]
                if ((ar[i] + br) % mod == 0).all() and ((ai[i] + bi) % mod == 0).all():
                    j1, j2 = divmod(int(i), no[2])
                    j4, j5 = divmod(r45, no[5])
                    out.append((j0, j1, j2, j3, j4, j5))
    return out


def twist_tuples(C, O):
    """set of common-twist tuples (index of mu (-1)^{b.x} r_l(x+a) in O[l]) over all (mu, a, b)."""
    NP, M = C["NP"], C["M"]
    idx = [{(O[l][0][j].tobytes(), O[l][1][j].tobytes()): j for j in range(len(O[l][0]))} for l in range(M)]
    out = set()
    for a in range(NP):
        for b in range(NP):
            sg = np.array([1 - 2 * par(b & x) for x in range(NP)])
            for mr, mi in MU:
                t = []
                for l in range(M):
                    s = sg * C["R"][l][np.arange(NP) ^ a]
                    t.append(idx[l][((mr * s).astype(np.int64).tobytes(), (mi * s).astype(np.int64).tobytes())])
                out.add(tuple(t))
    return out


def columns(phi, k, emax=1):
    """c0 -> set of columns (b_z)_z, b_z = sum_y i^phi[y] (-1)^{z.y} beta_y, beta in {0..emax}^(2^k)."""
    cols = {}
    for beta in itertools.product(range(emax + 1), repeat=1 << k):
        col = []
        for z in range(1 << k):
            re = sum((1 - 2 * par(z & y)) * MU[phi[y]][0] * beta[y] for y in range(1 << k))
            im = sum((1 - 2 * par(z & y)) * MU[phi[y]][1] * beta[y] for y in range(1 << k))
            col.append((re, im))
        cols.setdefault(col[0], set()).add(tuple(col))
    return cols


def bvals(Pr, den, T):
    """unscaled b = sum_l x_l o_l for the tuples T (rows); asserts integrality."""
    re = sum(Pr[l][0][T[:, l]] for l in range(len(Pr)))
    im = sum(Pr[l][1][T[:, l]] for l in range(len(Pr)))
    assert (re % den == 0).all() and (im % den == 0).all()
    return re // den, im // den
