#!/usr/bin/env python3
"""Round 30 route 15: two-strand sign chains (route 03's builder, scripts/r29_03_halving.py) in the
n-free cell closure: e_B = exponent of L_V/L_B (= a_max = 2(L+1) expected, S0663) against the exponent
of L_V in L_{B u cell}, cell = {s_l restricted to A_T : l in T, A_T nonempty} (no ladders, no new phases).
Usage: r30_15_chain.py L TRIALS SEED
"""
import itertools
import random
import sys

from r29_03_halving import build
from r30_15_zi import lattice_exponent
from r30_15_fam import PH


def to_vec(s):
    return [PH[int(c) % 4] if c >= 0 else (0, 0) for c in s]


def main(L, trials, seed, zero=1):
    rng = random.Random(seed)
    done = 0
    for _ in range(trials * 30):
        ch = build(L + 3, L, rng, bool(zero))
        if ch is None:
            continue
        st = ch["states"]
        sup = [frozenset(int(x) for x in range(len(s)) if s[x] >= 0) for s in st]
        mu = max(sum(1 for A in sup if x in A) for x in range(len(st[0])))
        inter = {}
        for k in range(1, mu + 1):
            for T in itertools.combinations(range(len(st)), k):
                S = frozenset.intersection(*[sup[l] for l in T])
                if S:
                    inter[T] = S
        B = [to_vec(s) for s in st]
        cell, seen = [], set()
        for T, S in inter.items():
            for l in T:
                v = [B[l][x] if x in S else (0, 0) for x in range(len(B[l]))]
                key = tuple(v)
                if key not in seen:
                    seen.add(key)
                    cell.append(v)
        pairs = [v for v in cell]  # all restrictions; also test pairwise-only below
        cell2 = []
        for T, S in inter.items():
            if len(T) <= 2:
                for l in T:
                    cell2.append([B[l][x] if x in S else (0, 0) for x in range(len(B[l]))])
        eB = lattice_exponent(B, B)
        e2 = lattice_exponent(B, B + cell2)
        eC = lattice_exponent(B, B + pairs)
        print("L=%d n=%d M=%d mu=%d N=%d  e_B=%s  e_cell(|T|<=2)=%s (%d)  e_cell=%s (%d)"
              % (L, ch["n"], len(B), mu, len(inter), eB, e2, len(cell2), eC, len(cell)), flush=True)
        done += 1
        if done >= trials:
            break


if __name__ == "__main__":
    main(*(int(a) for a in sys.argv[1:5]))
