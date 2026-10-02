"""Rank-4 decompositions of u_m with TWO full-support terms: u_m = c1 s1 + c2 s2 + c3 i^{phi3} + c4 i^{phi4}.
Ratio method: u := phi4 - phi3 vanishes on C' = complement of A1 u A2 u B' (normalised), c4 = -c3; on
P = B' \\ (A1 u A2): c3 i^{phi3}(1 - i^u) = 1 prescribes phi3 (up to a constant absorbed in c3); the residual
r = 1_{B'} - c3 i^{phi3}(1 - i^u) on A1 u A2 must be c1 s1 + c2 s2: on E1 = A1 \\ A2 it is c1 s1 (constant modulus,
4th-root ratios), on E2 = A2 \\ A1 it is c2 s2; phi1 is then extended from E1 to A1 (GF(2) solves) and c2 s2 = r - c1 s1
on A1 cap A2 must be a stabilizer phase consistent with E2.  Pairs (A1, A2) with d2 <= d1 < m are enumerated as orbit
representatives of A1 (under S_{m+1}) times orbits of A2 under the stabiliser of A1.
Uncovered sub-cases (counted, reported): A1 = A2 with dim >= 3 (residual on A1 would need a rank-2 sub-solver),
P empty (B' inside A1 u A2: phi3 unconstrained), C' empty (complementary hyperplanes).  u = 0 (terms 3, 4 merge) is a
rank-3 decomposition, already excluded, and is skipped.
Run: uv run --with numpy python -u scripts/dicke_rank4_twofull.py m [--maxdim d]
"""
import sys, time, argparse
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import wstate_common as WC
import dicke_exact_rank as DER
import wstate_exact_rank as WER
from wstate_exact_rank import I4
from dicke_rank3_solvers import in_B, prescribed, rel_phases, TOL


def stab_check(PS, A, pts_local_mask, r_row, cap):
    """r_row: values on A (local order). Is r_row (restricted to all of A) c * i^phi with phi in Q(A)?  -> phi or None."""
    v = rel_phases(r_row)
    if v is None:
        return None
    v = (-v) % 4
    S = prescribed(PS, A, A.pts, v, cap)
    return None if (S is None or len(S) == 0) else S[0]


