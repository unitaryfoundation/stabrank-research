"""Driver: ALL rank-3 decompositions of u_m = 1_{1<=|y|<=2} (chi(D^{m+1}_2) = chi(u_m)), and restriction-lift.

  uv run --with numpy python -u scripts/dicke_rank3.py m [--check] [--lift]
    --check : also run the generic solver (dicke_exact_rank) on every tuple and compare counts (m <= 4)
    --lift  : lift every rank-3 decomposition of u_m to u_{m+1} (u_{m+1}|{y_{m+1}=0} = u_m,
              u_{m+1}|{y_{m+1}=1} = t_m = 1_{|y'|<=1}); all 3 terms survive restriction because chi(u_m) = 3.
Dispatch by sorted dimensions (d1,d2,d3): (d,m,m) -> two_full; (m,m,m) -> three_full; (d1,d2,m), d2 < m ->
generic solver rooted at a non-full term; otherwise generic solver (root = largest support).
"""
import sys, time, argparse
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import wstate_common as WC
import dicke_exact_rank as DER
import wstate_exact_rank as WER
from dicke_rank3_solvers import two_full, three_full
from wstate_lift_check import lifts_of_term


def stage_a(m, log):
    D = 1 << m
    subs = WC.affine_subspaces(m)
    gens = DER.dicke_symmetry_generators(m)
    orbit_id = WC.orbits_under(gens, [A.mask for A in subs], D)
    raw = WER.enumerate_support_tuples(m, 3, subs, orbit_id, log=lambda s: None)
    G = WER.group_elements(gens, D)
    idx_of = {A.mask: k for k, A in enumerate(subs)}
    table = WER.index_perm_table(subs, G, D)
    canon = {}
    for tup in raw:
        canon.setdefault(WER.canonical_tuple_idx([idx_of[x] for x in tup], table, len(subs)), tup)
    sub_by_mask = {A.mask: A for A in subs}
    tuples = [[sub_by_mask[x] for x in tup] for tup in canon.values()]
    log(f"m={m}: {len(subs)} affine subspaces, |G|={len(G)}, {len(raw)} raw triples, {len(tuples)} up to symmetry")
    return tuples, subs


def solve_tuple(m, tup, F, PSF, log, generic=False):
    dims = sorted(A.d for A in tup)
    if not generic and dims[0] < m and dims[1] == m:
        A1 = [A for A in tup if A.d < m][0]
        return two_full(m, A1, F, PSF)
    if not generic and dims == [m, m, m]:
        return three_full(m, F, PSF, log=log)
    ts = WER.TupleSolver(m, tup, cap=1 << 20)
    if not generic and dims[2] == m and dims[1] < m:
        ts.root_override = max((j for j in range(3) if tup[j].d < m), key=lambda j: tup[j].d)
    found = ts.solve(max_found=(1 if generic else 10 ** 9), log=log)
    return found, ts.unresolved


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("m", type=int)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--lift", action="store_true")
    ap.add_argument("--dims", type=str, default=None, help="only tuples with these sorted dims, e.g. 6,6,6")
    args = ap.parse_args()
    m = args.m
    D = 1 << m
    t0 = time.time()
    log = lambda s: print(s, flush=True)
    tuples, subs = stage_a(m, log)
    F = [A for A in subs if A.d == m][0]
    assert (F.pts == np.arange(D)).all()
    PSF = WC.PhaseSpace(F)
    all_decs, unres_total, n_tuples_found = [], 0, 0
    for ti, tup in enumerate(tuples):
        dims = tuple(sorted(A.d for A in tup))
        if args.dims and dims != tuple(int(x) for x in args.dims.split(",")):
            continue
        decs, unres = solve_tuple(m, tup, F, PSF, log)
        unres_total += unres
        bad = [WER.verify_decomposition(m, dec) for dec in decs if WER.verify_decomposition(m, dec) > 1e-8]
        assert not bad, f"tuple {ti}: {len(bad)} decompositions fail verification"
        if decs:
            n_tuples_found += 1
            log(f"  tuple {ti} dims {dims}: {len(decs)} decompositions (unresolved {unres})  [{time.time()-t0:.0f}s]")
            log(WER.describe(m, decs[0]))
        else:
            log(f"  tuple {ti} dims {dims}: none (unresolved {unres})  [{time.time()-t0:.0f}s]")
        if args.check:
            g, gu = solve_tuple(m, tup, F, PSF, log, generic=True)
            log(f"    generic solver: {len(g)} decompositions (unresolved {gu})  -> {'agree' if bool(g) == bool(decs) else 'DISAGREE'}")
        all_decs.extend(decs)
    log(f"DONE m={m}: {n_tuples_found}/{len(tuples)} support tuples admit rank-3 decompositions; {len(all_decs)} "
        f"decompositions in total; unresolved (capped) branches: {unres_total}  [{time.time()-t0:.0f}s]")
    if args.lift:
        target = np.zeros(D, dtype=np.complex128)
        w = np.array([bin(y).count('1') for y in range(D)])
        target[w <= 1] = 1                       # u_{m+1} on {y_{m+1} = 1} is t_m
        n_lifts = 0
        for di, dec in enumerate(all_decs):
            L = [lifts_of_term(m, A, phi, ct) for (_, A, phi, ct) in dec]
            P = (L[0][:, None, :] + L[1][None, :, :]).reshape(-1, D)
            R = target[None, :] - P
            for v in L[2]:
                hit = np.abs(R - v[None, :]).max(axis=1) < 1e-9
                if hit.any():
                    n_lifts += int(hit.sum())
                    log(f"  LIFT FOUND from decomposition {di}: dims {[A.d for (_, A, _, _) in dec]}")
            if (di + 1) % 100 == 0:
                log(f"  ... {di+1}/{len(all_decs)} lifted, {n_lifts} lifts  [{time.time()-t0:.0f}s]")
        log(f"LIFT DONE m={m}->{m+1}: {n_lifts} rank-3 decompositions of u_{m+1} by lifting; "
            f"chi(u_{m+1}) {'<= 3' if n_lifts else '>= 4'}  [{time.time()-t0:.0f}s]")


if __name__ == "__main__":
    main()
