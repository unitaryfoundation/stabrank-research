"""Validation of sep.drops_compressed against the stored analysis records at (3,3),
(3,4), (4,4) (all orbit representatives), a direct comparison with
sr.separability_drops on a few representatives, and the term-structure statistics
across the cut L | R on the complete lists: point terms, product terms, terms with an
L-local (R-local) Pauli symmetry with nonzero X-part. Also checks the two general
bounds of REPORT.md (Propositions 1 and 2) on every orbit.
Writes structure_complete_cells.json.
"""
import sys, os, json, time
from collections import Counter
import numpy as np
import sep
from sep import sr

GAMMA = {(1, 3): 2, (1, 4): 2, (3, 1): 2, (3, 2): 2, (2, 4): 2, (4, 2): 2, (3, 3): 3, (3, 4): 4, (4, 4): 4}
CELLS = [((3, 3), "list_gg_2_2_rank3.json", "analysis_psi33.json"),
         ((3, 4), "oneup_gg_2_3.json", "analysis_psi34.json"),
         ((4, 4), "avlift_oneup_gg_3_3.json", "analysis_psi44.json")]

out = {"cells": []}
for (a, b), lst, ana in CELLS:
    t0 = time.time()
    rec, decs = sep.load_list(os.path.join(sr.RESULTS, lst))
    A = json.load(open(os.path.join(sr.RESULTS, ana)))
    assert A["count"] == len(decs)
    capL = GAMMA[(a, b)] - GAMMA[(a - 2, b)]
    capR = GAMMA[(a, b)] - GAMMA[(a, b - 2)]
    mism = 0
    rows = []
    prof = Counter()
    for row in A["rows"]:
        terms = decs[row["representative"]]
        d = sep.drops_compressed(terms, a, b)
        s = row["drops"]
        if (d["drop_L"], d["killed_L"], d["drop_R"], d["killed_R"], d["largest_c"]) != \
                (s["drop_L"], s["killed_L"], s["drop_R"], s["killed_R"], s["largest_c"]):
            mism += 1
            print("MISMATCH", (a, b), row["orbit"], d, s)
        assert 1 <= d["drop_L"] <= capL and 1 <= d["drop_R"] <= capR, "Proposition 1 or 2 violated"
        ls = [sep.local_stats(t, a, b) for t in terms]
        st = {"orbit": row["orbit"], "size": row["size"], "drop_L": d["drop_L"], "drop_R": d["drop_R"],
              "L_point": sum(x["L_points"] == 1 for x in ls),
              "L_local_X": sum(x["L_local_X"] for x in ls),
              "R_point": sum(x["R_points"] == 1 for x in ls),
              "R_local_X": sum(x["R_local_X"] for x in ls),
              "product": sum(x["product"] for x in ls),
              "L_entangled_no_local_X": sum((x["L_points"] > 1 and not x["L_local_X"]) for x in ls)}
        rows.append(st)
        prof[(st["L_point"], st["L_local_X"], st["L_entangled_no_local_X"], st["product"], st["drop_L"])] += row["size"]
    # direct comparison with the original routine on up to three representatives
    direct = 0
    for row in A["rows"][:3]:
        terms = decs[row["representative"]]
        full = sep.to_uncompressed(terms, a, b)
        s2 = sr.separability_drops(full, a, b)
        d = sep.drops_compressed(terms, a, b)
        assert (s2["drop_L"], s2["killed_L"], s2["drop_R"], s2["killed_R"]) == (d["drop_L"], d["killed_L"], d["drop_R"], d["killed_R"])
        direct += 1
    n_all_product = sum(r["size"] for r in rows if r["product"] == GAMMA[(a, b)])
    n_H = sum(r["size"] for r in rows if r["L_entangled_no_local_X"] == 0)
    n_noX = sum(r["size"] for r in rows if r["L_local_X"] == 0)
    print(f"({a},{b}): {len(decs)} decompositions, {len(rows)} orbits, mismatches with stored analysis {mism}, "
          f"direct comparisons {direct}; caps (Prop 1) L {capL} R {capR}; all-product {n_all_product}, "
          f"hypothesis H (no L-entangled term without L-local X) {n_H}, no term with L-local X {n_noX} "
          f"({time.time() - t0:.0f}s)")
    print("   profile (L_point, L_local_X, L_entangled_no_local_X, product, drop_L): decompositions")
    for k, v in sorted(prof.items()):
        print("   ", k, v)
    out["cells"].append({"cell": [a, b], "count": len(decs), "orbits": len(rows), "mismatches": mism,
                         "cap_L": capL, "cap_R": capR, "all_product": n_all_product, "hypothesis_H": n_H,
                         "no_L_local_X": n_noX,
                         "profile": [[list(k), v] for k, v in sorted(prof.items())], "rows": rows})
out["sha256"] = sep.sha(out)
json.dump(out, open(os.path.join(sep.HERE, "structure_complete_cells.json"), "w"), indent=1)
print("written structure_complete_cells.json", out["sha256"][:16])