def solve_pair(m, A1, A2, F, PSF, PS1, PS2, inB, cap=1 << 20):
    D = 1 << m
    in1 = np.zeros(D, bool); in1[A1.pts] = True
    in2 = np.zeros(D, bool); in2[A2.pts] = True
    Cp = np.flatnonzero(~in1 & ~in2 & ~inB)
    P = np.flatnonzero(~in1 & ~in2 & inB)
    E1 = np.flatnonzero(in1 & ~in2)
    E2 = np.flatnonzero(in2 & ~in1)
    same = (A1.mask == A2.mask)
    if len(Cp) == 0 or len(P) == 0 or (same and A1.d >= 3):
        return None, "uncovered"
    target = inB.astype(np.complex128)
    U = prescribed(PSF, F, Cp, np.zeros(len(Cp)), cap)
    if U is None:
        return None, "capped"
    decs = []
    for u in U:
        if not u.any() or (u[P] == 0).any():
            continue
        h = 1 - I4[u]
        v = rel_phases(h[P])
        if v is None:
            continue
        S3 = prescribed(PSF, F, P, v, cap)
        if S3 is None:
            return None, "capped"
        c3 = 1 / h[P[0]]
        T = c3 * I4[S3] * h[None, :]                       # (N, D)
        R = target[None, :] - T
        ok = np.ones(R.shape[0], bool)
        for E in (E1, E2):
            if len(E):
                mods = np.abs(R[:, E])
                ok &= (mods.min(1) > TOL) & (np.abs(mods - mods[:, [0]]).max(1) < TOL)
        for k in np.flatnonzero(ok):
            r = R[k]
            if same:                                         # dim <= 2: brute force pairs of phases on A1
                ph = PSF_small[A1.d]
                Vs = I4[ph.astype(np.int64)]                 # (nph, 2^d)
                rr = r[A1.pts]
                for a in range(Vs.shape[0]):
                    M = np.stack([Vs[a], np.zeros_like(Vs[a])], 1)
                    for b in range(a, Vs.shape[0]):
                        M[:, 1] = Vs[b]
                        x, res, rk, _ = np.linalg.lstsq(M, rr, rcond=None)
                        if rk == 2 and np.linalg.norm(M @ x - rr) < 1e-8 and (np.abs(x) > 1e-8).all():
                            decs.append((u, S3[k], ph[a], ph[b]))
                continue
            # E1 nonempty (else swap): prescribe phi1 on E1, extend to A1
            if len(E1) == 0:
                A1_, A2_, PS1_, PS2_, E1_, E2_ = A2, A1, PS2, PS1, E2, E1
            else:
                A1_, A2_, PS1_, PS2_, E1_, E2_ = A1, A2, PS1, PS2, E1, E2
            v1 = (-rel_phases(r[E1_])) % 4
            S1 = prescribed(PS1_, A1_, E1_, v1, cap)
            if S1 is None:
                return None, "capped"
            c1 = r[E1_[0]]
            for phi1 in S1:
                s1 = np.zeros(D, np.complex128); s1[A1_.pts] = c1 * I4[phi1.astype(np.int64)]
                r2 = (r - s1)[A2_.pts]
                phi2 = stab_check(PS2_, A2_, None, r2, cap)
                if phi2 is not None:
                    decs.append((u, S3[k], phi1, phi2))
    return decs, "covered"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("m", type=int)
    ap.add_argument("--maxdim", type=int, default=None)
    ap.add_argument("--mindim", type=int, default=None)
    a = ap.parse_args()
    m, D = a.m, 1 << a.m
    t0 = time.time()
    log = lambda s: print(s, flush=True)
    subs = WC.affine_subspaces(m)
    F = [A for A in subs if A.d == m][0]
    PSF = WC.PhaseSpace(F)
    global PSF_small
    PSF_small = {d: WC.PhaseSpace([A for A in subs if A.d == d][0]).root_phases(use_symmetry=False) for d in range(3)}
    inB = in_B(m)
    gens = DER.dicke_symmetry_generators(m)
    orbit_id = WC.orbits_under(gens, [A.mask for A in subs], D)
    G = WER.group_elements(gens, D)
    table = WER.index_perm_table(subs, G, D)
    reps = {}
    for k, A in enumerate(subs):
        reps.setdefault(int(orbit_id[k]), k)
    log(f"m={m}: {len(subs)} subspaces, {len(reps)} orbits, |G|={len(G)}  [{time.time()-t0:.0f}s]")
    PS = {}
    stats = {"covered": 0, "uncovered": 0, "capped": 0}
    unc = {}
    found = 0
    for oid, k1 in sorted(reps.items(), key=lambda kv: subs[kv[1]].d):
        A1 = subs[k1]
        if A1.d == m or (a.maxdim is not None and A1.d > a.maxdim) or (a.mindim is not None and A1.d < a.mindim):
            continue
        stab = [gi for gi in range(len(G)) if table[gi, k1] == k1]
        cand = [k for k in range(len(subs)) if subs[k].d <= A1.d]
        seen = set()
        pairs = []
        for k2 in cand:
            if k2 in seen:
                continue
            orb = set(int(table[gi, k2]) for gi in stab)
            seen |= orb
            pairs.append(k2)
        PS.setdefault(k1, WC.PhaseSpace(A1))
        for k2 in pairs:
            A2 = subs[k2]
            PS.setdefault(k2, WC.PhaseSpace(A2))
            decs, status = solve_pair(m, A1, A2, F, PSF, PS[k1], PS[k2], inB)
            stats[status] += 1
            if status != "covered":
                key = (A1.d, A2.d, A1.mask == A2.mask)
                unc[key] = unc.get(key, 0) + 1
            elif decs:
                found += len(decs)
                u, phi3, phi1, phi2 = decs[0]
                h = 1 - I4[u]; T = (1 / h[np.flatnonzero(~np.isin(np.arange(D), np.union1d(A1.pts, A2.pts)) & inB)[0]]) * I4[phi3] * h
                s1 = np.zeros(D, np.complex128); s1[A1.pts] = I4[phi1.astype(np.int64)]
                s2 = np.zeros(D, np.complex128); s2[A2.pts] = I4[phi2.astype(np.int64)]
                x, *_ = np.linalg.lstsq(np.stack([s1, s2], 1), inB.astype(np.complex128) - T, rcond=None)
                res = np.linalg.norm(x[0] * s1 + x[1] * s2 + T - inB)
                log(f"  verification of the first one: residual {res:.1e}, c1={np.round(x[0],4)}, c2={np.round(x[1],4)}")
                log(f"  FOUND rank-4 decomposition(s): dims ({A1.d},{A2.d},{m},{m}), A1={sorted(A1.pts.tolist())}, "
                    f"A2={sorted(A2.pts.tolist())}, {len(decs)} of them; first: u={decs[0][0].tolist()}, phi3={decs[0][1].tolist()}")
        log(f"  A1 orbit {oid} (dim {A1.d}, |stab|={len(stab)}): {len(pairs)} pair classes; totals {stats}; found {found}  [{time.time()-t0:.0f}s]")
    log(f"DONE m={m}: pair classes covered {stats['covered']}, uncovered {stats['uncovered']} {sorted(unc.items())}, "
        f"capped {stats['capped']}; rank-4 decompositions with two full supports found: {found}  [{time.time()-t0:.0f}s]")


if __name__ == "__main__":
    main()
