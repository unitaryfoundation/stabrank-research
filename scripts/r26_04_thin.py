#!/usr/bin/env python3
"""Round 26 route 04: search for THIN single-flat families (real or mu_4 Clifford phases on
A = F_2^n) with large basis-relative exponent eps = exponent of L_V/L_B, then compute the true
a_max exactly (sigma_and_amax) for every family with eps >= threshold.  Tests Conjecture 3.3
(thin realised images force extra stabilizer states).
Usage: python3 scripts/r26_04_thin.py n M iterations seed real|mu4 threshold
"""
import sys, os, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax, smith_exponents, atoms_of, I4
import numpy as np


def rand_form(n, rng, real):
    a = [2 * rng.randrange(2) if real else rng.randrange(4) for _ in range(n)]
    B = [(i, j) for i in range(n) for j in range(i + 1, n) if rng.randrange(2)]
    return (tuple(a), tuple(B))


def state(n, form):
    a, B = form
    s = np.zeros(1 << n, dtype=np.int64)
    for x in range(1 << n):
        z = sum(a[j] for j in range(n) if (x >> j) & 1)
        z += 2 * sum(1 for (i, j) in B if (x >> i) & 1 and (x >> j) & 1)
        s[x] = z % 4
    return s


def epsB(states):
    atom, sig = atoms_of(states)
    M = len(states)
    cols = [[I4[sg[l]] for sg in sig] for l in range(M)]
    ex = smith_exponents(cols)
    if len(ex) < M:
        return None, len(sig)
    return ex[-1], len(sig)


def main():
    n, M, iters, seed = map(int, sys.argv[1:5])
    real = sys.argv[5] == "real"
    thr = int(sys.argv[6])
    rng = random.Random(seed)
    cur = [((0,) * n, ())] + [rand_form(n, rng, real) for _ in range(M - 1)]
    cache = {}

    def score(fam):
        sts = [state(n, f) for f in fam]
        e, K = epsB(sts)
        if e is None:
            return None, sts
        return (e, -K), sts

    cs, _ = score(cur)
    best = None
    reported = set()
    for it in range(iters):
        if cs is None or rng.random() < 0.01:
            cur = [((0,) * n, ())] + [rand_form(n, rng, real) for _ in range(M - 1)]
            cs, _ = score(cur)
            continue
        cand = list(cur)
        j = rng.randrange(1, M)
        if rng.random() < 0.5:
            cand[j] = rand_form(n, rng, real)
        else:
            # small mutation: flip one coefficient
            a, B = cand[j]
            a = list(a); B = set(B)
            if rng.random() < 0.5:
                k = rng.randrange(n)
                a[k] = (a[k] + (2 if real else rng.choice([1, 2, 3]))) % 4
            else:
                i, k = sorted(rng.sample(range(n), 2))
                B ^= {(i, k)}
            cand[j] = (tuple(a), tuple(sorted(B)))
        sc, sts = score(cand)
        if sc is None:
            continue
        if sc >= cs or rng.random() < 0.05:
            cur, cs = cand, sc
            key = tuple(sorted(cand))
            if sc[0] >= thr and key not in reported:
                reported.add(key)
                r = sigma_and_amax(sts)
                print("it %d eps=%d K=%d |Sigma|=%d exps=%s a_max=%s fam=%s" %
                      (it, sc[0], -sc[1], r["nsigma"], r["exps"], r["amax"], cand), flush=True)
            if best is None or sc > best:
                best = sc
                print("it %d new best eps=%d K=%d" % (it, sc[0], -sc[1]), flush=True)
    print("DONE best", best)


main()
