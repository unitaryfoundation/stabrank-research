#!/usr/bin/env python3
"""Round 29 route 19: exact F2 flat rank rho_2 of products of quadric level sets (Question S0834, m = 2).

Target on F_2^n, n = sum of block sizes: g(x) = prod_blocks [q_b(x_b) = c_b], where a block 'B:c' of
B bits carries q = x0 x1 + x2 x3 + ... (+ x_{B-1} if B is odd), half-rank floor(B/2), level c.
rho_2(g) = least r with g = sum of r flat indicators mod 2 (exact; SAT via route 08's encoder
scripts/r29_08_f2rank.py, solver kissat).  UNSAT at r proves rho_2 > r; SAT is re-verified pointwise.

Usage: r29_19_f2prod.py RMIN RMAX B1:c1 [B2:c2 ...] [--timeout S]
"""
import sys
import time

sys.path.insert(0, "scripts")
import r29_08_f2rank as F  # noqa: E402


def block_q(B, y):
    v = 0
    for j in range(B // 2):
        v ^= ((y >> (2 * j)) & 1) & ((y >> (2 * j + 1)) & 1)
    if B % 2:
        v ^= (y >> (B - 1)) & 1
    return v


def target(specs):
    blocks = [(int(s.split(":")[0]), int(s.split(":")[1])) for s in specs]
    n = sum(B for B, _ in blocks)
    tgt = []
    for x in range(1 << n):
        ok, off = 1, 0
        for B, c in blocks:
            y = (x >> off) & ((1 << B) - 1)
            ok &= int(block_q(B, y) == c)
            off += B
        tgt.append(ok)
    return n, tgt


def main(argv):
    timeout = None
    if "--timeout" in argv:
        k = argv.index("--timeout")
        timeout = int(argv[k + 1])
        argv = argv[:k] + argv[k + 2:]
    rmin, rmax = int(argv[0]), int(argv[1])
    specs = argv[2:]
    n, tgt = target(specs)
    print("blocks %s: n = %d, |support| = %d" % (specs, n, sum(tgt)), flush=True)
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
