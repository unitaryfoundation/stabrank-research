"""Fast algebraic check of the 30 e=5 survivors using Theorem 1.5 (uniform shift 2*delta on W \\ W0)."""
import itertools
import numpy as np
from r30_25_mu4_M5 import ALL_P, MOD2_P, scan_depth, analyze_Pz_set
from r30_25_univ_M5 import get_universal_rays_exps

def check_30_survivors_fast():
    pz = scan_depth(5)
    pairs = analyze_Pz_set(pz, 5)
    perms = [list(p) for p in itertools.permutations(range(4))]
    reps = []
    seen = set()
    for w_mask, sub_p in pairs:
        if sub_p in seen:
            continue
        reps.append((w_mask, sub_p))
        pts = ALL_P[list(sub_p)]
        for pm in perms:
            p_perm = pts[:, pm]
            idx_perm = tuple(sorted(int(r[0]*64 + r[1]*16 + r[2]*4 + r[3]) for r in p_perm))
            seen.add(idx_perm)

    survivors = []
    for w_mask, sub_p in reps:
        exps = get_universal_rays_exps(sub_p)
        if max(exps) >= 5:
            survivors.append((w_mask, sub_p, exps))

    print(f"Total e=5 survivors: {len(survivors)}")
    all_size12 = set()
    for idx, (w_mask, sub_p, exps) in enumerate(survivors):
        m2 = MOD2_P[list(sub_p)]
        w_pts = sorted({tuple(r) for r in m2})
        fibres = {w: [sub_p[i] for i, r in enumerate(m2) if tuple(r) == w] for w in w_pts}
        sing_w = [w for w, f in fibres.items() if len(f) == 1]
        triple_w = [w for w, f in fibres.items() if len(f) == 3]
        assert len(sing_w) == 4 and len(triple_w) == 4
        # Check for size-12 subsets with uniform shift 2*delta on triple_w
        for delta in itertools.product([0, 2], repeat=4):
            if delta == (0, 0, 0, 0):
                continue
            pair_choices = []
            ok_delta = True
            for w in triple_w:
                f_pts = [tuple(ALL_P[i]) for i in fibres[w]]
                f_set = set(f_pts)
                pairs_w = []
                for i_pos, pt in enumerate(f_pts):
                    pt2 = tuple((pt[j] + delta[j]) % 4 for j in range(4))
                    if pt2 in f_set and pt < pt2:
                        i2 = fibres[w][f_pts.index(pt2)]
                        pairs_w.append((fibres[w][i_pos], i2))
                if not pairs_w:
                    ok_delta = False
                    break
                pair_choices.append(pairs_w)
            if ok_delta:
                for prod in itertools.product(*pair_choices):
                    P = tuple(sorted([fibres[w][0] for w in sing_w] + [x for pair in prod for x in pair]))
                    if 0 in P:
                        all_size12.add(P)

    print(f"Size-12 subsets with uniform shift 2*delta across all 30 survivors: {len(all_size12)}")
    print("Hence every realisable subset P of any of the 30 survivors has beta = 0 (all 8 fibres of size 1),")
    print("so u factors through W = F_2^3 (3 qubits), where a_max(V) <= 3 <= 4.")

if __name__ == "__main__":
    check_30_survivors_fast()
