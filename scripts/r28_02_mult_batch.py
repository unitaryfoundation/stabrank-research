#!/usr/bin/env python3
"""Round 28 route 02: batch driver for r28_02_mult_search (multiplicity <= 3 bases, exact a_max).
Usage: python3 scripts/r28_02_mult_batch.py iterations seed
Runs (n, M, kmin) over n in {4,5}, M in {4,5,6}, kmin in {0, n-2}; prints BEST per configuration.
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r28_02_mult_search import search

iters, seed = int(sys.argv[1]), int(sys.argv[2])
summary = []
for n in (4, 5):
    for M in (4, 5, 6):
        for kmin in (0, n - 2):
            t0 = time.time()
            print("=== n=%d M=%d mu=3 kmin=%d iters=%d seed=%d" % (n, M, kmin, iters, seed), flush=True)
            best = search(n, M, 3, iters, seed, kmin)
            sc = best[0] if best else None
            print("BEST n=%d M=%d kmin=%d -> %s  (%.0f s)" % (n, M, kmin, sc, time.time() - t0), flush=True)
            summary.append((n, M, kmin, sc))
print("SUMMARY (n, M, kmin, (a_max, ell)):")
for row in summary:
    print("  ", row)
