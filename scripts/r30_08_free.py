"""r30_08_free.py -- free-term lifts for rank jumps (route file Section 3.2, Type P).

Target T = |0>T0 + |1>T1 on n qubits.  Given an optimal decomposition D = (vs, Dc, Dd) of the
slice on side `side` with r terms, find ALL (r+1)-term decompositions of T whose r terms
restrict to D on that side and whose extra term lies entirely in the OTHER slice:
  Dd * other = sum_j Dc_j u_j + (residual),  u_j in {0} u mu_4 X^a Z^z v_j,
  residual = nonzero multiple of a stabilizer state w (the pure term).
Exhaustive over the (1 + 4 * 2^(n-1))^r choices (vectorised over the last term); every hit
passes an exact stabilizer test (r26_04_amax.is_stabilizer) and is re-verified on T.
"""
import itertools
import numpy as np
from r29_22_lib import pauli_orbit
from r26_04_amax import is_stabilizer
from r30_08_lib import normalise, dkey, check


def orbit_with_zero(v):
    O = pauli_orbit(v)
    return np.concatenate([np.zeros((1, len(v)), complex)] +
                          [(1j ** m) * O for m in range(4)])


def stab_multiple(R):
    """R: Gaussian-integer vector. Returns (gamma, w) with R = gamma w, w a normalised
    stabilizer state, or None."""
    pts = np.nonzero(np.abs(R) > 0.5)[0]
    if len(pts) == 0:
        return None
    g = R[pts[0]]
    q = R[pts] / g
    k = np.rint(np.angle(q) / (np.pi / 2)).astype(int) % 4
    if not np.allclose(q, 1j ** k, atol=1e-9):
        return None
    if not is_stabilizer([int(x) for x in pts], {int(x): int(e) for x, e in zip(pts, k)}):
        return None
    w = np.zeros_like(R)
    w[pts] = 1j ** k
    return g, w


def free_lift(D, other, side):
    vs, Dc, Dd = D
    r = len(vs)
    Os = [orbit_with_zero(v) for v in vs]
    target = Dd * other
    m = Os[0].shape[0]
    out = {}
    N = len(other)
    nv = 2 if r >= 2 else 1                    # vectorise over the last nv terms
    if nv == 2:
        last = (-Dc[r - 2] * Os[r - 2][:, None, :] - Dc[r - 1] * Os[r - 1][None, :, :]
                ).reshape(m * m, N)
    else:
        last = -Dc[r - 1] * Os[r - 1]
    for idx in itertools.product(range(m), repeat=r - nv):
        base = target - sum((Dc[j] * Os[j][idx[j]] for j in range(r - nv)), np.zeros(N, complex))
        Rr = base[None, :] + last
        A2 = np.rint(Rr.real ** 2 + Rr.imag ** 2).astype(np.int64)
        nz = A2 > 0
        cnt = nz.sum(axis=1)
        mx = A2.max(axis=1)
        good = (cnt > 0) & ((cnt & (cnt - 1)) == 0) & ((A2 == mx[:, None]) | ~nz).all(axis=1)
        for i in np.nonzero(good)[0]:
            sm = stab_multiple(Rr[i])
            if sm is None:
                continue
            g, w = sm
            tail = [Os[r - 2][i // m], Os[r - 1][i % m]] if nv == 2 else [Os[r - 1][i]]
            us = [Os[j][idx[j]] for j in range(r - nv)] + tail
            zero = np.zeros_like(w)
            if side == 0:     # D decomposes T0: terms |0>v_j + |1>u_j, pure term |1>w
                st = [np.concatenate([v, u]) for v, u in zip(vs, us)] + [np.concatenate([zero, w])]
            else:             # D decomposes T1: terms |0>u_j + |1>v_j, pure term |0>w
                st = [np.concatenate([u, v]) for v, u in zip(vs, us)] + [np.concatenate([w, zero])]
            s2, c2 = normalise(st, list(Dc) + [g])
            out.setdefault(dkey(s2), (s2, c2, Dd))
    return out
