"""r30_19_comb.py -- route 19: combine per-z tuples into lifts in V (columns W(beta) exact, every
4-slice s'_l through r30_19_lib.is_stab), rebuild t~ = W^-1 t' and check it."""
import numpy as np
from r30_19_lib import is_stab, MU, par

OFF, Wd = 64, 129
enc = lambda z: (z[0] + OFF) * Wd + z[1] + OFF


def rebuild(phi, emax, cz):
    """cz[z] = (re, im) unscaled values of b_z at one point (z = 0..3); returns beta or None."""
    beta = []
    for y in range(4):
        sr = sum((1 - 2 * par(z & y)) * cz[z][0] for z in range(4))
        si = sum((1 - 2 * par(z & y)) * cz[z][1] for z in range(4))
        ur, ui = MU[phi[y]]
        vr, vi = sr * ur + si * ui, si * ur - sr * ui          # times conj(phi(y))
        if vi or vr % 4 or not 0 <= vr // 4 <= emax:
            return None
        beta.append(vr // 4)
    got = (sum(MU[phi[y]][0] * beta[y] for y in range(4)), sum(MU[phi[y]][1] * beta[y] for y in range(4)))
    return beta if got == cz[0] else None


def combine(C, O, T, br, bi, pr, pi, sols, cols, phi, emax, cap=3):
    NP, M = C["NP"], C["M"]
    S1, S2, S3 = sols[1], sols[2], sols[3]
    vals = [sorted({col[z] for col in cols[(int(pr[p]), int(pi[p]))] for z in (1, 2, 3)}) for p in range(NP)]
    nv = max(len(v) for v in vals) + 1                 # index nv-1 = "not an allowed value"
    vix = [{v: j for j, v in enumerate(vs)} for vs in vals]
    tab3 = np.zeros((NP, nv, nv, nv), dtype=bool)
    for p in range(NP):
        for col in cols[(int(pr[p]), int(pi[p]))]:
            tab3[p, vix[p][col[1]], vix[p][col[2]], vix[p][col[3]]] = True
    tab2 = tab3.any(axis=3)
    ix = lambda rows: np.array([[vix[p].get((int(br[i, p]), int(bi[i, p])), nv - 1) for p in range(NP)] for i in rows],
                               dtype=np.int64).reshape(-1, NP)
    E1, E2, E3 = ix(S1), ix(S2), ix(S3)
    ar = np.arange(NP)
    found = []
    for a1, i1 in enumerate(S1):
        ok2 = tab2[ar[None, :], E1[a1][None, :], E2].all(axis=1)
        for a2 in np.nonzero(ok2)[0]:
            i2 = S2[a2]
            M3 = tab3[ar, E1[a1], E2[a2]]                # (NP, nv)
            ok3 = M3[ar[None, :], E3].all(axis=1)
            for i3 in S3[ok3]:
                trip = (int(i1), int(i2), int(i3))
                good = True
                for l in range(M):
                    re = np.concatenate([C["R"][l]] + [O[l][0][T[i, l]] for i in trip])
                    im = np.concatenate([np.zeros(NP, np.int64)] + [O[l][1][T[i, l]] for i in trip])
                    if not is_stab(re, im):
                        good = False
                        break
                if not good:
                    continue
                for p in range(NP):
                    cz = [(int(pr[p]), int(pi[p]))] + [(int(br[i, p]), int(bi[i, p])) for i in trip]
                    assert rebuild(phi, emax, cz) is not None, "column passed but rebuild failed"
                found.append([tuple(int(v) for v in T[i]) for i in trip])
                if len(found) >= cap:
                    return found
    return found
