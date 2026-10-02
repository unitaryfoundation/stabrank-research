"""F6 check on decompositions of t_m (hence of W_n, n = m+1) produced by wstate_exact_rank.py.

Lift: W_n = 1_E on F_2^n, E = {e_i}; on the odd-weight hyperplane O with coordinates y = (x_1..x_{n-1}) we have
1_E(x) = [x in O] t_m(y), so a term s_j on F_2^m with support A_j (dim d_j) lifts to a stabilizer state on F_2^n with
support {(y, 1 + sum y) : y in A_j} of dimension d_j, codimension k_j = n - d_j.

For each decomposition: sum_j (k_j + 3) versus n (F6 expects >= n - O(log n)), and the fibres of the joint map
x -> (s_j(x))_j: every fibre meeting E lies inside E (automatic), and we list their sizes.
Run: uv run --with numpy python scripts/wstate_f6_check.py m r [max_tuples]
"""
import sys, time
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from wstate_common import affine_subspaces, symmetry_generators, orbits_under, B_points
from wstate_exact_rank import enumerate_support_tuples, TupleSolver, group_elements, index_perm_table, canonical_tuple_idx, I4


def fibres(m, dec):
    D = 1 << m
    vals = np.zeros((D, len(dec)), dtype=np.complex128)
    for col, (j, A, phi, ct) in enumerate(dec):
        vals[A.pts, col] = I4[phi]
    keys = {}
    for y in range(D):
        keys.setdefault(tuple(np.round(vals[y], 6)), []).append(y)
    B = set(B_points(m))
    fib_E = [sorted(v) for v in keys.values() if B & set(v)]
    bad = [f for f in fib_E if not set(f) <= B]
    return fib_E, bad, len(keys)


def main(m, r, max_tuples=10):
    D = 1 << m
    n = m + 1
    subs = affine_subspaces(m)
    gens = symmetry_generators(m)
    orbit_id = orbits_under(gens, [A.mask for A in subs], D)
    raw = enumerate_support_tuples(m, r, subs, orbit_id, log=lambda s: None)
    G = group_elements(gens, D)
    idx_of = {A.mask: k for k, A in enumerate(subs)}
    table = index_perm_table(subs, G, D)
    canon = {}
    for tup in raw:
        canon.setdefault(canonical_tuple_idx([idx_of[msk] for msk in tup], table, len(subs)), tup)
    sub_by_mask = {A.mask: A for A in subs}
    print(f"m = {m} (n = {n}), r = {r}: {len(canon)} support tuples up to symmetry")
    cnt = 0
    for tup in canon.values():
        supports = [sub_by_mask[msk] for msk in tup]
        ts = TupleSolver(m, supports)
        found = ts.solve(max_found=1)
        if not found:
            continue
        dec = found[0]
        ks = [n - A.d for (_, A, _, _) in dec]
        tot = sum(k + 3 for k in ks)
        fib_E, bad, nf = fibres(m, dec)
        print(f"  dims {[A.d for (_, A, _, _) in dec]} -> unreduced codims k_j = {ks}, sum_j (k_j+3) = {tot} vs n = {n}: "
              f"{'OK' if tot >= n else 'VIOLATION'}; fibres meeting E: sizes {[len(f) for f in fib_E]} (total fibres {nf}); "
              f"fibres leaving E: {len(bad)}")
        cnt += 1
        if cnt >= max_tuples:
            break


if __name__ == "__main__":
    m, r = int(sys.argv[1]), int(sys.argv[2])
    main(m, r, int(sys.argv[3]) if len(sys.argv) > 3 else 10)
