"""Collect the census counts and every rank_*.json into one markdown table
and a JSON digest (results/summary.json), for the README.

Usage (from the repository root):

    uv run --extra challenge python experiments/crossletters/summarize.py
"""

from __future__ import annotations

import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

KNOWN = {8: {"products": 15, "board": 12, "goal": 8}, 10: {"products": 18, "board": 18, "goal": 15}}


def census_rows():
    rows = []
    for case in ("8", "10"):
        p = os.path.join(RESULTS, f"census_{case}.json")
        if not os.path.exists(p):
            continue
        with open(p) as f:
            d = json.load(f)
        cross = [s for s in d["states"] if s["in_dict"] and not s["product"]]
        by_k = {}
        for s in cross:
            by_k[s["k"]] = by_k.get(s["k"], 0) + 1
        rows.append({
            "n": d["n"], "dict_dim": d["dict_dim"],
            "invariant_subspaces": d["n_invariant_subspaces"], "invariant_flats": d["n_invariant_flats"],
            "states": d["n_states_up_to_phase"], "exact": d["n_exact"],
            "exact_products": d["n_exact_product"], "in_dict": d["n_dict"],
            "dict_products": d["n_dict_product"], "cross": d["n_dict"] - d["n_dict_product"],
            "cross_by_k": by_k, "parity_proj_stab": d["n_parity_proj_stabilizer"],
            "time_s": d["time_s"],
        })
    return rows


def rank_rows():
    rows = []
    for p in sorted(glob.glob(os.path.join(RESULTS, "rank_*.json"))):
        with open(p) as f:
            recs = json.load(f)
        for rec in recs:
            for target in ("H", "E", "O"):
                if target not in rec:
                    continue
                r = rec[target]
                rows.append({
                    "file": os.path.basename(p), "n": rec["n"], "set": rec["set"],
                    "n_letters": rec["n_letters"], "target": target,
                    "rank": r.get("rank"), "proved": r.get("proved"),
                    "dual_bound": r.get("dual_bound"), "status": r.get("message"),
                    "wall_s": r.get("wall_s"), "exact": r.get("exact"),
                    "letters": r.get("letters"), "rows": r.get("rows"),
                })
    return rows


def main(argv):
    cen = census_rows()
    rk = rank_rows()
    lines = ["## Census", "",
             "| n | dict dim | inv. subspaces | inv. flats | invariant states | exact | products | in dict | dict products | cross | cross by k | parity proj. stab | time (s) |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for c in cen:
        lines.append(f"| {c['n']} | {c['dict_dim']} | {c['invariant_subspaces']} | {c['invariant_flats']} | "
                     f"{c['states']} | {c['exact']} | {c['exact_products']} | {c['in_dict']} | {c['dict_products']} | "
                     f"{c['cross']} | {c['cross_by_k']} | {c['parity_proj_stab']} | {c['time_s']} |")
    lines += ["", "## Ranks", "",
              "| n | letter set | L | target | rank | status | dual bound | exact re-fit | eq. rows | wall (s) |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(rk, key=lambda r: (r["n"], r["set"], r["target"])):
        status = "optimal (proved)" if r["proved"] else (r["status"] or "no solution")
        db = "" if r["dual_bound"] is None else f"{r['dual_bound']:.3f}"
        ex = "" if r["exact"] is None else ("PASS" if r["exact"] else "FAIL")
        lines.append(f"| {r['n']} | {r['set']} | {r['n_letters']} | {r['target']} | {r['rank']} | {status} | "
                     f"{db} | {ex} | {r['rows']} | {r['wall_s']} |")
    text = "\n".join(lines) + "\n"
    with open(os.path.join(RESULTS, "summary.md"), "w") as f:
        f.write(text)
    with open(os.path.join(RESULTS, "summary.json"), "w") as f:
        json.dump({"census": cen, "ranks": rk}, f, indent=1)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
