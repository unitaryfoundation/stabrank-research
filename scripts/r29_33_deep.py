#!/usr/bin/env python3
"""Round 29 route 33: referee checks of S1144 (n = 5, 7 deep decompositions) and of the
S1142 glued instances (chain L = 1 at n = 7, V4 cell at n = 6), all with own builders.
Usage: r29_33_deep.py n5 n7 chain1n7 v4n6 [nobrute]"""
import sys
from fractions import Fraction as Fr

from r29_33_build import (pc, flat_pts, char_family, residual_pairs, quad_from_Q, poly,
                          layer2)
from r29_33_core import mismatches, report, val_q
from r29_33_glue import chain_gadget, v4_gadget, glue

# route 27, Computed 4.2 (route file, n = 5): A = F_2^5, cell {q1 = 0, q2 = 1}
Q5 = [poly([(0, 3), (1,), (1, 2), (1, 4), (2, 3), (4,)], 1),
      poly([(0,), (1,), (2, 3), (2, 4), (3,), (4,)], 1)]
# route 27, first DEEP line of ~/stabrank-research/logs/r29_27_deep_n7E.log (A = E_7, mask 2)
Q7a = [[0, 0, 1, 1, 1, 1, 1], [0, 0, 0, 1, 1, 0, 1], [0, 0, 0, 1, 1, 1, 1], [0, 0, 0, 1, 0, 1, 0],
       [0, 0, 0, 0, 1, 1, 0], [0, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 1]]
Q7b = [[1, 1, 1, 0, 1, 1, 0], [0, 1, 0, 0, 1, 0, 0], [0, 0, 0, 1, 0, 0, 1], [0, 0, 0, 0, 0, 1, 1],
       [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0]]
# first DEEP line of r29_27_deep_n6F.log (A = F_2^6, mask 2, c = [0, 1])
Q6a = [[1, 1, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 1, 1], [0, 0, 0, 0, 1, 1],
       [0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0]]
Q6b = [[0, 0, 1, 1, 1, 1], [0, 1, 0, 0, 1, 0], [0, 0, 0, 1, 0, 1], [0, 0, 0, 0, 0, 1],
       [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0]]
# first DEEP line of r29_27_deep_n8E.log (A = E_8, mask 2, c = [1, 1])
Q8a = [[0, 0, 0, 1, 1, 0, 0, 1], [0, 0, 0, 1, 1, 1, 0, 0], [0, 0, 0, 1, 1, 0, 0, 1],
       [0, 0, 0, 1, 0, 1, 1, 0], [0, 0, 0, 0, 1, 1, 1, 0], [0] * 8, [0, 0, 0, 0, 0, 0, 0, 1],
       [0, 0, 0, 0, 0, 0, 0, 1]]
Q8b = [[0, 0, 1, 1, 0, 0, 0, 1], [0, 1, 0, 0, 1, 1, 1, 0], [0, 0, 0, 1, 0, 0, 0, 1],
       [0, 0, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 1, 1, 1, 0], [0, 0, 0, 0, 0, 1, 1, 1],
       [0, 0, 0, 0, 0, 0, 1, 0], [0] * 8]


def single_flat(n, A, qs, C):
    cell = [x for x in A if tuple(q(x) for q in qs) in C]
    edges = sum(1 for x in cell if pc(x) == 2)
    print("   cell: %d points, %d edges of %d, %d extras" %
          (len(cell), edges, n * (n - 1) // 2, len(cell) - edges), flush=True)
    st, co = char_family(n, A, qs, C)
    st, co, res = residual_pairs(n, st, co, layer2)
    print("   %d character pieces + %d residual points in %d small states" %
          (len(st) - (len(res) + 1) // 2, len(res), (len(res) + 1) // 2), flush=True)
    return n, st, co, layer2


def case(name):
    if name == "n5":
        return single_flat(5, list(range(32)), Q5, [(0, 1)])
    if name == "n7":
        A = flat_pts(0, [3, 5, 9, 17, 33, 65])
        return single_flat(7, A, [quad_from_Q(Q7a, 1), quad_from_Q(Q7b, 1)], [(1, 0)])
    if name == "n6":
        return single_flat(6, list(range(64)), [quad_from_Q(Q6a, 0), quad_from_Q(Q6b, 1)],
                           [(1, 0)])
    if name == "n8":
        A = flat_pts(0, [3, 5, 9, 17, 33, 65, 129])
        return single_flat(8, A, [quad_from_Q(Q8a, 1), quad_from_Q(Q8b, 1)], [(1, 0)])
    if name == "chain1":
        a, st, co, Z = chain_gadget()
        return a, st, co, (lambda x, P=set(Z): 1 if x in P else 0)
    if name == "v4cell":
        a, st, co, P = v4_gadget()
        return a, st, co, (lambda x, P=set(P): 1 if x in P else 0)
    if name == "chain1n7":
        return glue(7, "chain1")
    if name == "v4n6":
        return glue(6, "v4")
    raise ValueError(name)


if __name__ == "__main__":
    brute = "nobrute" not in sys.argv
    for name in [w for w in sys.argv[1:] if w != "nobrute"]:
        print(name + ":", flush=True)
        n, st, co, tg = case(name)
        bad = mismatches(st, co, tg)
        pres = max(0, -min(val_q(c) for c in co))
        print("   n=%d pieces=%d mismatches=%d presented_depth=%d" % (n, len(st), bad, pres),
              flush=True)
        assert bad == 0
        r = report(st, tg, brute)
        print("   K=%d |Sigma|=%d exps=%s exps_B=%s e_min(brute over %s bases)=%s" %
              (r["K"], r["nsigma"], r["exps"], r["exps_B"], r.get("nbases"), r.get("emin")),
              flush=True)
