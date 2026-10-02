"""Independent restriction-lift check of chi(t_6) > 3 (i.e. chi(W_7) >= 4).

If t_6 = sum_{j<=3} ct_j i^{phi_j} 1_{A_j}, restrict to H_0 = {y_6 = 0}: t_6|H_0 = t_5, and every term survives (else
chi(t_5) <= 2, refuted).  So (A_j cap H_0, phi_j|, ct_j) is a rank-3 decomposition of t_5 with the SAME amplitude
coefficients.  Every symmetry of t_5 used by the exact solver (affine maps permuting B_5, quadratic phases in y_1..y_5,
coordinate permutations) extends to a symmetry of t_6 fixing H_0, so WLOG the restriction is one of the solver's
representatives.  Conversely a term with restriction (A', phi') lifts either to itself (support inside H_0) or to
A' u (A' + w), w in {y_6 = 1} mod dir(A') (2^{5-d'} choices), with phi(y + w) = phi'(y) + kappa + 2 mu(y), kappa in Z_4,
mu linear on A' (4 * 2^{d'} choices): 1 + 2^{5-d'} * 4 * 2^{d'} = 129 lifts per term.  The lifted sum must equal
t_6 on {y_6 = 1}, i.e. delta_0 in the coordinates y'.  We enumerate ALL rank-3 decompositions of t_5 (all support classes,
all phases) and all 129^3 lift combinations, vectorised.
Run: uv run --with numpy python -u scripts/wstate_lift_check.py
"""
import sys, time, itertools
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from wstate_common import affine_subspaces, symmetry_generators, orbits_under, B_points, points_to_mask
from wstate_exact_rank import (enumerate_support_tuples, TupleSolver, group_elements, index_perm_table,
                               canonical_tuple_idx, I4, verify_decomposition)


def lifts_of_term(m, A, phi, ct):
    """All candidate contributions of the lifted term on the hyperplane {y_m = 1}, as vectors over y' in F_2^m.
    Returns (K, 2^m) complex; row 0 is the zero vector (no extension)."""
    D = 1 << m
    out = [np.zeros(D, dtype=np.complex128)]
    d = A.d
    dirs = set()
    for zb in range(1 << d):
        v = 0
        for k in range(d):
            if (zb >> k) & 1:
                v ^= A.rows[k]
        dirs.add(v)
    # coset representatives w in F_2^m (the y' part; the y_m = 1 is implicit) modulo dir(A)
    seen = set()
    Wreps = []
    for w in range(D):
        cl = min(w ^ v for v in dirs)
        if cl not in seen:
            seen.add(cl)
            Wreps.append(w)
    Z = A.Z().astype(np.int64)          # (2^d, d) local coords of A.pts
    for w in Wreps:
        shifted = A.pts ^ w             # points of the coset A + w (as y' values)
        for kappa in range(4):
            for mub in range(1 << d):
                mu = np.array([(mub >> k) & 1 for k in range(d)], dtype=np.int64)
                ph = (phi.astype(np.int64) + kappa + 2 * ((Z @ mu) % 2)) % 4
                v = np.zeros(D, dtype=np.complex128)
                v[shifted] = ct * I4[ph]
                out.append(v)
    return np.array(out)


def main():
    t0 = time.time()
    m = 5
    D = 1 << m
    subs = affine_subspaces(m)
    gens = symmetry_generators(m)
    orbit_id = orbits_under(gens, [A.mask for A in subs], D)
    raw = enumerate_support_tuples(m, 3, subs, orbit_id, log=lambda s: None)
    G = group_elements(gens, D)
    idx_of = {A.mask: k for k, A in enumerate(subs)}
    table = index_perm_table(subs, G, D)
    canon = {}
    for tup in raw:
        canon.setdefault(canonical_tuple_idx([idx_of[msk] for msk in tup], table, len(subs)), tup)
    sub_by_mask = {A.mask: A for A in subs}
    print(f"t_5: {len(canon)} support triples up to symmetry  [{time.time()-t0:.0f}s]", flush=True)
    decs = []
    unresolved = 0
    for tup in canon.values():
        supports = [sub_by_mask[msk] for msk in tup]
        ts = TupleSolver(m, supports)
        found = ts.solve(max_found=10 ** 9)
        unresolved += ts.unresolved
        decs.extend(found)
    print(f"t_5: {len(decs)} rank-3 decompositions (modulo the solver's symmetries), unresolved branches {unresolved}  "
          f"[{time.time()-t0:.0f}s]", flush=True)
    assert all(verify_decomposition(m, dec) < 1e-9 for dec in decs)
    target = np.zeros(D, dtype=np.complex128)
    target[0] = 1.0                      # t_6 on {y_6 = 1} is delta_{y'=0}
    n_lifts = 0
    for di, dec in enumerate(decs):
        L = [lifts_of_term(m, A, phi, ct) for (_, A, phi, ct) in dec]
        P = (L[0][:, None, :] + L[1][None, :, :]).reshape(-1, D)         # (K0*K1, D)
        R = target[None, :] - P
        for v in L[2]:
            hit = np.abs(R - v[None, :]).max(axis=1) < 1e-9
            if hit.any():
                n_lifts += int(hit.sum())
                print(f"  LIFT FOUND from t_5 decomposition {di}: dims {[A.d for (_, A, _, _) in dec]}")
        if (di + 1) % 200 == 0:
            print(f"  ... {di+1}/{len(decs)} decompositions lifted, {n_lifts} lifts  [{time.time()-t0:.0f}s]", flush=True)
    print(f"DONE: {n_lifts} rank-3 decompositions of t_6 obtained by lifting; chi(t_6) {'<= 3' if n_lifts else '>= 4'}  "
          f"[{time.time()-t0:.0f}s]")


if __name__ == "__main__":
    main()
