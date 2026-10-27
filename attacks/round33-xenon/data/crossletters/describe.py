"""Describe the cross letters of a census by support flat and phase form.

For each dictionary cross letter (in_dict and not a product) print the flat
(k, x0, W) and the (l, Q) phase data, grouped by flat, with the Q matrix
summarized by its within-block and cross-block pattern.

Usage (from the repository root):

    uv run --extra challenge python experiments/crossletters/describe.py --case 8
"""

from __future__ import annotations

import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")


def q_pattern(term, n):
    """Q as a set of pairs of qubit coordinates when W is the standard basis
    or the even-parity basis (rows e_j + e_{n-1}); otherwise the raw rows."""
    k, W, Q = term["k"], term["W"], term["Q"]
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k) if Q[i][j]]
    # Name basis rows by their pivot qubit.
    piv = [next(c for c in range(n) if row[c]) for row in W]
    return [(piv[i], piv[j]) for i, j in pairs]


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", required=True)
    a = ap.parse_args(argv[1:])
    with open(os.path.join(RESULTS, f"census_{a.case}.json")) as f:
        d = json.load(f)
    n, n1 = d["n"], len(d["blocks"][0])
    cross = [s for s in d["states"] if s["in_dict"] and not s["product"]]
    groups = {}
    for s in cross:
        key = (s["k"], s["x0"], tuple(s["W"]))
        groups.setdefault(key, []).append(s)
    print(f"case {a.case}: {len(cross)} cross letters on {len(groups)} flats")
    for (k, x0, W), items in sorted(groups.items()):
        print(f"\nflat k={k} x0={x0} W={' '.join(W)}: {len(items)} letters")
        for s in items:
            t = s["term"]
            pairs = q_pattern(t, n)
            within = sum(1 for i, j in pairs if (i < n1) == (j < n1))
            across = sum(1 for i, j in pairs if (i < n1) != (j < n1))
            print(f"  l={t['l']}  |Q|={len(pairs)} (within-block {within}, cross-block {across})")
    # Which product letters, parity-projected, give the cross letters?
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
