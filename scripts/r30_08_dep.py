"""r30_08_dep.py -- case Dp for a jump to r+1 terms (route file Lemma 3.5): all (r+1)-term
decompositions of T = |0>T0 + |1>T1 whose r+1 slices u_j on side `side` are nonzero and
linearly DEPENDENT.  Then span(u_j) is a rank-attaining span V of the slice a (chi(a) = r), the
u_j are r+1 rays of Sigma(V) of rank r, a = sum (c0_j + lam k_j) u_j, and the other slices
v_j in {0} u mu_4 P u_j satisfy other - sum c0_j v_j = lam sum k_j v_j.  Exhaustive over the
(1 + 4 * 2^(n-1))^(r+1) slice choices (vectorised over the last).  Returns {key: states} in the
coordinates of T (coefficients are re-solved exactly by the caller).
"""
import itertools
import numpy as np
from r29_22_lib import sigma_vectors
from r29_41_exact import solve
from r30_08_lib import depth, dkey, from_fractions, normalise
from r30_08_free import orbit_with_zero


def cat(u, v, side):
    return np.concatenate([u, v] if side == 0 else [v, u])


def dep_case(decs, a, other, side):
    r = len(decs[0][0])
    out, seen = {}, set()
    for dec in decs:
        res = depth(dec[0], a)
        sig = sigma_vectors(res[4], res[5])
        key = frozenset(dkey(sig))
        if key in seen or len(sig) < r + 1:
            continue
        seen.add(key)
        for tup in itertools.combinations(sig, r + 1):
            for j in range(r, -1, -1):             # put a ray whose removal keeps rank r last
                rest = [tup[i] for i in range(r + 1) if i != j]
                if np.linalg.matrix_rank(np.array(rest)) == r:
                    tup = tuple(rest) + (tup[j],)
                    break
            else:
                continue
            c0 = solve(list(tup[:r]), a)
            kk = solve(list(tup[:r]), -tup[r])
            if c0 is None or kk is None:
                continue
            C0d, Kd = from_fractions(list(tup[:r]), c0), from_fractions(list(tup[:r]), kk)
            D0, Dk = C0d[2], Kd[2]
            C0 = list(C0d[1]) + [0j]
            K = list(Kd[1]) + [complex(Dk)]
            Os = [orbit_with_zero(u) for u in tup]
            m = len(Os[0])
            N = Os[0].shape[1]
            for idx in itertools.product(range(m), repeat=r - 1):     # last two vectorised
                X0 = D0 * other - sum(C0[j] * Os[j][idx[j]] for j in range(r - 1))
                Y0 = sum((K[j] * Os[j][idx[j]] for j in range(r - 1)), np.zeros(N, complex))
                X = np.repeat(X0[None, :] - C0[r - 1] * Os[r - 1], m, axis=0)
                Y = (Y0[None, None, :] + K[r - 1] * Os[r - 1][:, None, :]
                     + K[r] * Os[r][None, :, :]).reshape(m * m, N)
                p = np.argmax(np.abs(Y), axis=1)
                ar = np.arange(len(Y))
                Yp, Xp = Y[ar, p], X[ar, p]
                ok = (np.abs(Yp) > 0.5) & np.all(
                    np.abs(X * Yp[:, None] - Y * Xp[:, None]) < 1e-6, axis=1)
                for q in np.nonzero(ok)[0]:
                    i1, il = divmod(int(q), m)
                    lam = (Xp[q] / Yp[q]) * Dk / D0
                    cs = [C0[j] / D0 + lam * K[j] / Dk for j in range(r + 1)]
                    if min(abs(z) for z in cs) < 1e-9:
                        continue
                    vs = [Os[j][idx[j]] for j in range(r - 1)] + [Os[r - 1][i1], Os[r][il]]
                    new = [cat(u, v, side) for u, v in zip(tup, vs)]
                    out[dkey(normalise(new, cs)[0])] = new
    return out
