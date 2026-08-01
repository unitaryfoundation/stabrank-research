"""Tests 1-4: Gauss bound, exact Fourier sparsity, additivity/carry rule, pseudometric."""
import sys, time
import numpy as np

sys.path.insert(0, "/private/tmp/claude-501/-Users-farrokhlabib-Documents-stabrank-research/4974396d-8b0d-4b16-a166-1a42cd7eaa02/scratchpad")
from step2_lib import (all_z, rand_Q, kvals, fvals, B_of, gf2_rank,
                       gf2_rowspace_masks, fwht, fit_canonical, canonical_add,
                       canonical_sub, Q, I4)

SEED = 20260731
TOL = 1e-9


def show_Q(q):
    pairs = [(a, b) for a in range(q.n) for b in range(a + 1, q.n) if q.m[a, b]]
    return (f"n={q.n} alpha={q.alpha!r} m_pairs={pairs} "
            f"l={q.l.tolist()} d={q.d.tolist()}")


def test1():
    print("=" * 70)
    print("TEST 1: GAUSS BOUND  |E f_Q| <= 2^(-rho/2)")
    rng = np.random.default_rng(SEED)
    fails = []
    worst_margin = np.inf          # min of  2^{-rho/2} - |S|
    ratio_dist = {}                # rounded r = |S| * 2^{rho/2}
    max_dev_from_01 = 0.0
    ntr = 0
    for n in range(6, 13):
        Z = all_z(n)
        for _ in range(300):
            ntr += 1
            q = rand_Q(rng, n)
            S = fvals(q, Z).mean()
            rho = gf2_rank(B_of(q))
            bound = 2.0 ** (-rho / 2)
            margin = bound - abs(S)
            worst_margin = min(worst_margin, margin)
            if abs(S) > bound + 1e-12:
                fails.append((n, show_Q(q), abs(S), bound))
            r = abs(S) * 2.0 ** (rho / 2)
            dev = min(abs(r - 0.0), abs(r - 1.0))
            max_dev_from_01 = max(max_dev_from_01, dev)
            key = int(round(r))
            ratio_dist[key] = ratio_dist.get(key, 0) + 1
    print(f"trials={ntr} (n=6..12, 300 each)")
    print(f"worst margin (2^(-rho/2) - |S|), min over trials: {worst_margin:.3e}")
    print(f"distribution of round(|S|*2^(rho/2)): {ratio_dist}")
    print(f"max deviation of |S|*2^(rho/2) from {{0,1}}: {max_dev_from_01:.3e}")
    for f in fails:
        print("COUNTEREXAMPLE:", f)
    print("TEST1:", "FAIL" if fails else "PASS")
    return not fails


def test2():
    print("=" * 70)
    print("TEST 2: EXACT SPARSITY of ordinary Fourier transform")
    rng = np.random.default_rng(SEED + 1)
    fails = []
    worst_mod_dev = 0.0   # max | |fhat| - 2^{-rho/2} | on support
    worst_zero = 0.0      # max |fhat| off the predicted support-count
    worst_parseval = 0.0
    ntr = 0
    for n in (6, 8, 10, 12):
        Z = all_z(n)
        N = 1 << n
        for _ in range(300):
            ntr += 1
            q = rand_Q(rng, n)
            f = fvals(q, Z)
            fh = fwht(f) / N          # fhat(alpha) = E_z f (-1)^{<a,z>}
            worst_parseval = max(worst_parseval,
                                 abs((np.abs(fh) ** 2).sum() - 1.0))
            B = B_of(q)
            rho = gf2_rank(B)
            mods = np.abs(fh)
            supp = np.flatnonzero(mods > TOL)
            claim1 = (len(supp) == (1 << rho))
            target = 2.0 ** (-rho / 2)
            dev = np.abs(mods[supp] - target).max() if len(supp) else 0.0
            worst_mod_dev = max(worst_mod_dev, dev)
            claim2 = dev < TOL
            off = np.delete(mods, supp)
            if len(off):
                worst_zero = max(worst_zero, off.max())
            # claim 3: support is a coset of rowspace(B) = (ker B)^perp
            span, r2 = gf2_rowspace_masks(B)
            assert r2 == rho
            shifted = np.sort(supp ^ supp[0])
            claim3 = (len(shifted) == len(span)) and np.array_equal(shifted, span)
            if not (claim1 and claim2 and claim3):
                fails.append((n, show_Q(q), rho, len(supp), dev, claim3))
    print(f"trials={ntr} (n in {{6,8,10,12}}, 300 each), zero-threshold {TOL}")
    print(f"worst |sum|fhat|^2 - 1| (Parseval check): {worst_parseval:.3e}")
    print(f"worst | |fhat|-2^(-rho/2) | on support:   {worst_mod_dev:.3e}")
    print(f"largest 'zero' coefficient off support:    {worst_zero:.3e}")
    for f in fails:
        print("COUNTEREXAMPLE:", f)
    print("TEST2:", "FAIL" if fails else "PASS")
    return not fails


