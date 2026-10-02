"""Partition of the deep stage into batches of about --target-s seconds.

    python partition.py D72|W7 [--target-s 600] [--rates rates.json] [--allow-partial-census]

Reads the merged 4-cover census (data/census_<which>_4*.json, whose pivot
ranges must tile the orbit list) and the degenerate list
(data/degenerate_<which>.json), forms the items of every stage
(deep_common.stage_items) and groups them round robin into batches whose
estimated cost, from the per-stage seconds per cover in --rates (default
data/rates_<which>.json, written by hand from step_p_measure.py), is about
--target-s. Writes data/partition_<which>.json with the census and list
hashes and its own sha256.
"""
import argparse
import datetime
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deep_common as cm  # noqa: E402


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("which", choices=list(cm.TARGETS))
    ap.add_argument("--target-s", type=float, default=600.0)
    ap.add_argument("--rates", default=None)
    ap.add_argument("--allow-partial-census", action="store_true",
                    help="partition over the census files present (a partial partition never certifies)")
    a = ap.parse_args(argv[1:])
    which = a.which
    covers4, cen = cm.merge_census(which, 4, require_complete=not a.allow_partial_census)
    deg = cm.load_degenerate(which)
    rates = json.load(open(a.rates or os.path.join(cm.DATA, f"rates_{which}.json")))
    items = cm.stage_items(which, covers4, deg)
    geometry = []
    est = {}
    for st in cm.STAGES:
        ids = [i for i, it in enumerate(items) if it[0] == st]
        if not ids:
            continue
        cost = rates[st] * len(ids)
        n = max(1, math.ceil(cost / a.target_s))
        for b in range(n):
            geometry.append({"index": len(geometry), "stage": st, "item_ids": ids[b::n]})
        est[st] = cost
    rec = {"which": which, "target": cm.geometry(which).label(), "n1": cm.N1, "rank": cm.RANK,
           "N": 36720, "census4": cen, "census4_covers": len(covers4), "census4_complete": cen["complete"],
           "degenerate_sha256": deg["sha256"], "items": [[st, list(c), h] for st, c, h in items],
           "items_by_stage": {st: sum(1 for it in items if it[0] == st) for st in cm.STAGES},
           "rates_s_per_item": rates, "target_s": a.target_s, "estimated_s": {**est, "total": sum(est.values())},
           "batches": len(geometry), "git": cm.git_commit(),
           "generated": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
           "batch_geometry": geometry}
    path = os.path.join(cm.DATA, f"partition_{which}.json")
    sha = cm.write_hashed(path, rec)
    by = rec["items_by_stage"]
    print(f"{which}: {len(items)} items ({', '.join(f'{s} {by[s]}' for s in cm.STAGES)}), census "
          f"{'complete' if cen['complete'] else 'PARTIAL'} with {len(covers4)} 4-covers; {len(geometry)} batches of about "
          f"{a.target_s:.0f}s, {rec['estimated_s']['total'] / 3600:.1f} CPU-h at the stored rates "
          f"({', '.join(f'{s} {est[s] / 3600:.2f}h' for s in est)}); wrote {path} (sha256 {sha[:16]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
