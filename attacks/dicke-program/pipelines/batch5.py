"""One batch of the rank-5 exclusion at D(7,2) (deep5.py for the stages).

    batch5.py D72 K [--partition P] [--out-dir D] [--force] [--cover-cap S] [--config-cap S]
                   [--first-cap S] [--second-cap S] [--overrides FILE] [--verbose]

Batch K of the partition is a list of items (stage, base cover at 000,
hidden count, mode). Per stage:

  A      hidden matcher without hidden term under --first-cap, then the
         two-pass matcher under --second-cap, then the hidden matcher under
         the rest of the cover cap (the rank-4 hybrid).
  B, C   slice matcher (family, blocks) under --first-cap, then the hidden
         matcher without hidden term (also on UnpinnedFamily).
  H4     for every flat orbit: the flat matcher with one hidden term under
         --config-cap; when any flat run exceeds its cap the whole base is
         re-decided by the two-pass matcher (all flats at once) under the
         rest of the cover cap.
  H3     for every flat-pair orbit (equal flats only, with the same-support
         restriction, for a base of mode same_support): the flat matcher
         with two hidden terms under --config-cap.
  P3     for every subspace-pair orbit: the flat matcher with a ghost pair
         at 000.
  H2, P2 likewise with flat triples / a ghost triple.

Every configuration of an item must be decided; a configuration over its
cap, a run that raises (Undecided, UnpinnedFamily, anything), or a refused
run makes the item undecided (exit 1, and the aggregate fails). Every hit
is re-decided exactly from its phase codes (deep_common.decide_terms); a
hit with D(7,2) in the span of five independent stabilizer states with
nonzero coefficients is a rank-5 decomposition: DECOMPOSITION FOUND, exit
2. The record keeps per item the configurations run with their statistics.

Record layout as batch.py: the decision content first, deterministic_sha256,
then timings, overrides, and sha256 over everything.
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import platform
import signal
import socket
import sys
import time
import traceback

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deep_common as cm  # noqa: E402
import deep5 as d5  # noqa: E402
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402
import hidden_match as hm  # noqa: E402
import pauli_match as pm  # noqa: E402
import flat_match as fm  # noqa: E402
import a5_match  # noqa: E402
from slice_cover import UnpinnedFamily  # noqa: E402


class CoverTimeout(Exception):
    pass


def override_key(cover, hidden):
    return (tuple(sorted(int(u) for u in cover)), int(hidden))


def load_overrides(path):
    if not path:
        return {}
    out = {}
    for e in json.load(open(path)):
        out[override_key(e["cover"], e.get("hidden", 0))] = e
    return out


def alarm(seconds):
    signal.setitimer(signal.ITIMER_REAL, max(0.0, float(seconds)))


class Matchers:
    def __init__(self, E, verbose):
        self.HM = hm.HiddenMatcher(E, verbose=verbose)
        self.PM = pm.PauliMatcher(E, verbose=verbose)
        self.SM = dc.DickeSliceMatcher(E, verbose=verbose)
        self.FM = fm.FlatMatcher(E, verbose=verbose)
        self.A5 = a5_match.A5Matcher(self.HM)


def run_abc(MS, stage, cover, cap, first_cap, second_cap, matcher, bc_matcher, rec, item):
    """Stages A, B, C: the rank-4 hybrids. Returns (hits, stats, used)."""
    t_item = time.time()
    if stage == "A":
        if matcher == "pauli":
            alarm(cap)
            hits, st = MS.PM.run(cover, 0)
            return hits, st, "pauli", f"skeletons {st['skeletons']}"
        if matcher == "hidden":
            alarm(cap)
            hits, st = MS.HM.run(cover, 0)
            return hits, st, "hidden", ",".join(str(v) for v in st["point_solutions"])
        # the vectorised all-visible matcher first (a5_match.py), then the rank-4 hybrid legs
        try:
            alarm(min(cap, first_cap))
            hits, st = MS.A5.run(cover, 0)
            return hits, st, "a5", ",".join(str(v) for v in st["point_solutions"])
        except CoverTimeout:
            alarm(0)
            item["fallbacks"].append(f"a5 over {first_cap:.0f}s")
        try:
            remaining = cap - (time.time() - t_item)
            if remaining <= 0:
                raise CoverTimeout("over the cover cap")
            alarm(min(remaining, first_cap))
            hits, st = MS.HM.run(cover, 0)
            return hits, st, "hidden", ",".join(str(v) for v in st["point_solutions"])
        except CoverTimeout:
            if matcher != "hybrid":
                raise
            alarm(0)
            second = min(second_cap, cap) if second_cap else cap
            try:
                alarm(second)
                hits, st = MS.PM.run(cover, 0)
                return hits, st, "pauli", f"skeletons {st['skeletons']}"
            except CoverTimeout:
                if not second_cap:
                    raise
                alarm(0)
                item["fallbacks"].append(f"hidden over {first_cap:.0f}s, two-pass over {second:.0f}s")
                remaining = cap - (time.time() - t_item)
                if remaining <= 0:
                    raise CoverTimeout("over the cover cap")
                alarm(remaining)
                hits, st = MS.HM.run(cover, 0)
                return hits, st, "hidden->pauli->hidden", ",".join(str(v) for v in st["point_solutions"])
    # B and C
    if bc_matcher == "hidden":
        alarm(cap)
        hits, st = MS.HM.run(cover, 0)
        return hits, st, "hidden", ",".join(str(v) for v in st["point_solutions"])
    hybrid = bc_matcher == "hybrid"
    try:
        alarm(min(cap, first_cap) if hybrid else cap)
        hits, st = MS.SM.run(cover, 0)
        return hits, st, "slice", ",".join(str(v) for v in st["coord_solutions"])
    except (CoverTimeout, UnpinnedFamily) as exc:
        if not hybrid:
            raise
        alarm(0)
        item["fallbacks"].append(f"slice: {type(exc).__name__}: {str(exc)[:120]}")
        remaining = cap - (time.time() - t_item)
        if remaining <= 0:
            raise CoverTimeout("over the cover cap")
        alarm(remaining)
        hits, st = MS.HM.run(cover, 0)
        return hits, st, "slice->hidden", ",".join(str(v) for v in st["point_solutions"])


def run_item(MS, stage, cover, hidden, mode, flats_table, geom, rec, numerics, cap, config_cap, first_cap,
             second_cap, matcher, bc_matcher, overrides, applied):
    ov = (overrides or {}).get(override_key(cover, hidden))
    if ov is not None:
        cap = float(ov.get("cover_cap", cap))
        config_cap = float(ov.get("config_cap", config_cap))
        first_cap = float(ov.get("first_cap", first_cap))
        second_cap = float(ov.get("second_cap", second_cap))
        if stage == "A":
            matcher = ov.get("matcher", matcher)
        elif stage in ("B", "C"):
            bc_matcher = ov.get("matcher", bc_matcher)
        applied.append({"stage": stage, "cover": [int(u) for u in cover], "hidden": int(hidden), "cover_cap": cap,
                        "config_cap": config_cap, "first_cap": first_cap, "second_cap": second_cap,
                        "matcher": matcher if stage == "A" else bc_matcher})
    item = {"stage": stage, "cover": [int(u) for u in cover], "hidden": int(hidden), "mode": mode, "configs": 0,
            "matcher_used": None, "fallbacks": [], "hits": 0, "seconds": 0.0, "runs": []}
    t_item = time.time()
    all_hits = []
    try:
        if stage in ("A", "B", "C"):
            hits, st, used, hist = run_abc(MS, stage, cover, cap, first_cap, second_cap, matcher, bc_matcher, rec, item)
            alarm(0)
            if st["refused"]:
                rec["refused"] += 1
                rec["undecided"].append({"stage": stage, "cover": item["cover"], "hidden": hidden,
                                         "reason": "refused: the matcher found a dead visible coefficient"})
                item["matcher_used"] = used
                rec["items"].append(item)
                return
            item["configs"] = 1
            item["matcher_used"] = used
            item["runs"].append({"solutions": hist, "hits": len(hits), "kappa": st.get("kappa")})
            all_hits = hits
        else:
            configs = d5.configs_for(stage, mode, flats_table)
            used = "flat"
            try:
                for cfgi, cfg in enumerate(configs):
                    t_cfg = time.time()
                    remaining = cap - (time.time() - t_item)
                    if remaining <= 0:
                        raise CoverTimeout("over the cover cap")
                    alarm(min(config_cap, remaining) if config_cap else remaining)
                    hits, st = MS.FM.run(cover, cfg["flats"], ghost=cfg["ghost"], same_support=(mode == "same_support"))
                    alarm(0)
                    if st["refused"]:
                        raise fm.Undecided("refused: dead visible coefficient")
                    item["runs"].append({"config": cfgi, "solutions": st["point_solutions"], "hits": len(hits),
                                         "ghost": [st["ghost_created"], st["ghost_revealed"], st["ghost_unrevealed"]],
                                         "max_states": st["max_states"], "seconds": round(time.time() - t_cfg, 3)})
                    all_hits += hits
                    item["configs"] += 1
            except CoverTimeout:
                alarm(0)
                if stage != "H4":
                    raise
                # H4: the two-pass matcher decides the base over every hidden flat at once
                item["fallbacks"].append(f"flat matcher over the {config_cap:.0f}s config cap at config {item['configs']}")
                remaining = cap - (time.time() - t_item)
                if remaining <= 0:
                    raise CoverTimeout("over the cover cap")
                alarm(remaining)
                hits, st = MS.PM.run(cover, 1)
                alarm(0)
                if st["refused"]:
                    raise fm.Undecided("refused: dead visible coefficient")
                item["runs"] = [{"config": "all", "solutions": f"skeletons {st['skeletons']}", "hits": len(hits)}]
                item["configs"] = len(configs)
                all_hits = hits
                used = "flat->pauli"
            item["matcher_used"] = used
    except Exception as exc:                        # noqa: BLE001
        alarm(0)
        item["seconds"] = time.time() - t_item
        rec["items"].append(item)
        rec["undecided"].append({"stage": stage, "cover": item["cover"], "hidden": hidden,
                                 "reason": f"{type(exc).__name__}: {str(exc)[:300]}",
                                 "traceback": traceback.format_exc().splitlines()[-6:]})
        return
    finally:
        alarm(0)
    rec["matched"] += 1
    rec["matcher_used"][item["matcher_used"]] = rec["matcher_used"].get(item["matcher_used"], 0) + 1
    for h in all_hits:
        det, num = cm.hit_record(h, stage, cover, hidden, geom)
        rec["hits"].append(det)
        numerics.append(num)
        item["hits"] += 1
        if not det["agree"]:
            rec["undecided"].append({"stage": stage, "cover": det["cover"], "hidden": hidden,
                                     "reason": "modular and numeric decisions of a hit disagree",
                                     "hit": len(rec["hits"]) - 1})
    item["seconds"] = round(time.time() - t_item, 3)
    rec["items"].append(item)


def run_batch(which, part, index, verbose, cap, config_cap, first_cap, second_cap, matcher, bc_matcher, overrides_path):
    geo = part["batch_geometry"][index]
    assert geo["index"] == index
    geom = cm.geometry(which)
    E = dc.DickeCoverEnumerator(geom, 0, D=dl.load_dictionary(4))
    assert E.N == part["N"]
    MS = Matchers(E, verbose)
    rec = {"batch": {"index": index, "stage": geo["stage"], "item_ids": geo["item_ids"], "n_items": len(geo["item_ids"])},
           "which": which, "target": geom.label(), "n1": cm.N1, "rank": d5.RANK, "N": E.N,
           "partition_sha256": part["sha256"], "census5_content_sha256": part["census5_content_sha256"],
           "lists5_sha256": part["lists5_sha256"],
           "covers": 0, "matched": 0, "refused": 0, "hits": [], "hit_count": 0, "decompositions": 0, "undecided": [],
           "items": [], "matcher_used": {}, "matcher": matcher, "bc_matcher": bc_matcher,
           "cover_cap_s": cap, "config_cap_s": config_cap, "first_cap_s": first_cap, "second_cap_s": second_cap}
    numerics, applied = [], []
    overrides = load_overrides(overrides_path)
    signal.signal(signal.SIGALRM, lambda s, f: (_ for _ in ()).throw(CoverTimeout("over the cap")))
    t0 = time.time()
    rec["units"] = []
    rec["solution_hist"] = {}
    for k in geo["item_ids"]:
        stage, cover, hidden, mode = part["items"][k]
        assert stage == geo["stage"]
        if stage == "A" and mode == "unit":
            # a range of one census unit file: every cover an item of its own; per-cover records are
            # summarised in the solution histogram (as in the rank-4 stage A)
            u, lo, hi = cover
            covers = [tuple(int(x) for x in c) for c in d5.load_unit({"units": part["census5_units"]}, u)[lo:hi]]
            rec["units"].append({"unit": u, "file": part["census5_units"][u]["file"],
                                 "content_sha256": part["census5_units"][u]["content_sha256"], "range": [lo, hi],
                                 "covers": len(covers)})
            for c in covers:
                rec["covers"] += 1
                n_items = len(rec["items"])
                run_item(MS, "A", c, 0, None, part["flats"], geom, rec, numerics, cap, config_cap, first_cap,
                         second_cap, matcher, bc_matcher, overrides, applied)
                it = rec["items"].pop()
                assert len(rec["items"]) == n_items
                key = it["runs"][0]["solutions"] if it["runs"] else "undecided"
                rec["solution_hist"][key] = rec["solution_hist"].get(key, 0) + 1
            continue
        rec["covers"] += 1
        run_item(MS, stage, tuple(int(u) for u in cover), int(hidden), mode, part["flats"], geom, rec, numerics, cap,
                 config_cap, first_cap, second_cap, matcher, bc_matcher, overrides, applied)
        if verbose:
            it = rec["items"][-1]
            print(f"  item {k} {stage} {cover}: {it['matcher_used']} {it['configs']} configs {it['hits']} hits "
                  f"{it['seconds']:.1f}s", flush=True)
    rec["hit_count"] = len(rec["hits"])
    rec["decompositions"] = sum(h["decomposition"] for h in rec["hits"])
    rec["deterministic_sha256"] = cm.sha256_json(rec)
    return rec, {"wall_s": time.time() - t0, "hit_numerics": numerics,
                 "overrides": {"file": os.path.relpath(overrides_path, cm.ROOT) if overrides_path else None,
                               "entries": list(overrides.values()), "applied": applied}}


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("which", choices=["D72"])
    ap.add_argument("batch", type=int)
    ap.add_argument("--partition", default=None)
    ap.add_argument("--out-dir", default=None)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--cover-cap", type=float, default=7200.0)
    ap.add_argument("--config-cap", type=float, default=1800.0)
    ap.add_argument("--first-cap", type=float, default=120.0)
    ap.add_argument("--second-cap", type=float, default=300.0)
    ap.add_argument("--matcher", choices=("hybrid", "pauli", "hidden", "a5"), default="hybrid",
                    help="stage A: hybrid = a5 then hidden then two-pass then hidden")
    ap.add_argument("--bc-matcher", choices=("hybrid", "slice", "hidden"), default="hybrid")
    ap.add_argument("--overrides", default=None)
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args(argv[1:])
    cm.lower_priority()
    part = cm.load_hashed(a.partition or os.path.join(d5.DATA, f"partition5_{a.which}.json"), "partition")
    out_dir = a.out_dir or d5.RESULTS5
    path = os.path.join(out_dir, f"batch_{a.batch}.json")
    if os.path.exists(path) and not a.force:
        print(f"{path} exists; skipping (--force to redo)")
        return 0
    geo = part["batch_geometry"][a.batch]
    print(f"{a.which} rank-5 batch {a.batch} of {part['batches']}: stage {geo['stage']}, {len(geo['item_ids'])} items",
          flush=True)
    started = datetime.datetime.now(datetime.timezone.utc)
    t_all = time.time()
    rec, extra = run_batch(a.which, part, a.batch, a.verbose, a.cover_cap, a.config_cap, a.first_cap, a.second_cap,
                           a.matcher, a.bc_matcher, a.overrides)
    ru = os.times()
    rec.update({"wall_s": time.time() - t_all, "cpu_s": ru.user + ru.system,
                "started": started.isoformat(timespec="seconds"),
                "ended": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                "hostname": socket.gethostname(), "git_commit": cm.git_commit(),
                "kernel_version": f"{platform.system()} {platform.release()}", "machine": platform.machine(),
                "python": platform.python_version(), "numpy": np.__version__, "hit_numerics": extra["hit_numerics"],
                "overrides": extra["overrides"]})
    rec["sha256"] = cm.sha256_json(rec)
    os.makedirs(out_dir, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(rec, f, indent=1)
        f.write("\n")
    os.replace(tmp, path)
    print(f"batch {a.batch}: {rec['covers']} items, {rec['matched']} matched, {rec['refused']} refused, "
          f"{rec['hit_count']} hits, {rec['decompositions']} rank-5 decompositions, {len(rec['undecided'])} undecided; "
          f"wall {rec['wall_s']:.0f}s; deterministic sha256 {rec['deterministic_sha256'][:16]}", flush=True)
    if rec["decompositions"]:
        h = next(h for h in rec["hits"] if h["decomposition"])
        print(f"DECOMPOSITION FOUND batch {a.batch}: D(7,2) lies in the span of {h['terms_count']} stabilizer states "
              f"(rank {h['rank']}) from base {h['cover']} + {h['hidden']} hidden (stage {h['stage']}); chi(D(7,2)) <= 5",
              flush=True)
        return 2
    if rec["undecided"]:
        print(f"batch {a.batch}: {len(rec['undecided'])} undecided item(s); see {path}", flush=True)
        return 1
    print(f"batch {a.batch} complete; written {path}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
