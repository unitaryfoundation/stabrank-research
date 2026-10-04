"""Rate measurement of the rank-5 stages on real items (the batch5.py code
path, item by item), before the partition.

    python measure5.py D72 --stage S [--count K] [--seed S] [--cover-cap S] [--config-cap S]
                            [--part i/n] [--out FILE] [--verbose]

Items: A from the census5 unit files present in data/ (or, when none,
from the kernel on a few late pivots at min_depth 2); B and C from
data/lists5_parts (route files), or, with MEASURE5_ORBITS=Gp (or G) in the
environment, from the orbit representatives data/orbits5_D72_Gp.npz of
orbits5.py with --count representatives per route tag; H4, H3, P3, H2, P2 from the rank-4 lists
(data/census5_D72_4.json with depths, data/degenerate_D72.json,
data/census5_D72_3.json). K items are drawn by the seed (every item for
H2 and P2). Each item runs exactly as in a batch (same caps, hybrids,
flat configurations); the record (results/D72_rank5/measure/<stage>_<seed>.json)
keeps per item the seconds, the matcher used, the configurations, hits,
and undecided reasons, plus the mean, median, max, the over-cap count,
and the projected CPU-hours for the stage's item count.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import signal
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deep_common as cm  # noqa: E402
import deep5 as d5  # noqa: E402
import batch5 as b5  # noqa: E402
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402
from lists5 import flat_tables, depth_of  # noqa: E402


def items_for(stage, which="D72"):
    """(items, total count of the stage) from the files present."""
    DATA = d5.DATA
    if stage == "A":
        covers = []
        summary_path = os.path.join(DATA, f"census5_{which}_5_summary.json")
        if os.path.exists(summary_path):
            # a sample of units of the complete census (weighted by survivors), read through load_unit (cache)
            cen = json.load(open(summary_path))
            rng0 = np.random.default_rng(int(os.environ.get("MEASURE5_A_SEED", "1")))
            w = np.array([u["survivors"] for u in cen["units"]], dtype=float)
            picks = rng0.choice(len(w), size=min(40, int((w > 0).sum())), replace=False, p=w / w.sum())
            for u in sorted(picks.tolist()):
                rows = d5.load_unit(cen, u)
                take = rng0.choice(len(rows), size=min(200, len(rows)), replace=False)
                covers += [tuple(int(x) for x in rows[i]) for i in sorted(take.tolist())]
            return [("A", c, 0, None) for c in covers], int(cen["survivors"])
        files = [f for f in glob.glob(os.path.join(DATA, f"census5_{which}_5_*.json")) if "merged" not in f and "summary" not in f]
        for fn in files:
            covers += [tuple(c) for c in json.load(open(fn))["covers"]]
        if not covers:
            import census5
            C = census5.Census(which)
            for p in (300, 310, 320, 340):
                idx, val, flags, st = C.pivot(p, 5, 2)
                covers += [tuple(int(v) for v in row) for row in idx]
        return [("A", c, 0, None) for c in covers], None
    if stage in ("B", "C") and os.environ.get("MEASURE5_ORBITS"):
        # orbit representatives (orbits5.py), one item per orbit, tagged by route
        from orbits5 import ROUTES
        z = np.load(os.path.join(DATA, f"orbits5_{which}_{os.environ['MEASURE5_ORBITS']}.npz"))
        reps, kap, rmask = z["reps"], z["kappa"], z["routes"]
        out = []
        for k in range(len(reps)):
            isC = kap[k] >= 10
            if (stage == "C") != bool(isC):
                continue
            route = "+".join(r for i, r in enumerate(ROUTES) if rmask[k] >> i & 1) if not isC else \
                {11: "2,1,1,1", 12: "2,2,1", 13: "3,1,1", 14: "3,2", 15: "4,1"}[int(kap[k])]
            out.append((stage, tuple(int(u) for u in reps[k]), 0, route))
        return out, len(out)
    if stage in ("B", "C"):
        parts = os.path.join(DATA, "lists5_parts")
        out = []
        for fn in sorted(glob.glob(os.path.join(parts, "*.json"))):
            p = json.load(open(fn))
            if stage == "B" and p["route"] in ("R1", "R1p", "R2", "R3"):
                out += [("B", tuple(c), 0, p["route"]) for c in p["covers"]]
            if stage == "C" and p["route"] == "repeated":
                out += [("C", tuple(c), 0, pat) for c, pat in zip(p["covers"], p["pattern"])]
        return out, None
    c4 = json.load(open(os.path.join(DATA, f"census5_{which}_4.json")))
    c3 = json.load(open(os.path.join(DATA, f"census5_{which}_3.json")))
    deg = json.load(open(os.path.join(DATA, f"degenerate_{which}.json")))
    if stage == "H4":
        items = [("H4", tuple(c), 1, None) for c, v in zip(c4["covers"], c4["valuations"]) if depth_of(v) >= d5.MIN_DEPTH]
        items += [("H4", tuple(c), 1, None) for c in deg["dependent4"] + deg["repeated4"] + deg["cancelling_pairs"]]
        return items, len(items)
    bases3 = [("H3", tuple(c), 2, None if depth_of(v) >= d5.MIN_DEPTH else "same_support")
              for c, v in zip(c3["covers"], c3["valuations"])]
    bases3 += [("H3", tuple(c), 2, None) for c in deg["dependent3"] + deg["repeated3"]]
    if stage == "H3":
        return bases3, len(bases3)
    if stage == "P3":
        return [("P3", c, 0, "ghost_pair") for _, c, _, _ in bases3], len(bases3)
    if stage == "H2":
        return [("H2", tuple(c), 3, None) for c in deg["covers2"]], 6
    if stage == "P2":
        return [("P2", tuple(c), 0, "ghost_triple") for c in deg["covers2"]], 6
    raise ValueError(stage)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("which", choices=["D72"])
    ap.add_argument("--stage", required=True, choices=list(d5.STAGES))
    ap.add_argument("--count", type=int, default=20)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--part", default=None, help="i/n: this process takes the i-th of n slices of the sample")
    ap.add_argument("--cover-cap", type=float, default=1800.0)
    ap.add_argument("--config-cap", type=float, default=600.0)
    ap.add_argument("--first-cap", type=float, default=120.0)
    ap.add_argument("--second-cap", type=float, default=300.0)
    ap.add_argument("--out", default=None)
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args(argv[1:])
    cm.lower_priority()
    t0 = time.time()
    items, total = items_for(a.stage, a.which)
    if a.stage in ("A", "B", "C") and total is None:
        total = len(items)
    rng = np.random.default_rng(a.seed)
    if os.environ.get("MEASURE5_ORBITS") and a.stage in ("B", "C"):
        # --count representatives per route tag (R1, R1+R2, R2, R3, ... or the class-C pattern)
        pick = []
        tags = sorted({it[3] for it in items})
        for tag in tags:
            ids = [i for i, it in enumerate(items) if it[3] == tag]
            pick += rng.choice(ids, size=min(a.count, len(ids)), replace=False).tolist()
        pick = sorted(pick)
    else:
        pick = sorted(rng.choice(len(items), size=min(a.count, len(items)), replace=False).tolist()) if a.count < len(items) \
            else list(range(len(items)))
    if a.part:
        i, n = (int(v) for v in a.part.split("/"))
        pick = pick[i::n]
    geom = cm.geometry(a.which)
    E = dc.DickeCoverEnumerator(geom, 0, D=dl.load_dictionary(4))
    MS = b5.Matchers(E, a.verbose)
    flats = flat_tables()
    rec = {"stage": a.stage, "which": a.which, "seed": a.seed, "part": a.part, "n_items_stage": total,
           "n_items_file": len(items), "sampled": len(pick), "cover_cap_s": a.cover_cap, "config_cap_s": a.config_cap,
           "first_cap_s": a.first_cap, "second_cap_s": a.second_cap, "matched": 0, "refused": 0, "hits": [],
           "undecided": [], "items": [], "matcher_used": {}, "hit_count": 0, "decompositions": 0}
    numerics, applied = [], []
    signal.signal(signal.SIGALRM, lambda s, f: (_ for _ in ()).throw(b5.CoverTimeout("over the cap")))
    print(f"{a.stage}: {len(items)} items available ({total} in the stage), sampling {len(pick)} with seed {a.seed}",
          flush=True)
    for n, k in enumerate(pick):
        stage, cover, hidden, mode = items[k]
        b5.run_item(MS, stage, tuple(int(u) for u in cover), int(hidden), mode if stage not in ("B", "C") else None,
                    flats, geom, rec, numerics, a.cover_cap, a.config_cap, a.first_cap, a.second_cap, "hybrid",
                    "hybrid", {}, applied)
        it = rec["items"][-1]
        it["index"] = int(k)
        it["note"] = mode if stage in ("B", "C") else None
        und = [u for u in rec["undecided"] if u["cover"] == it["cover"]]
        print(f"  [{n + 1}/{len(pick)}] {stage} {cover} {mode or ''}: {it['matcher_used']}, {it['configs']} configs, "
              f"{it['hits']} hits, {it['seconds']:.1f}s" + (f" UNDECIDED {und[-1]['reason'][:100]}" if und else ""),
              flush=True)
    secs = [it["seconds"] for it in rec["items"]]
    rec["hit_count"] = len(rec["hits"])
    rec["decompositions"] = sum(h["decomposition"] for h in rec["hits"])
    rec["summary"] = {"mean_s": float(np.mean(secs)) if secs else 0.0, "median_s": float(np.median(secs)) if secs else 0.0,
                      "max_s": float(np.max(secs)) if secs else 0.0, "undecided": len(rec["undecided"]),
                      "projected_cpu_h": float(np.mean(secs)) * total / 3600 if secs and total else None,
                      "seconds": time.time() - t0}
    tag = ("orb" + os.environ["MEASURE5_ORBITS"] + "_") if os.environ.get("MEASURE5_ORBITS") and a.stage in ("B", "C") else ""
    out = a.out or os.path.join(d5.RESULTS5, "measure", f"{a.stage}_{tag}{a.seed}" + (f"_{a.part.replace('/', '_')}" if a.part else "") + ".json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        json.dump(rec, f, indent=1)
    s = rec["summary"]
    print(f"{a.stage}: {len(secs)} items, mean {s['mean_s']:.2f}s, median {s['median_s']:.2f}s, max {s['max_s']:.1f}s, "
          f"{s['undecided']} undecided, {rec['hit_count']} hits ({rec['decompositions']} decompositions); matchers "
          f"{rec['matcher_used']}; projected {s['projected_cpu_h'] if s['projected_cpu_h'] is None else round(s['projected_cpu_h'], 1)} "
          f"CPU-h for {total} items; wrote {out}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
