"""Exhaustive rank-3 solvers for the reduced Dicke target u_m = 1_{1<=|y|<=2} on F_2^m for support tuples that
contain full-support terms (the generic solver of wstate_exact_rank.py would need 2^{2m+C(m,2)} root phases here,
since u_m has no diagonal Clifford symmetries).  Notation: B' = supp u_m, C = complement of B'.

two_full(A1):  u_m = c1 i^{phi1} 1_{A1} + c2 i^{phi2} + c3 i^{phi3}   (terms 2, 3 full support).
   Off A1 u B' the last two cancel, so u := phi3 - phi2 (a stabilizer phase function) is 0 there after normalising,
   and c3 = -c2.  Then c2 i^{phi2}(1 - i^u) = 1 on B' \\ A1 prescribes phi2 there (up to a constant absorbed in c2),
   and on A1 the residual  1_{B'} - c2 i^{phi2}(1 - i^u)  must be c1 i^{phi1} with phi1 a stabilizer phase on A1.
three_full():  u_m = c3 i^{phi3}(1 + k1 i^{u1} + k2 i^{u2}), u_j = phi_j - phi3.  On C: 1 + k1 i^{u1} + k2 i^{u2} = 0,
   so (u1,u2)|_C lies in the graph T of an injection with |T| <= 3 (|T| = 4 is impossible: sum over z of
   1 + k1 z + k2 f(z) is 4).  Scan all u1 (u1(y0) = 0) with <= 3 values on C, enumerate the injection f,
   solve u2 = f(u1) on C, solve (k1, k2), then phi3 is prescribed on B' by h = 1 + k1 i^{u1} + k2 i^{u2}.
Both solvers enumerate ALL decompositions with the given supports (no symmetry reduction).
"""
import sys, itertools
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import wstate_common as WC
import dicke_exact_rank as DER          # applies the target/symmetry patches on import
from wstate_exact_rank import I4

TOL = 1e-9


def in_B(m):
    Bm = DER.dicke_B_mask(m)
    return np.array([(Bm >> y) & 1 for y in range(1 << m)], dtype=bool)


def prescribed(PS, A, pts, vals, cap):
    """all phi in Q(A) (rows, local order) with phi(pts) = vals; None if more than cap."""
    zidx = [A.coords(int(y)) for y in pts]
    sols = PS.solve_prescribed(zidx, np.asarray(vals, dtype=np.int64), cap=cap)
    if sols is None:
        return None
    return np.asarray(sols, dtype=np.int8).reshape(-1, 1 << A.d)


def rel_phases(h):
    """if h has constant nonzero modulus and 4th-root-of-unity ratios: v with i^{v(y)} h(y) = h(y0), v[0] = 0."""
    mod = np.abs(h)
    if mod[0] < TOL or np.abs(mod - mod[0]).max() > TOL:
        return None
    ang = np.angle(h / h[0]) / (np.pi / 2)
    r = np.round(ang)
    if np.abs(ang - r).max() > 1e-7:
        return None
    return (-r.astype(np.int64)) % 4


def two_full(m, A1, F, PSF, cap=1 << 20):
    D = 1 << m
    inB = in_B(m)
    in1 = np.zeros(D, dtype=bool)
    in1[A1.pts] = True
    C = np.flatnonzero(~in1 & ~inB)
    P = np.flatnonzero(~in1 & inB)
    Y = np.flatnonzero(in1 & ~inB)
    target = inB.astype(np.complex128)
    PS1 = WC.PhaseSpace(A1)
    U = prescribed(PSF, F, C, np.zeros(len(C)), cap)
    decs, unres = [], 0
    if U is None:
        return decs, 1
    for u in U:
        h = 1 - I4[u]
        if (u[P] == 0).any() or (len(Y) and (u[Y] == 0).any()):
            continue
        v = rel_phases(h[P])
        if v is None:
            continue
        if len(Y) and np.abs(np.abs(h[Y]) - np.abs(h[Y][0])).max() > TOL:
            continue
        S2 = prescribed(PSF, F, P, v, cap)
        if S2 is None:
            unres += 1
            continue
        c2 = 1 / h[P[0]]
        T23 = c2 * I4[S2] * h[None, :]
        r = target[None, A1.pts] - T23[:, A1.pts]
        mods = np.abs(r)
        ok = (mods.min(axis=1) > TOL) & (np.abs(mods - mods[:, [0]]).max(axis=1) < TOL)
        for k in np.flatnonzero(ok):
            v1 = rel_phases(r[k])
            if v1 is None:
                continue
            v1 = (-v1) % 4                      # i^{phi1} proportional to r
            S1 = prescribed(PS1, A1, A1.pts, v1, cap)
            if S1 is None:
                unres += 1
                continue
            for phi1 in S1:
                phi2 = S2[k]
                decs.append([(0, A1, phi1.copy(), r[k][0]), (1, F, phi2.copy(), c2), (2, F, (phi2 + u) % 4, -c2)])
    return decs, unres


