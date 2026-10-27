"""Exact search for 9-word decompositions of u^{(x)6}.

Facts used (see README): W_5 = 6 with the Vandermonde solution unique up to
symmetry; W_6 >= 9 because no 8-word solution exists (extend_search).  A
9-word solution S has column multiplicities <= 3.

Case (i): some column (WLOG column 1) has a tripled letter p.  Killing p
         leaves the Vandermonde solution, so S is a +3 extension of it.
Case (ii): every column has multiplicities <= 2.  Kill a doubled letter p in
         column 1: T' is a 7-word 5-qubit spanning set with column
         multiplicities <= 2; T' itself has a doubled letter q in column 1
         and killing it leaves a Latin k=4 solution, so T' is a +2 extension
         of a Latin k=4 representative.  If T' is linearly independent its
         coefficients are forced and S is a +2 extension of T'.

Both cases reduce to extend_by_n with the symmetry reductions
p, q in {0, +, -} and canonical T.
"""

from __future__ import annotations

import json
import sys
import time

import numpy as np

import hword as H
import latin_search as L
import rank3 as R

VAND5 = ("+++++", "-----", "00000", "11111", "iiiii", "jjjjj")


import os

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")


def out(name: str) -> str:
    return os.path.join(RES, name)


def main() -> None:
    t0 = time.time()
    lat = json.load(open(out("latin_solutions.json")))
    reps4 = [tuple(s) for s in lat["4"]]
    reps5 = [tuple(s) for s in lat["5"]]
    assert reps5 == [VAND5]

    # case (i)
    sols_i: list[tuple[str, ...]] = []
    for p in "0+-":
        sols_i += R.extend_by_n(VAND5, p, 3, max_mult=3, verbose=True)
    can_i = L.dedup(sols_i)
    print(f"case (i): {len(sols_i)} solutions, {len(can_i)} up to symmetry, {time.time()-t0:.0f}s", flush=True)
    for s in can_i:
        c, res = H.exact_coefs(s, H.u_power(6))
        print("  ", s, f"res={res:.1e} maxc={max(abs(c)):.2f}", H.multiplicity_profile(s))
    json.dump([list(s) for s in can_i], open(out("w6_case_i.json"), "w"), indent=1)

    # case (ii): 7-word 5-qubit spanning sets
    t1 = time.time()
    T7: list[tuple[str, ...]] = []
    for T in reps4:
        for q in "0+-":
            T7 += R.extend_by_n(T, q, 2, max_mult=2)
    T7 = [s for s in T7 if len(s) == 7]
    can7 = L.dedup(T7)
    dep = [s for s in can7 if np.linalg.matrix_rank(np.stack([H.word_vector(w) for w in s], 1), tol=1e-9) < 7]
    print(
        f"case (ii): {len(T7)} seven-word 5-qubit sets, {len(can7)} up to symmetry, "
        f"{len(dep)} linearly dependent, {time.time()-t1:.0f}s",
        flush=True,
    )
    json.dump([list(s) for s in can7], open(out("t7_sets.json"), "w"), indent=1)
    sols_ii: list[tuple[str, ...]] = []
    for idx, T in enumerate(can7):
        if T in dep:
            print("  skipping dependent T'", T)
            continue
        for p in "0+-":
            sols_ii += R.extend_by_n(T, p, 2, max_mult=2)
        if idx % 10 == 0:
            print(f"  T' {idx}/{len(can7)} done, {len(sols_ii)} found so far, {time.time()-t1:.0f}s", flush=True)
    can_ii = L.dedup(sols_ii)
    print(f"case (ii): {len(sols_ii)} solutions, {len(can_ii)} up to symmetry, {time.time()-t1:.0f}s", flush=True)
    for s in can_ii:
        c, res = H.exact_coefs(s, H.u_power(6))
        print("  ", s, f"res={res:.1e} maxc={max(abs(c)):.2f}", H.multiplicity_profile(s))
    json.dump([list(s) for s in can_ii], open(out("w6_case_ii.json"), "w"), indent=1)
    print(f"total {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
