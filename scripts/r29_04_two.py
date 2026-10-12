#!/usr/bin/env python3
"""Round 29 route 04: exact a*(2).  Enumerates all 60 stabilizer rays on 2 qubits and every
stabilizer-spanned V of dimension 2 or 3 whose first basis state is one of the three orbit
representatives (point, line, plane) under monomial Cliffords (affine permutations times
diagonal Clifford phases), which preserve a_max (route file 0.2).  Dimension 4 is the full space
(a_max = 0), dimension 1 has a_max = 0.  Prints the histogram of a_max per dimension.
Usage: uv run --with numpy python scripts/r29_04_two.py"""
import itertools
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax, is_stabilizer  # noqa: E402
from r29_04_slice import rank_gq  # noqa: E402


def all_states(n):
    N = 1 << n
    out = set()
    for mask in range(1, 1 << N):
        supp = [x for x in range(N) if (mask >> x) & 1]
        S = len(supp)
        if S & (S - 1):
            continue
        for vals in itertools.product(range(4), repeat=S - 1):
            z = dict(zip(supp, (0,) + vals))
            if is_stabilizer(supp, z):
                out.add(tuple(z.get(x, -1) for x in range(N)))
    return sorted(out)


def main():
    st = all_states(2)
    print("number of rays on 2 qubits:", len(st))
    reps = [(0, -1, -1, -1), (0, 0, -1, -1), (0, 0, 0, 0)]  # delta_00, 1_{x1=0}, all-ones
    for M in (2, 3):
        hist = {}
        best = None
        for r in reps:
            others = [s for s in st if s != r]
            for comb in itertools.combinations(others, M - 1):
                states = [list(r)] + [list(c) for c in comb]
                if rank_gq(states) < M:
                    continue
                res = sigma_and_amax(states)
                a = res["amax"]
                hist[a] = hist.get(a, 0) + 1
                if best is None or a > best[0]:
                    best = (a, res["exps"], res["nsigma"], states)
        print("M=%d histogram %s best %s" % (M, dict(sorted(hist.items())), best), flush=True)


if __name__ == "__main__":
    main()
