"""Long MILP runs for flagged dictionaries and the JSON of the result.

Rebuilds a candidate of m56_candidates.py by name, lists its letters, runs
R_1 and R_2 (and optionally R_3) with a long time limit, and writes
results/flagged_<slug>.json with the letters as repository-frame witness
terms, the words and the Galois-split coefficients, in the format
check_decomposition.py reads.

Usage: flagged_r2.py --m M --name NAME [--time-limit S] [--k 2] [--random R]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import indecomp as ic  # noqa: E402
import m56_candidates as mc  # noqa: E402


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--k", type=int, default=2)
    ap.add_argument("--time-limit", type=float, default=1800.0)
    ap.add_argument("--random", type=int, default=8)
    ap.add_argument("--out", default=os.path.join(HERE, "results"))
    a = ap.parse_args(argv[1:])
    cands = dict(mc.build_candidates(a.m, a.random))
    vecs = cands[a.name]
    m = a.m
    L = mc.letters_of(vecs, m)
    v = ic.target_T(m)
    comp = ic.components(L, v)
    print(f"{a.name}: {L.shape[0]} letters, rank {comp['rank']}, s {comp['s']}, "
          f"component sizes {[len(c) for c in comp['comps']]}", flush=True)
    t0 = time.time()
    r1 = ic.R1(L, m, time_limit=600)
    print(f"R1 = {r1['rank']} (proven {r1['proven']}) in {time.time() - t0:.0f}s", flush=True)
    t0 = time.time()
    rk = ic.Rk(L, m, a.k, time_limit=a.time_limit, verbose=False)
    print(f"R{a.k}: incumbent {rk['rank']}, dual bound {rk['lower']}, proven {rk['proven']}, "
          f"status {rk['status']} ({rk['message']}) in {time.time() - t0:.0f}s", flush=True)
    rec = {
        "m": m, "name": a.name, "frame": "letters as (k, x0, W, Q, l) terms in the repository's qubit_H frame; "
        "coefficients in the T frame Galois split (see check_decomposition.py)",
        "n_letters": int(L.shape[0]), "rank": comp["rank"], "s": comp["s"],
        "letters": [ic.witness_term(x, m) for x in L],
        "R1": {"rank": r1["rank"], "proven": r1["proven"], "support": r1.get("support")},
        f"R{a.k}": {"rank": rk["rank"], "dual_bound": rk["lower"], "proven": rk["proven"],
                    "words": [list(w) for w in rk.get("words", [])],
                    "coeffs": [[float(x.real), float(x.imag), float(y.real), float(y.imag)]
                               for x, y in zip(rk.get("a", []), rk.get("b", []))]},
    }
    if a.k == 2:
        rec["R2"] = rec.pop("R2")
    slug = re.sub(r"[^A-Za-z0-9]+", "_", a.name).strip("_")
    path = os.path.join(a.out, f"flagged_{slug}_R{a.k}.json")
    with open(path, "w") as f:
        json.dump(rec, f)
    print("written", path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