def test3():
    print("=" * 70)
    print("TEST 3: ADDITIVITY + CARRY RULE  (d''=d^d', l''=l^l'^(d&d'))")
    rng = np.random.default_rng(SEED + 2)
    fails = []
    ntr = 0
    for n in (6, 8, 10, 12):
        Z = all_z(n)
        for _ in range(300):
            ntr += 1
            q1 = rand_Q(rng, n)
            q2 = rand_Q(rng, n)
            # pointwise sum, exact integer arithmetic
            ksum = (kvals(q1, Z) + kvals(q2, Z)) % 4
            # (a) canonical addition with carry rule reproduces pointwise sum
            qc = canonical_add(q1, q2)
            ok_carry = np.array_equal(kvals(qc, Z), ksum) and \
                abs(((qc.alpha - (q1.alpha + q2.alpha)) % 1.0 + 0.5) % 1.0 - 0.5) < 1e-12
            # (b) recover canonical params of the pointwise sum by fitting
            mf, lf, df, okfit = fit_canonical(n, ksum)
            ok_fit = okfit and np.array_equal(mf, qc.m) and \
                np.array_equal(lf, qc.l) and np.array_equal(df, qc.d)
            # (c) B additivity over F_2
            Bsum = (B_of(q1) + B_of(q2)) % 2
            qfit = Q(n, 0.0, mf, lf, df)
            ok_B = np.array_equal(B_of(qfit), Bsum)
            if not (ok_carry and ok_fit and ok_B):
                fails.append((n, show_Q(q1), show_Q(q2), ok_carry, ok_fit, ok_B))
    print(f"trials={ntr} (n in {{6,8,10,12}}, 300 each); "
          f"exact integer comparison at all 2^n points")
    for f in fails:
        print("COUNTEREXAMPLE:", f)
    print("TEST3:", "FAIL" if fails else "PASS")
    return not fails


def test4():
    print("=" * 70)
    print("TEST 4: PSEUDOMETRIC  rho(Q-Q'') <= rho(Q-Q') + rho(Q'-Q'')")
    rng = np.random.default_rng(SEED + 3)
    fails = []
    ntr = 0
    min_slack = np.inf
    for n in (6, 8, 10, 12):
        Z = all_z(n)
        for _ in range(300):
            ntr += 1
            qs = [rand_Q(rng, n) for _ in range(3)]
            rho = {}
            for (i, j) in ((0, 2), (0, 1), (1, 2)):
                kd = (kvals(qs[i], Z) - kvals(qs[j], Z)) % 4
                mf, lf, df, okfit = fit_canonical(n, kd)
                assert okfit, "difference of quadratics not quadratic!"
                rho[(i, j)] = gf2_rank(B_of(Q(n, 0, mf, lf, df)))
                # sanity: B of difference = B+B'
                assert np.array_equal(B_of(Q(n, 0, mf, lf, df)),
                                      (B_of(qs[i]) + B_of(qs[j])) % 2)
            slack = rho[(0, 1)] + rho[(1, 2)] - rho[(0, 2)]
            min_slack = min(min_slack, slack)
            if slack < 0:
                fails.append((n, [show_Q(x) for x in qs], rho))
    print(f"trials={ntr} random triples (n in {{6,8,10,12}}, 300 each)")
    print(f"min slack rho(Q-Q')+rho(Q'-Q'')-rho(Q-Q''): {min_slack}")
    for f in fails:
        print("COUNTEREXAMPLE:", f)
    print("TEST4:", "FAIL" if fails else "PASS")
    return not fails


if __name__ == "__main__":
    t0 = time.time()
    r = [test1(), test2(), test3(), test4()]
    print("=" * 70)
    print(f"tests 1-4 done in {time.time()-t0:.1f}s; all pass: {all(r)}")
