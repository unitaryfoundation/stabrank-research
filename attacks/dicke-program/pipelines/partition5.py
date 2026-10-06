"""Partition of the rank-5 items into batches of about --target-s seconds.

    python partition5.py D72 [--target-s 1200] [--rates rates5.json] [--stages A,B,...] [--max-items N]

Reads data/census5_D72_5_merged.json (class A, hash-checked, complete,
min_depth 2) and data/lists5_D72.json (every other class, hash-checked),
forms the items of every stage (deep5.stage_items5) and groups each stage
round robin into batches whose estimated cost, from the per-stage seconds
per item of --rates (data/rates5_D72.json, measured by measure5.py), is
about --target-s. Writes data/partition5_D72.json with the input hashes
and its own sha256. --stages restricts the partition to some stages (a
partial partition never certifies; it is for measurement runs).
"""
import argparse
import datetime
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deep_common as cm  # noqa: E402
import deep5 as d5  # noqa: E402


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("which", choices=["D72"])
    ap.add_argument("--target-s", type=float, default=1200.0)
    ap.add_argument("--rates", default=None)
    ap.add_argument("--stages", default=None)
    ap.add_argument("--max-items", type=int, default=None, help="per stage, for measurement partitions")
    ap.add_argument("--a-chunk", type=int, default=20000, help="covers per stage A item (a range of one census unit)")
    ap.add_argument("--out", default=None)
    ap.add_argument("--lists", default=None, help="lists file name under data/ (default lists5_D72.json or $LISTS5_FILE)")
    a = ap.parse_args(argv[1:])
    lists = d5.load_lists5(a.which, name=a.lists)
    census5 = d5.load_census5(a.which)
    rates = json.load(open(a.rates or os.path.join(d5.DATA, f"rates5_{a.which}.json")))
    items = d5.stage_items5(lists, census5, a.a_chunk)
    stages = a.stages.split(",") if a.stages else list(d5.STAGES)
    if a.stages or a.max_items:
        keep, seen = [], {}
        for it in items:
            if it[0] in stages and (a.max_items is None or seen.get(it[0], 0) < a.max_items):
                keep.append(it)
                seen[it[0]] = seen.get(it[0], 0) + 1
        items = keep
    geometry, est = [], {}
    for st in d5.STAGES:
        ids = [i for i, it in enumerate(items) if it[0] == st]
        if not ids:
            continue
        if st == "A":
            cost = rates[st] * sum(items[i][1][2] - items[i][1][1] for i in ids)
        else:
            cost = rates[st] * len(ids)
        n = max(1, math.ceil(cost / a.target_s))
        for b in range(n):
            geometry.append({"index": len(geometry), "stage": st, "item_ids": ids[b::n]})
        est[st] = cost
    full = not (a.stages or a.max_items)
    rec = {"which": a.which, "target": cm.geometry(a.which).label(), "n1": cm.N1, "rank": d5.RANK, "N": 36720,
           "min_depth": d5.MIN_DEPTH, "complete": full,
           "census5_content_sha256": census5["content_sha256"], "census5_survivors": census5["survivors"],
           "census5_discarded": census5["discarded"], "census5_depth_hist": census5["depth_hist"],
           "census5_units": census5["units"], "a_chunk": a.a_chunk,
           "covers_by_stage": {**{st: sum(1 for it in items if it[0] == st) for st in d5.STAGES if st != "A"},
                               "A": sum(it[1][2] - it[1][1] for it in items if it[0] == "A")},
           "lists5_sha256": lists["sha256"], "lists5_counts": lists["counts"],
           "lists5_file": a.lists or os.environ.get("LISTS5_FILE") or f"lists5_{a.which}.json",
           "orbit_reduction": lists.get("orbit_reduction"),
           "flats": lists["flats"],
           "items": [[st, list(c), h, m] for st, c, h, m in items],
           "items_by_stage": {st: sum(1 for it in items if it[0] == st) for st in d5.STAGES},
           "rates_s_per_item": rates, "target_s": a.target_s, "estimated_s": {**est, "total": sum(est.values())},
           "batches": len(geometry), "git": cm.git_commit(),
           "generated": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
           "batch_geometry": geometry}
    path = a.out or os.path.join(d5.DATA, f"partition5_{a.which}.json")
    sha = cm.write_hashed(path, rec)
    by = rec["items_by_stage"]
    print(f"{a.which} rank 5: {len(items)} items ({', '.join(f'{s} {by[s]}' for s in d5.STAGES)}), "
          f"{'complete' if full else 'PARTIAL'}; {len(geometry)} batches of about {a.target_s:.0f}s, "
          f"{rec['estimated_s']['total'] / 3600:.1f} CPU-h at the stored rates "
          f"({', '.join(f'{s} {est[s] / 3600:.1f}h' for s in est)}); wrote {path} (sha256 {sha[:16]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
