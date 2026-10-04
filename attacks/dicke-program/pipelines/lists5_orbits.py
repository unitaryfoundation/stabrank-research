"""The orbit-reduced item lists of the rank-5 exclusion at D(7,2)
(RANK5_DESIGN.md, section 9).

    python lists5_orbits.py D72 [--group Gp] [--write]

Builds data/lists5_D72_orbits_<group>.json with the schema of
data/lists5_D72.json (lists5.py merge), except that the class-B and
class-C lists hold one representative per orbit of the group (the
canonical representatives of orbits5.py, data/orbits5_D72_<group>.npz),
and a field "orbit_reduction" records the group (symmetry5.py: order,
generators' sha256), the representatives' sha256, the original list's
counts and sha256, and the orbit sizes. The hidden-stage base lists
(H4, H3, H2) and the flat tables are rebuilt exactly as in lists5.merge
from the census and degenerate files. partition5.py --lists and
LISTS5_FILE select the file; the partition records it.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from lists5 import load_census, depth_of, flat_tables, DATA, N1, enumerator  # noqa: E402
from degenerate_lists import sha256_json  # noqa: E402
from orbits5 import ROUTES  # noqa: E402

PATTERN = {11: "2,1,1,1", 12: "2,2,1", 13: "3,1,1", 14: "3,2", 15: "4,1"}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("which", choices=["D72"])
    ap.add_argument("--group", default="Gp", choices=["G", "Gp"])
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args(argv[1:])
    t0 = time.time()
    E = enumerator(a.which)
    c4, c3 = load_census(a.which, 4), load_census(a.which, 3)
    deg = json.load(open(os.path.join(DATA, f"degenerate_{a.which}.json")))
    covers4 = [tuple(c) for c in c4["covers"]]
    covers3 = [tuple(c) for c in c3["covers"]]
    covers2 = [tuple(c) for c in deg["covers2"]]
    dep4 = [tuple(c) for c in deg["dependent4"]]
    dep3 = [tuple(c) for c in deg["dependent3"]]
    z = np.load(os.path.join(DATA, f"orbits5_{a.which}_{a.group}.npz"))
    reps, stab, kap, rmask, order = z["reps"], z["stabilizer"], z["kappa"], z["routes"], int(z["group_order"])
    sym = np.load(os.path.join(DATA, f"symmetry5_{a.which}.npz"))
    gens = sym["G_generators"] if a.group == "G" else sym["Gp_generators"]
    assert int(sym["G_order"] if a.group == "G" else sym["Gp_order"]) == order
    isB = kap < 10
    orderB = np.lexsort(reps[isB].T[::-1])
    orderC = np.lexsort(reps[~isB].T[::-1])
    repsB, kapB, stabB, maskB = reps[isB][orderB], kap[isB][orderB], stab[isB][orderB], rmask[isB][orderB]
    repsC, kapC, stabC = reps[~isB][orderC], kap[~isB][orderC], stab[~isB][orderC]
    assert all(len(set(r)) == 5 for r in repsB.tolist()[:1000]) and all(len(set(r)) < 5 for r in repsC.tolist()[:1000])
    routes_of = lambda m: "+".join(r for i, r in enumerate(ROUTES) if m >> i & 1)  # noqa: E731
    by_route = {}
    for m in maskB.tolist():
        by_route[routes_of(m)] = by_route.get(routes_of(m), 0) + 1
    depth4 = {tuple(c): depth_of(v) for c, v in zip(c4["covers"], c4["valuations"])}
    depth3 = {tuple(c): depth_of(v) for c, v in zip(c3["covers"], c3["valuations"])}
    flats = flat_tables()
    original = None
    opath = os.path.join(DATA, f"lists5_{a.which}.json")
    if os.path.exists(opath):                       # the 2.6 GB original: read only its hash and counts at byte level
        raw = open(opath, "rb").read()
        i = raw.rindex(b'"counts": ')
        j = raw.index(b"}, ", i)
        depth = 0
        for k in range(i + len(b'"counts": '), len(raw)):
            depth += raw[k] == ord("{")
            depth -= raw[k] == ord("}")
            if depth == 0:
                j = k + 1
                break
        counts = json.loads(raw[i + len(b'"counts": '):j])
        m = raw.index(b'"sha256": "', j)
        original = {"sha256": raw[m + 11:m + 75].decode(), "counts": counts}
    rec = {"which": a.which, "base": "D(4,2)", "N": E.N, "n1": N1, "rank": 5,
           "inputs": {"census5_4_content_sha256": c4["content_sha256"], "census5_3_content_sha256": c3["content_sha256"],
                      "degenerate_sha256": deg["sha256"], "orbits5": f"orbits5_{a.which}_{a.group}.npz",
                      "original_lists5": original},
           "orbit_reduction": {"group": a.group, "group_order": order, "n_generators": int(len(gens)),
                               "generators_sha256": hashlib.sha256(np.ascontiguousarray(gens, dtype=np.int32).tobytes()).hexdigest(),
                               "state_orbits": int(sym["state_orbits_G"] if a.group == "G" else sym["state_orbits_Gp"]),
                               "representatives_sha256": hashlib.sha256(np.ascontiguousarray(reps, dtype=np.int32).tobytes()).hexdigest(),
                               "B_orbit_sizes": (order // stabB).tolist(), "C_orbit_sizes": (order // stabC).tolist(),
                               "B_covers_in_orbits": int((order // stabB).sum()), "C_multisets_in_orbits": int((order // stabC).sum()),
                               "soundness": "RANK5_DESIGN.md section 9.2: every element of the group lifts to a Clifford "
                                            "symmetry of delta_{7,2} that preserves the slice decomposition and acts on the "
                                            "base cover by the element, so one base cover per orbit decides the class"},
           "B": {"covers": repsB.tolist(), "kappa": kapB.astype(int).tolist(),
                 "by_route": by_route,
                 "by_kappa": {str(k): int(v) for k, v in zip(*np.unique(kapB, return_counts=True))}},
           "C": {"covers": repsC.tolist(), "pattern": [PATTERN[int(k)] for k in kapC],
                 "by_pattern": {PATTERN[int(k)]: int(v) for k, v in zip(*np.unique(kapC, return_counts=True))}},
           "H4": {"independent": [list(c) for c in covers4], "independent_depth": [depth4[c] for c in covers4],
                  "dependent": [list(c) for c in dep4], "repeated": deg["repeated4"],
                  "cancelling_pairs": deg["cancelling_pairs"]},
           "H3": {"independent": [list(c) for c in covers3], "independent_depth": [depth3[c] for c in covers3],
                  "dependent": [list(c) for c in dep3], "repeated": deg["repeated3"]},
           "H2": {"covers": [list(c) for c in covers2]},
           "flats": flats}
    counts = {"B": len(repsB), "C": len(repsC),
              "H4": len(covers4) + len(dep4) + len(deg["repeated4"]) + len(deg["cancelling_pairs"]),
              "H4_independent_depth_ge2": sum(1 for c in covers4 if depth4[c] >= 2),
              "H3": len(covers3) + len(dep3) + len(deg["repeated3"]),
              "H3_independent_depth_ge2": sum(1 for c in covers3 if depth3[c] >= 2), "H2": 6,
              "flat_orbits": {k: len(v) for k, v in flats.items() if k in ("H4", "H3", "H2", "P3", "P2")}}
    rec["counts"] = counts
    rec["sha256"] = sha256_json(rec)
    rec["seconds"] = time.time() - t0
    print(f"B {counts['B']} representatives ({by_route}; kappa {rec['B']['by_kappa']}) of "
          f"{rec['orbit_reduction']['B_covers_in_orbits']} covers; C {counts['C']} ({rec['C']['by_pattern']}) of "
          f"{rec['orbit_reduction']['C_multisets_in_orbits']}; H4 {counts['H4']}; H3 {counts['H3']}; group {a.group} "
          f"order {order}; original {original and original['counts'].get('B')} / {original and original['counts'].get('C')}; "
          f"sha256 {rec['sha256'][:16]}")
    if a.write:
        path = os.path.join(DATA, f"lists5_{a.which}_orbits_{a.group}.json")
        with open(path, "w") as f:
            json.dump(rec, f)
        print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
