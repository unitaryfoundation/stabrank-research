"""Independent control for the bottom-up Latin enumeration at k = 3: test
every 4-subset of the 216 three-qubit words whose three columns consist of
distinct letters (the only candidates allowed by the restriction lemma)
and compare the set of solutions, up to symmetry, with
results/latin_solutions.json.
"""

from __future__ import annotations

import itertools
import json
import os
import time

import latin_search as L

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")


def main() -> None:
    t0 = time.time()
    words = ["".join(t) for t in itertools.product(L.LET, repeat=3)]
    cands = []
    for quad in itertools.combinations(words, 4):
        if all(len({w[j] for w in quad}) == 4 for j in range(3)):
            cands.append(tuple(sorted(quad)))
    print(f"{len(cands)} Latin 4-subsets, {time.time()-t0:.0f}s", flush=True)
    sols = L.filter_solutions(cands, 3)
    can = L.dedup(sols)
    ref = {tuple(s) for s in json.load(open(os.path.join(RES, "latin_solutions.json")))["3"]}
    print(f"brute force: {len(sols)} Latin solutions, {len(can)} up to symmetry ({time.time()-t0:.0f}s)")
    print("matches bottom-up canonical list:", set(can) == ref, "| brute minus ref:", set(can) - ref, "| ref minus brute:", ref - set(can))
    json.dump({"n_candidates": len(cands), "n_solutions": len(sols), "canonical": [list(s) for s in can], "matches": set(can) == ref},
              open(os.path.join(RES, "bruteforce_latin3.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
