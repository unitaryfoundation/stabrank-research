"""First-point statistics of class-B (and class-C) orbit representatives
(RANK5_DESIGN.md, section "Perlmutter route").

    python firstpoint5.py D72 [--group Gp] [--count K] [--seed S] [--part i/n] [--classes B,C]
    python firstpoint5.py D72 --check          # the 94 measured items against their records

For K representatives per route drawn from data/orbits5_D72_<group>.npz, the
exact mod-65521 count of solutions of the first processed slice equation
(the weight-one point 4 = 100 of the interleaved order of hidden_match.py)
over all option combinations of the five terms with the kappa <= 2
coefficient family, through the compiled filter cpp5/point_filter.cpp.
An item whose count is zero is dead at the first point (the slice matcher
then costs about 20 s in the dense solve); an item with a nonzero count
is the expensive kind (hundreds of seconds, NOTES 8.15). The record
results/D72_rank5/orbits/firstpoint5_D72_<group>_<seed>[_part].json keeps
per item the route, kappa, stabilizer order, the count, and the seconds,
and per route the alive fraction and the mean count; --check runs the 94
measured items and compares the counts with the first entry of
"solutions" in their measurement records.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "verify_challenge"))
sys.path.insert(0, HERE)

import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402
import hidden_match as hm  # noqa: E402
import point_filter as pf  # noqa: E402
from orbits5 import ROUTES, RESULTS, DATA  # noqa: E402

FIRST_POINT = hm.INTERLEAVED_ORDER[0][0]


def count_first(HM, cover):
    fam = HM.initial_family(tuple(int(u) for u in cover), 0)
    if fam is None:
        return None, None
    n, _ = pf.count(HM, cover, fam, FIRST_POINT, cap=1)
    return n, fam.kappa


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("which", choices=["D72"])
    ap.add_argument("--group", default="Gp", choices=["G", "Gp"])
    ap.add_argument("--count", type=int, default=200, help="representatives per route")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--part", default=None)
    ap.add_argument("--classes", default="B,C")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv[1:])
    t0 = time.time()
    geom = dc.Geometry(7, 2, 3)
    E = dc.DickeCoverEnumerator(geom, 0, D=dl.load_dictionary(4))
    HM = hm.HiddenMatcher(E)
    if a.check:
        rows = []
        for fn in sorted(glob.glob(os.path.join(HERE, "results", "D72_rank5", "measure", "B_*.json"))):
            for it in json.load(open(fn))["items"]:
                sol = it["runs"][0]["solutions"] if it["runs"] else ""
                rows.append((it["note"], it["cover"], int(sol.split(",")[0]) if sol else None, it["seconds"]))
        agree = 0
        for route, cover, first, secs in rows:
            t = time.time()
            n, kappa = count_first(HM, cover)
            ok = (first is not None) and (n == first)
            agree += ok
            print(f"  {route} {cover} kappa {kappa}: filter {n}, record {first}, {'agree' if ok else 'DIFFER'}, "
                  f"{time.time() - t:.2f}s (matcher {secs:.0f}s)", flush=True)
        print(f"{agree}/{len(rows)} agree; {time.time() - t0:.0f}s")
        return 0 if agree == len(rows) else 1
    z = np.load(os.path.join(DATA, f"orbits5_D72_{a.group}.npz"))
    reps, stab, kap, rmask = z["reps"], z["stabilizer"], z["kappa"], z["routes"]
    rng = np.random.default_rng(a.seed)
    rec = {"which": a.which, "group": a.group, "group_order": int(z["group_order"]), "seed": a.seed, "part": a.part,
           "count_per_route": a.count, "first_point": FIRST_POINT, "items": [], "routes": {}}
    for ci, route in enumerate(ROUTES):
        if (route == "repeated" and "C" not in a.classes) or (route != "repeated" and "B" not in a.classes):
            continue
        idx = np.flatnonzero(rmask >> ROUTES.index(route) & 1)
        if len(idx) == 0:
            continue
        pick = np.sort(rng.choice(idx, size=min(a.count, len(idx)), replace=False))
        if a.part:
            i, n = (int(v) for v in a.part.split("/"))
            pick = pick[i::n]
        alive, counts, secs = 0, [], []
        for k in pick.tolist():
            t = time.time()
            n, kappa = count_first(HM, reps[k])
            dt = time.time() - t
            rec["items"].append({"route": route, "cover": reps[k].tolist(), "kappa": int(kap[k]), "stabilizer": int(stab[k]),
                                 "count": None if n is None else int(n), "seconds": round(dt, 3)})
            if n:
                alive += 1
                counts.append(n)
            secs.append(dt)
        rec["routes"][route] = {"sampled": len(pick), "of": int(len(idx)), "alive": alive,
                                "alive_fraction": alive / max(1, len(pick)),
                                "mean_count_alive": float(np.mean(counts)) if counts else 0.0,
                                "median_count_alive": float(np.median(counts)) if counts else 0.0,
                                "mean_seconds": float(np.mean(secs)) if secs else 0.0}
        print(f"  {route}: {len(pick)} of {len(idx)} representatives, {alive} alive at the first point "
              f"({100 * alive / max(1, len(pick)):.0f}%), mean count {rec['routes'][route]['mean_count_alive']:.0f}, "
              f"{np.mean(secs):.2f}s per item", flush=True)
    rec["seconds"] = time.time() - t0
    os.makedirs(RESULTS, exist_ok=True)
    out = os.path.join(RESULTS, f"firstpoint5_D72_{a.group}_{a.seed}" + (f"_{a.part.replace('/', '_')}" if a.part else "") + ".json")
    with open(out, "w") as f:
        json.dump(rec, f, indent=1)
    print(f"wrote {out}; {time.time() - t0:.0f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
