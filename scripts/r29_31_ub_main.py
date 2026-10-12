#!/usr/bin/env python3
"""Round 29 route 31: driver for r29_31_ub (cross-leaf merged decompositions of fan 0/1 vectors).
Usage: uv run --with numpy python scripts/r29_31_ub_main.py file.json [maxconf] [only_notexcluded]
"""
import sys, os, json, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r29_23_dp as dpm
from r29_31_ub import scheme, merge, stab
from r29_31_lib import is_stab_multiple


def best_decomp(t, states, m, blocks, maxconf, rng):
    best = None
    confs = 0
    for beta, pieces in scheme(t, states, m, blocks):
        choices = list(itertools.product(*pieces))
        if len(choices) > maxconf:
            choices = rng.sample(choices, maxconf)
        for ch in choices:
            terms = [w for form in ch for w in form]
            for trial in range(2):
                red = merge(terms, rng if trial else None)
                confs += 1
                if best is None or len(red) < len(best):
                    best = red
    return best, confs


if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    maxconf = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 9
    allv = len(sys.argv) > 3 and sys.argv[3] == "all"
    rng = random.Random(1)
    for inst in data:
        m, M = inst["m"], inst["M"]
        states = inst["states"]
        sts = [np.array(s) for s in states]
        blocks = dpm.tree(sts, m)
        worst = 0
        hist = {}
        for v in inst["vectors"]:
            if not allv and v["ub"] < M:
                continue
            t = np.zeros(len(states[0]), complex)
            t[v["support"]] = 1
            dec, confs = best_decomp(t, states, m, blocks, maxconf, rng)
            assert np.abs(sum(dec) - t).max() < 1e-9, "sum mismatch"
            assert all(is_stab_multiple(w) for w in dec), "non-stabilizer term"
            k = len(dec)
            worst = max(worst, k)
            hist[(v["emin"], v["ub"], k)] = hist.get((v["emin"], v["ub"], k), 0) + 1
        print("trial %d M=%d: (emin, old UB, new UB) -> count %s; max new UB %d" %
              (inst["trial"], M, sorted(hist.items()), worst), flush=True)
