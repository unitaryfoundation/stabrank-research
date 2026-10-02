"""Follow-up to experiment_kernel_annihilators.py (Problem 12.3): the pi-adic depth of rank-2 witnesses.

For a rank-2 witness W = conj(l2) w1 - conj(l1) w2 of a random family S, <W,T> = l2 t1 - l1 t2 with t_i = <w_i,T^n>.
Since the residue field at pi = 1 - zeta_8 is F_2, the leading digits cancel iff v(l2 t1) = v(l1 t2).
We measure:
  (A) the excess v(<W,T>) - min_i v(term_i) in the equal-valuation cases (how many digits of t_w are needed);
      exact zeros (<W,T> = 0) separately, with the structure of the pair;
  (B) the structure of the pairs: |<w1|w2>|^2, support dimensions, the unit ratio;
  (C) the single-state overlaps t_w over ALL stabilizer states: v_pi(2^n t_w) versus support dimension d and
      versus the "weight profile" of the support (n = 4 exhaustive, n = 5 sampled);
  (D) at n = 5, how far rank-2 witnesses persist: s = 22, 26, 30 (few families).
Run: uv run --with numpy python scripts/experiment_rank2_depth.py [n_max]
"""
import itertools, math, sys, time
from collections import defaultdict, Counter
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from check_certificate_barrier import stabilizer_states, T_state
from experiment_kernel_annihilators import (zmul, zadd, zneg, zval, code_overlap, exact_T_overlap, zpow_zeta)

rng = np.random.default_rng(7)


def support_dim(vec):
    return int(round(math.log2(int((np.abs(vec) > 1e-6).sum()))))


def rank2_pairs(Stab, V, max_pairs=3000):
    """Groups of proportional nonzero overlap rows -> list of (w1, w2, l1, l2) with exact scaled l_i."""
    n = int(round(math.log2(Stab.shape[1])))
    A = np.abs(V) > 1e-6
    zero_rows = ~A.any(axis=1)
    nzrows = np.nonzero(~zero_rows)[0]
    first = np.argmax(A, axis=1)
    lam = V[nzrows, first[nzrows]]
    R = V[nzrows] / lam[:, None]
    An = A[nzrows]
    with np.errstate(divide='ignore'):
        m2 = np.where(An, np.round(-2 * np.log2(np.abs(R) + (~An))), -1).astype(np.int8)
    pp = np.where(An, np.round(np.angle(R) / (math.pi / 4)).astype(np.int64) % 8, 0).astype(np.int8)
    K = np.concatenate([m2, pp], axis=1)
    uniq, inv, counts = np.unique(K, axis=0, return_inverse=True, return_counts=True)
    inv = inv.ravel()
    out = []
    for g in np.nonzero(counts >= 2)[0]:
        members = nzrows[np.nonzero(inv == g)[0]]
        for w1, w2 in itertools.combinations(members, 2):
            j0 = first[w1]
            c1, l1 = code_overlap(V[w1, j0], n)
            c2, l2 = code_overlap(V[w2, j0], n)
            out.append((int(w1), int(w2), l1, l2, c1, c2))
            if len(out) >= max_pairs:
                return out, int(zero_rows.sum())
    return out, int(zero_rows.sum())


def analyse_pairs(Stab, pairs, tcache, n):
    excess = Counter(); zeros = []; struct = Counter(); equal = 0
    ratio_units = Counter()
    for (w1, w2, l1, l2, c1, c2) in pairs:
        t1 = tcache[w1]; t2 = tcache[w2]
        a = zmul(l2, t1); b = zmul(l1, t2)
        va, vb = zval(a), zval(b)
        WT = zadd(a, zneg(b)); v = zval(WT)
        ov = abs(np.vdot(Stab[w1], Stab[w2])) ** 2
        ovk = 'orth' if ov < 1e-9 else int(round(-math.log2(ov)))
        d1, d2 = support_dim(Stab[w1]), support_dim(Stab[w2])
        key = (ovk, tuple(sorted((d1, d2))))
        struct[key] += 1
        if va == vb:
            equal += 1
            ex = v - va
            excess[ex if ex < math.inf else 'inf'] += 1
            if v == math.inf:
                zeros.append((w1, w2, key, c1, c2))
        else:
            excess['none'] += 1
    return excess, zeros, struct, equal


def single_state_stats(Stab, n, sample=None):
    N = Stab.shape[0]
    idx = np.arange(N) if sample is None or sample >= N else rng.choice(N, sample, replace=False)
    byd = defaultdict(Counter)
    tcache = {}
    for w in idx:
        t = exact_T_overlap(Stab[w], n)
        tcache[int(w)] = t
        d = support_dim(Stab[w])
        byd[d][zval(t)] += 1
    return byd, tcache


if __name__ == '__main__':
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    t0 = time.time()
    for n in ([4, 5] if nmax >= 5 else [4]):
        Stab = stabilizer_states(n)
        N = Stab.shape[0]
        T = T_state(n).astype(np.complex64)
        print(f"\n================ n = {n}: {N} states  [{time.time() - t0:.0f}s]")
        # (C) single-state overlaps
        byd, tcache = single_state_stats(Stab, n, sample=None if n == 4 else 60000)
        print("  (C) v_pi(2^n <w,T>) by support dimension d (counts):")
        for d in sorted(byd):
            print(f"      d = {d}: {dict(sorted(byd[d].items(), key=lambda kv: (kv[0] == math.inf, kv[0])))}")
        # (A),(B) rank-2 witnesses
        s_list = [8, 10, 12] if n == 4 else [14, 18, 22, 26, 30]
        trials = 10 if n == 4 else 3
        for s in s_list:
            excess_tot = Counter(); struct_tot = Counter(); zeros_tot = []; eq = 0; npairs = 0; fam_with = 0; r1 = 0
            for tr in range(trials):
                idx = rng.choice(N, size=s, replace=False)
                fam = Stab[idx]
                V = (Stab.conj() @ fam.T).astype(np.complex128)
                pairs, nzero = rank2_pairs(Stab, V)
                r1 += nzero
                for (w1, w2, *_r) in pairs:
                    for w in (w1, w2):
                        if w not in tcache:
                            tcache[w] = exact_T_overlap(Stab[w], n)
                ex, zeros, struct, equal = analyse_pairs(Stab, pairs, tcache, n)
                excess_tot += ex; struct_tot += struct; zeros_tot += zeros; eq += equal; npairs += len(pairs)
                fam_with += int(len(pairs) > 0)
            print(f"  s = {s:2d}: {trials} families, rank-1 annihilators {r1}, rank-2 pairs {npairs} (families with: {fam_with}/{trials}), "
                  f"equal-valuation cases {eq}")
            print(f"      excess distribution (equal-valuation cases; 'none' = unequal): {dict(sorted(excess_tot.items(), key=lambda kv: str(kv[0])))}")
            print(f"      pair structure (|<w1|w2>|^2 exponent, support dims): {dict(struct_tot.most_common(8))}")
            if zeros_tot:
                print(f"      exact zeros: {len(zeros_tot)}; structures: {Counter(z[2] for z in zeros_tot).most_common(5)}")
            print(f"      [{time.time() - t0:.0f}s]")
