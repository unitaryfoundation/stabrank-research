#!/usr/bin/env python3
"""Round 29 route 19: batch of exact rho_2 computations for products of quadric level sets.

Each case: (RMIN, RMAX, blocks); runs r = RMIN..RMAX with r29_19_f2prod.target and route 08's SAT
encoder, stops at the first SAT (printed and re-verified) or TIMEOUT.
Usage: r29_19_batch.py TIMEOUT CASE [CASE ...]   with CASE = RMIN,RMAX,B1:c1,B2:c2,...
"""
import sys
import time

sys.path.insert(0, "scripts")
import r29_08_f2rank as F  # noqa: E402
import r29_19_f2prod as P  # noqa: E402


def main(argv):
    timeout = int(argv[0])
    for case in argv[1:]:
        parts = case.split(",")
        rmin, rmax, specs = int(parts[0]), int(parts[1]), parts[2:]
        n, tgt = P.target(specs)
        print("case %s: n = %d, |support| = %d" % (specs, n, sum(tgt)), flush=True)
        for r in range(rmin, rmax + 1):
            t0 = time.time()
            res, fl, dt = F.solve(n, tgt, r, None, timeout)
            print("  r = %d: %s  %.1fs" % (r, res, time.time() - t0), flush=True)
            if res == "SAT":
                F.show(n, fl)
                break
            if res == "TIMEOUT":
                break


if __name__ == "__main__":
    main(sys.argv[1:])
