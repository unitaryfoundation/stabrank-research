#!/usr/bin/env python3
"""Round 29 route 08: exhaustive test of rho_2(g) <= r for an S_n-invariant target g on F_2^n
(n <= 6, points as bits of a uint64), independent of any SAT solver.  Public data only.

Method (complete).  |supp g| odd => every decomposition contains a point; by S_n-invariance take it
to be p_W = 1^W 0^(n-W).  Then g + p_W is a sum of m = r-1 flats.  Pivot step: if h is a sum of m
flats and x = min supp h, some flat of the sum contains x, so h + (x + D) is a sum of m-1 flats for
some subspace D.  After L = m-2 pivot steps the residual must lie in S2 = {sums of at most two
flats} (sorted uint64 table).  The last two pivot levels are vectorised (G_n^2 lookups per call).
A residual 0 earlier means fewer flats (also reported).  Any hit is printed and re-verified.

Usage: r29_08_mitm.py N R JOBS W1,W2,...      (target 1_{|x| in {W1,...}})
"""
import itertools
import sys
import time
from multiprocessing import get_context

import numpy as np


def subspaces(n):
    out = []
    for d in range(n + 1):
        for piv in itertools.combinations(range(n), d):
            free = [[c for c in range(p + 1, n) if c not in piv] for p in piv]
            for bits in itertools.product((0, 1), repeat=sum(len(f) for f in free)):
                rows, t = [], 0
                for i, p in enumerate(piv):
                    v = 1 << p
                    for c in free[i]:
                        if bits[t]:
                            v |= 1 << c
                        t += 1
                    rows.append(v)
                S = [0]
                for v in rows:
                    S = S + [s ^ v for s in S]
                out.append(S)
    return out


def setup(n):
    global N, SUBS, THROUGH, FLATS, S2
    N = 1 << n
    SUBS = subspaces(n)
    THROUGH = np.array([[sum(1 << (x ^ s) for s in S) for S in SUBS] for x in range(N)],
                       dtype=np.uint64)
    fl = set()
    for x in range(N):
        fl.update(int(v) for v in THROUGH[x])
    FLATS = np.array(sorted(fl), dtype=np.uint64)
    parts = [np.zeros(1, dtype=np.uint64), FLATS]
    for i in range(len(FLATS) - 1):
        parts.append(FLATS[i] ^ FLATS[i + 1:])
    S2 = np.unique(np.concatenate(parts))


def lowbit_index(a):
    low = a & (~a + np.uint64(1))
    return np.round(np.log2(low.astype(np.float64))).astype(np.int64)


def in_s2(vals):
    idx = np.searchsorted(S2, vals)
    idx[idx == len(S2)] = 0
    return S2[idx] == vals


def last_two(h):
    """h a nonzero sum of m flats with m-2 = 2 pivots left: all hits (D_a, D_b) as residuals."""
    x = int(lowbit_index(np.array([h], dtype=np.uint64))[0])
    h1 = np.uint64(h) ^ THROUGH[x]                       # one pivot removed
    zero1 = np.nonzero(h1 == 0)[0]
    nz = np.nonzero(h1 != 0)[0]
    hits = [("early", [int(a)]) for a in zero1]
    if len(nz):
        x2 = lowbit_index(h1[nz])
        h2 = h1[nz][:, None] ^ THROUGH[x2]               # second pivot removed
        ok = in_s2(h2.ravel()).reshape(h2.shape)
        for i, j in zip(*np.nonzero(ok)):
            hits.append(("hit", [int(nz[i]), int(j)]))
    return hits


def last_one(h):
    x = int(lowbit_index(np.array([h], dtype=np.uint64))[0])
    h1 = np.uint64(h) ^ THROUGH[x]
    return [("hit", [int(a)]) for a in np.nonzero(in_s2(h1))[0]]


def task(args):
    """args = (W, prefix residual h, pivots left L).  Returns hits."""
    W, h, L = args
    if h == 0:
        return [(W, "early-zero", [])]
    if L == 0:
        return [(W, "hit", [])] if in_s2(np.array([h], dtype=np.uint64))[0] else []
    if L == 1:
        return [(W,) + t for t in last_one(h)]
    if L == 2:
        return [(W,) + t for t in last_two(h)]
    raise ValueError("expand first")


def expand(W, h, L):
    """expand Python levels until 2 pivots remain (each level: all subspaces through min supp)."""
    jobs = [(W, h, L)]
    while jobs and jobs[0][2] > 2:
        new = []
        for (w, hh, l) in jobs:
            if hh == 0:
                new.append((w, 0, 2))
                continue
            x = (hh & -hh).bit_length() - 1
            for v in THROUGH[x]:
                new.append((w, hh ^ int(v), l - 1))
        jobs = new
    return jobs


def first_level(n, W, h, L):
    """first pivot step up to symmetry: g is S_n-invariant, so subspaces D in one orbit of the
    group H of coordinate permutations fixing p_W and the pivot x give equivalent residuals."""
    x = (h & -h).bit_length() - 1
    p = (1 << W) - 1

    def act(s, y):
        return sum(1 << s[j] for j in range(n) if (y >> j) & 1)

    H = [s for s in itertools.permutations(range(n)) if act(s, p) == p and act(s, x) == x]
    seen, jobs = set(), []
    for S in SUBS:
        keys = [sum(1 << act(s, d) for d in S) for s in H]
        if min(keys) in seen:
            continue
        seen.add(min(keys))
        jobs.append((W, h ^ sum(1 << (x ^ d) for d in S), L - 1))
    return jobs, len(H)


def main():
    n, r, jobs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    weights = [int(w) for w in sys.argv[4].split(",")]
    t0 = time.time()
    setup(n)
    g = sum(1 << x for x in range(1 << n) if bin(x).count("1") in weights)
    assert bin(g).count("1") % 2 == 1
    print("n=%d r=%d target weights %s: %d subspaces, %d flats, |S2| = %d, setup %.0fs" % (
        n, r, weights, len(SUBS), len(FLATS), len(S2), time.time() - t0), flush=True)
    L = r - 1 - 2  # pivots before the S2 test
    work = []
    for W in range(n + 1):
        h = g ^ (1 << ((1 << W) - 1))
        if L >= 3 and "--sym" in sys.argv:
            fj, nH = first_level(n, W, h, L)
            print("  W=%d: |H| = %d, %d subspace orbits at the first pivot" % (W, nH, len(fj)),
                  flush=True)
            for (w, hh, l) in fj:
                work += expand(w, hh, l)
        else:
            work += expand(W, h, L) if L >= 1 else [(W, h, L)]
    print("tasks: %d" % len(work), flush=True)
    nhit, done = 0, 0
    with get_context("fork").Pool(jobs) as pool:  # fork: workers share the S2 table
        for res in pool.imap_unordered(task, work, chunksize=4):
            done += 1
            for hit in res:
                nhit += 1
                if nhit <= 5:
                    print("  HIT", hit, flush=True)
            if done % 2000 == 0:
                print("  %d/%d tasks, %d hits, %.0fs" % (done, len(work), nhit, time.time() - t0),
                      flush=True)
    print("DONE: %d hits over %d tasks, %.0fs" % (nhit, len(work), time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
