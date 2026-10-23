import itertools
import numpy as np
from r30_25_mu4_M5 import ALL_P, ROW_MAT, MOD2_P, scan_depth, analyze_Pz_set
from r30_25_univ_M5 import get_universal_rays_exps
from r26_04_amax import I4, smith_exponents

pz = scan_depth(5)
pairs = analyze_Pz_set(pz, 5)
perms = [list(p) for p in itertools.permutations(range(4))]
reps, seen = [], set()
for w_mask, sub_p in pairs:
    if sub_p in seen:
        continue
    reps.append((w_mask, sub_p))
    pts = ALL_P[list(sub_p)]
    for pm in perms:
        p_perm = pts[:, pm]
        seen.add(tuple(sorted(int(r[0]*64 + r[1]*16 + r[2]*4 + r[3]) for r in p_perm)))

surv = [(w, p) for w, p in reps if max(get_universal_rays_exps(p)) >= 5]
print("Number of e=5 survivor orbits:", len(surv))

rk5_all = 0
max_univ_all = 0
realisable_cnt = 0
max_univ_real = 0

for w, sub_p in surv:
    m2 = MOD2_P[list(sub_p)]
    w_pts = sorted({tuple(r) for r in m2})
    fibres = [[sub_p[i] for i, r in enumerate(m2) if tuple(r) == wp] for wp in w_pts]
    for choice in itertools.product(*fibres):
        P = tuple(sorted(choice))
        if 0 not in P:
            continue
        mat = np.column_stack([np.ones(8), ROW_MAT[list(P)]])
        if np.linalg.matrix_rank(mat, tol=1e-5) == 5:
            rk5_all += 1
            P_arr = ALL_P[list(P)]
            # On W = F_2^3 (size 8), sum_{a in W} a_l = 0 mod 4 (or 4 mod 4 = 0 mod 4),
            # Wait: for a linear function ell_l on F_2^3, as a in {0,1} integer:
            # if ell_l is identically 0, sum ell_l(a) = 0; if ell_l is nonzero linear on F_2^3,
            # it takes value 1 on 4 points and 0 on 4 points, so sum_{a in W} ell_l(a) = 4 == 0 mod 4!
            # And for q_l: F_2^3 -> {0,1}, deg(q_l) <= 2 iff sum_{a in W} q_l(a) == 0 mod 2 iff sum 2*q_l(a) == 0 mod 4!
            # Therefore, u_l(a) = ell_l(a) + 2*q_l(a) has deg(q_l) <= 2 on W = F_2^3 IFF sum_{p in P} p_l == 0 mod 4!
            is_real = np.all((np.sum(P_arr, axis=0) % 4) == 0)
            if is_real:
                realisable_cnt += 1
                exps = get_universal_rays_exps(P)
                if max(exps) > max_univ_real:
                    max_univ_real = max(exps)
            exps_all = get_universal_rays_exps(P)
            if max(exps_all) > max_univ_all:
                max_univ_all = max(exps_all)

print(f"Across all 30 survivors: rk5 (1^8) subsets={rk5_all}, max eps_univ={max_univ_all}")
print(f"Realisable on F_2^3 (sum p_l == 0 mod 4): {realisable_cnt}, max eps_univ={max_univ_real}")
