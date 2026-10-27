"""10-word search for u^{(x)6}, sub-case "every column has multiplicities
<= 2", coincidence-free chain.

Kill a doubled letter p in column 1: 8 words U8 on 5 qubits (columns <= 2).
Kill a doubled letter q in U8's first column: 6 words U6 on 4 qubits.
Kill a doubled letter r in U6's first column (if any): 4 words on 3 qubits,
necessarily a Latin k=3 solution.  Going up, every step is a +2 extension
with forced coefficients as long as (a) the killed words leave distinct
tails and (b) the smaller set is linearly independent.

This script enumerates exactly that chain (Latin-3 -> U6 -> U8 -> S) with
the symmetry reductions used elsewhere.  Variants with coincident tails
(pencils) or with a U6 whose first column has six distinct letters are NOT
covered; see README.
"""

from __future__ import annotations

import json
import os
import sys
import time

import numpy as np

import hword as H
import latin_search as L
import rank3 as R

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")


def independent(S: tuple[str, ...]) -> bool:
    M = np.stack([H.word_vector(w) for w in S], axis=1)
    return np.linalg.matrix_rank(M, tol=1e-9) == len(S)


def level(reps: list[tuple[str, ...]], size: int, label: str) -> list[tuple[str, ...]]:
    t0 = time.time()
    out: list[tuple[str, ...]] = []
    dep = 0
    for T in reps:
        if not independent(T):
            dep += 1
            continue
        for p in "0+-":
            out += [s for s in R.extend_by_n(T, p, 2, max_mult=2) if len(s) == size]
    can = L.dedup(out)
    print(f"{label}: {len(reps)} inputs ({dep} dependent, skipped) -> {len(out)} sets, {len(can)} up to symmetry, {time.time()-t0:.0f}s", flush=True)
    return can


def main() -> None:
    lat = json.load(open(os.path.join(RES, "latin_solutions.json")))
    reps3 = [tuple(s) for s in lat["3"]]
    u6 = level(reps3, 6, "U6 (4 qubits, 6 words)")
    json.dump([list(s) for s in u6], open(os.path.join(RES, "np2_u6.json"), "w"), indent=1)
    u8 = level(u6, 8, "U8 (5 qubits, 8 words)")
    json.dump([list(s) for s in u8], open(os.path.join(RES, "np2_u8.json"), "w"), indent=1)
    s10 = level(u8, 10, "S (6 qubits, 10 words)")
    json.dump([list(s) for s in s10], open(os.path.join(RES, "np2_s10.json"), "w"), indent=1)
    for s in s10[:10]:
        c, res = H.exact_coefs(s, H.u_power(6))
        print("  ", s, f"res={res:.1e} maxc={max(abs(c)):.2f}", H.multiplicity_profile(s))


if __name__ == "__main__":
    main()