def three_full(m, F, PSF, cap=1 << 20, log=print):
    D = 1 << m
    inB = in_B(m)
    C = np.flatnonzero(~inB)
    Bp = np.flatnonzero(inB)
    k2 = PSF.n2 - 1
    combos = ((np.arange(1 << k2)[:, None] >> np.arange(k2)[None, :]) & 1).astype(np.uint8)
    Qv = (combos @ PSF.F2[:, 1:].T) % 2                     # (2^k2, D) second digits (no constant)
    Qc = Qv[:, C].astype(np.int8)
    alph = ((np.arange(1 << m)[:, None] >> np.arange(m)[None, :]) & 1).astype(np.uint8)
    a_vals = (alph @ PSF.F1[:, 1:].T) % 2                  # (2^m, D) first digits, alpha(0) = 0
    survivors = []
    for a in a_vals:
        u = (a[None, C].astype(np.int8) + 2 * Qc) % 4
        u = (u - u[:, [0]]) % 4
        cnt = (u == 1).any(axis=1).astype(np.int8) + (u == 2).any(axis=1) + (u == 3).any(axis=1)
        for i in np.flatnonzero(cnt <= 2):
            full = (a.astype(np.int64) + 2 * Qv[i]) % 4
            full = (full - full[C[0]]) % 4
            if full.any():
                survivors.append(full)
    log(f"    three_full: {len(survivors)} candidates u1 with <= 3 values on C")
    if len(survivors) > 1000:
        # reduce modulo the affine symmetry group G of the target (u1 -> u1 o g, renormalised at C[0])
        import wstate_exact_rank as WER
        G = WER.group_elements(DER.dicke_symmetry_generators(m), D)
        U = np.array(survivors, dtype=np.int8)
        own = np.ascontiguousarray(U).view(f"S{D}").ravel()
        keep = np.ones(U.shape[0], dtype=bool)
        for g in G:
            img = np.empty_like(U)
            img[:, g] = U
            img = (img - img[:, [C[0]]]) % 4
            keep &= ~(np.ascontiguousarray(img).view(f"S{D}").ravel() < own)
        survivors = [u for u, k in zip(survivors, keep) if k]
        log(f"    three_full: {len(survivors)} candidates up to symmetry (|G| = {len(G)})")
    decs, unres = [], 0
    for u1 in survivors:
        S1 = sorted(set(int(x) for x in u1[C]))
        for img in itertools.permutations(range(4), len(S1)):
            f = dict(zip(S1, img))
            U2 = prescribed(PSF, F, C, [f[int(x)] for x in u1[C]], cap)
            if U2 is None:
                unres += 1
                continue
            for u2 in U2:
                if not u2.any() or not ((u2 - u1) % 4).any():
                    continue
                M = np.array([[I4[a], I4[f[a]]] for a in S1], dtype=np.complex128)
                if len(S1) >= 2:
                    kap, *_ = np.linalg.lstsq(M, -np.ones(len(S1)), rcond=None)
                    if np.linalg.norm(M @ kap + 1) > TOL or (np.abs(kap) < TOL).any():
                        continue
                    kaps = [kap]
                else:
                    p = 1 - I4[(u2 - f[S1[0]]) % 4]
                    q = I4[u1] - I4[(u2 - f[S1[0]]) % 4]
                    pairs = sorted({(complex(np.round(p[y], 9)), complex(np.round(q[y], 9))) for y in Bp}, key=str)
                    cands = {1 + 0j, 2 + 0j, 1j}
                    p0, q0 = pairs[0]
                    for (pp, qq) in pairs[1:]:
                        for k in range(4):
                            den = qq - I4[k] * q0
                            if abs(den) > TOL:
                                cands.add(complex((I4[k] * p0 - pp) / den))
                    kaps = [np.array([c, -(1 + c) * I4[(-f[S1[0]]) % 4]]) for c in cands if abs(c) > TOL and abs(1 + c) > TOL]
                for kap in kaps:
                    h = 1 + kap[0] * I4[u1] + kap[1] * I4[u2]
                    v = rel_phases(h[Bp])
                    if v is None:
                        continue
                    S3 = prescribed(PSF, F, Bp, v, cap)
                    if S3 is None:
                        unres += 1
                        continue
                    for phi3 in S3:
                        c3 = 1 / h[Bp[0]]
                        decs.append([(0, F, (phi3 + u1) % 4, kap[0] * c3), (1, F, (phi3 + u2) % 4, kap[1] * c3),
                                     (2, F, phi3.copy(), c3)])
    return decs, unres
