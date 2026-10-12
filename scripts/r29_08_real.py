#!/usr/bin/env python3
"""Round 29 route 08: which of route 06's witness decompositions are real (every piece +-1-valued
on its support, every coefficient real), and the F2 kernel dimension of their supports
(Lemma A.1: = number of nonzero invariant factors of L_V/L_B).

LAPTOP ONLY: reads the private witnesses through scripts/r29_06_layer.py; prints numbers only.
Usage: r29_08_real.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_06_layer import CELLS, ROOT, parse_json, parse_lean, term_vector, validate  # noqa: E402
from r29_08_web import f2_kernel  # noqa: E402

for name, (k, path) in CELLS.items():
    p = os.path.join(ROOT, path)
    n, terms, coeffs = (parse_json if p.endswith(".json") else parse_lean)(p)
    states = [term_vector(n, *t) for t in terms]
    validate(n, k, states, coeffs)
    real_pieces = all(set(int(v) for v in s if v >= 0) <= {0, 2} for s in states)
    real_coeffs = all(c[1] == 0 for c in coeffs)
    masks = [sum(1 << x for x in range(1 << n) if s[x] >= 0) for s in states]
    print("%-6s M=%d real pieces: %s, real coefficients: %s, dim F2-kernel of supports: %d" % (
        name, len(states), real_pieces, real_coeffs, len(f2_kernel(masks))), flush=True)
