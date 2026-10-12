#!/usr/bin/env python3
"""Round 29 route 04: Hadamard count to lattice-triviality.  h0(V) = least number of Hadamard gates
in a Clifford C with a_max(C V) = 0; Prop 3.1 of the route file gives a_max(V) <= 2 h0(V).
For random spans of M stabilizer states on n = 3 qubits (uniform over all 1080 rays) this computes
an UPPER BOUND h0_est = least |S| with a_max(H_S F V) = 0 over F in {id} + TRIES random monomial
Cliffords, and tallies (a_max, h0_est) against floor(log2 M).
Usage: uv run --with numpy python scripts/r29_04_hcount.py M TRIALS TRIES SEED"""
import math
import os
import random
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax  # noqa: E402
from r29_04_two import all_states  # noqa: E402
from r29_04_slice import rank_gq  # noqa: E402
from r29_04_r3 import clifford_exp  # noqa: E402
from r29_04_hadamard import layer_profile, random_monomial  # noqa: E402


def h0_estimate(sts, rng, tries):
    best = None
    cand = [sts] + [None] * tries
    for t in range(tries + 1):
        w = sts if t == 0 else random_monomial(sts, 3, rng, clifford_exp)
        p = layer_profile(3, w)
        z = [len(S) for S, v in p.items() if v == 0]
        if z and (best is None or min(z) < best):
            best = min(z)
            if best <= 1:
                break
    return best


HARD5 = [[-1, 0, -1, 1, -1, 0, -1, 1], [0, -1, -1, 3, 3, -1, -1, 2], [0, 0, 1, 1, 3, 3, 2, 2],
         [-1, -1, -1, -1, 0, 1, 1, 0], [0, 3, 0, 1, 1, 0, 3, 0]]  # found by "5 150 10 7"


def hard(tries, seed):
    rng = random.Random(seed)
    r = sigma_and_amax(HARD5)
    print("HARD5: a_max", r["amax"], "exps", r["exps"], "|Sigma|", r["nsigma"], "K", r["K"])
    hist = {}
    for t in range(tries):
        p = layer_profile(3, HARD5 if t == 0 else random_monomial(HARD5, 3, rng, clifford_exp))
        m = min(p.values())
        z = [len(S) for S, v in p.items() if v == 0]
        key = (m, min(z) if z else None)
        hist[key] = hist.get(key, 0) + 1
    print("over %d monomials F: (min_S a_max(H_S F V), least |S| with 0):" % tries, hist)


def main():
    if sys.argv[1] == "hard":
        hard(int(sys.argv[2]), int(sys.argv[3]))
        return
    M, trials, tries, seed = (int(a) for a in sys.argv[1:5])
    rng = random.Random(seed)
    pool = [list(s) for s in all_states(3)]
    tally = {}
    worst = None
    for _ in range(trials):
        sts = rng.sample(pool, M)
        if rank_gq(sts) < M:
            continue
        a = sigma_and_amax(sts)["amax"]
        if a == 0:
            tally[(0, 0)] = tally.get((0, 0), 0) + 1
            continue
        h = h0_estimate(sts, rng, tries)
        tally[(a, h)] = tally.get((a, h), 0) + 1
        if h is None or h > math.floor(math.log2(M)):
            worst = (a, h, sts)
    print("M=%d floor(log2 M)=%d rays=%d tally (a_max, h0_est):" % (M, math.floor(math.log2(M)),
          len(pool)), dict(sorted(tally.items(), key=lambda kv: str(kv[0]))))
    print("a span with h0_est > floor(log2 M) or None:", worst)


if __name__ == "__main__":
    main()
