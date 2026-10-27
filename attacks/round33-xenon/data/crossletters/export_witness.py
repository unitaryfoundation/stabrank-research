"""Write the exact decomposition found by rank_ilp.py as a submission file.

rank_ilp.py stores, for every letter set whose exact re-fit passed, the
witness terms (k, x0, W, Q, l) in the repository frame and the exact
coefficients as sympy strings. This turns one of them into the bounds/
schema (schema_version 0.1, direction upper) under witnesses/, so that

    uv run --extra challenge python verify_challenge/stabrank_verify.py \
        experiments/crossletters/witnesses/<file>.json

re-verifies it in exact arithmetic. Nothing is written into bounds/.

Usage (from the repository root):

    uv run --extra challenge python experiments/crossletters/export_witness.py \
        results/rank_8_dict.json --set dict --target H [--out witnesses/x.json]
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("result", help="rank_*.json written by rank_ilp.py")
    ap.add_argument("--set", default=None, help="letter-set tag inside the file (default: first)")
    ap.add_argument("--target", default="H")
    ap.add_argument("--out", default=None)
    ap.add_argument("--method", default="")
    a = ap.parse_args(argv[1:])
    path = a.result if os.path.isabs(a.result) else os.path.join(HERE, a.result)
    with open(path) as f:
        recs = json.load(f)
    rec = next((r for r in recs if a.set is None or r["set"] == a.set), None)
    if rec is None:
        print(f"no letter set {a.set!r} in {path}")
        return 1
    r = rec[a.target]
    if "witness" not in r:
        print(f"no exact witness stored for set {rec['set']} target {a.target}")
        return 1
    n = rec["n"]
    rank = len(r["witness"]["terms"])
    sub = {
        "schema_version": "0.1", "orbit": "qubit_H", "m": n, "direction": "upper",
        "rank": rank, "witness": r["witness"],
        "provenance": {
            "author": "experiments/crossletters (cross-letter census)",
            "reference": "",
            "method": a.method or (f"ILP over the letter set {rec['set']} ({rec['n_letters']} "
                                   f"stabilizer states), Galois split E_n / O_n, exact re-fit; "
                                   f"status {r['message']}"),
            "date": datetime.date.today().isoformat(),
            "github": [],
        },
        "notes": f"Letters: {r.get('letters', [])}. ILP wall time {r['wall_s']}s, "
                 f"proved optimal over the set: {r['proved']}.",
    }
    out = a.out or os.path.join(HERE, "witnesses", f"qubit_H-m{n}-upper-{rank}-{rec['set']}.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write(json.dumps(sub, indent=2) + "\n")
    print(f"written {out}: n={n} rank {rank}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
