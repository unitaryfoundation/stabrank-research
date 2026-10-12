#!/usr/bin/env python3
"""Round 29 route 04: recover an explicit 3-qubit span with a_max = 3 (the round 28 record R_3).
Random single-flat mu_4 families {1, (-1)^{x0x1+x2}, i^{u3}, i^{u4}} on F_2^3 with u3, u4 random
Clifford exponents (lambda in Z4-linear, plus 2 * quadratic), exact a_max.  Prints the histogram,
the first spans with a_max = 3 and whether they are rigid (|Sigma| = M).
Usage: uv run --with numpy python scripts/r29_04_r3.py TRIALS SEED"""
import os
import random
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax  # noqa: E402
from r29_04_slice import bit, rank_gq  # noqa: E402


def clifford_exp(rng):
    a = [rng.randrange(4) for _ in range(3)]
    b = [rng.randrange(2) for _ in range(3)]  # coefficients of x0x1, x0x2, x1x2
    def u(x):
        xs = [bit(x, k) for k in range(3)]
        lin = sum(a[k] * xs[k] for k in range(3))
        quad = b[0] * xs[0] * xs[1] + b[1] * xs[0] * xs[2] + b[2] * xs[1] * xs[2]
        return (lin + 2 * quad) % 4
    return [u(x) for x in range(8)]


def main():
    trials, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    s1 = [0] * 8
    s2 = [(2 * (bit(x, 0) * bit(x, 1) + bit(x, 2))) % 4 for x in range(8)]
    hist, shown = {}, 0
    for _ in range(trials):
        sts = [s1, s2, clifford_exp(rng), clifford_exp(rng)]
        if rank_gq(sts) < 4:
            continue
        r = sigma_and_amax(sts)
        hist[r["amax"]] = hist.get(r["amax"], 0) + 1
        if r["amax"] >= 3 and shown < 3:
            shown += 1
            print("a_max", r["amax"], "exps", r["exps"], "|Sigma|", r["nsigma"], "K", r["K"],
                  "u3", "".join(map(str, sts[2])), "u4", "".join(map(str, sts[3])), flush=True)
    print("histogram", dict(sorted(hist.items())))


if __name__ == "__main__":
    main()
