"""Shared setup of the rank-5 batch pipeline at D(7,2) (RANK5_DESIGN.md;
NOTES.md 8.15): stages, item lists, loaders with hash checks, and the exact
re-decision of hits. Built on deep_common.py (paths, hashing, geometry,
decide_terms), which it reuses unchanged.

Stages and items (an item is one base cover with everything the matchers
must run for it):

  A   independent full 5-cover of depth >= 2 (census5 survivors; filter F1)
      -> hidden matcher, no hidden term (hybrid with the two-pass matcher)
  B   dependent full 5-cover of distinct states (lists5 B, routes R1, R1',
      R2, R3) -> slice matcher with the coefficient family, hidden fallback
  C   5-multiset with a repeated state and nonzero merged coefficients
      (lists5 C) -> slice matcher with blocks, hidden fallback
  H4  4-term base of the rank-4 run (independent of depth >= 2 by filter
      F2; dependent; repeated; cancelling pairs) + one hidden term on each
      of the 11 flat orbits -> flat matcher per flat, two-pass fallback
  H3  3-cover (independent, dependent, (a, a, b)) + two hidden terms on each
      flat-pair orbit -> flat matcher; an independent base of depth <= 1
      runs only the equal-flat pairs with the same-support restriction
      (filter F3)
  P3  the same 3-term bases with a cancelling pair at 000 on each
      subspace-pair orbit (the stage C class T_3 + (b, b), (a, a, c) + (b, b))
      -> flat matcher with a ghost
  H2  the six 2-covers + three hidden terms on each flat-triple orbit
  P2  the six 2-covers + a cancelling triple at 000 on each subspace-triple
      orbit (T_2 + (b, b, b))

Records go to results/D72_rank5/batch_<K>.json.
"""
from __future__ import annotations

import json
import numpy as np
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deep_common as cm  # noqa: E402

DATA, HERE, ROOT = cm.DATA, cm.HERE, cm.ROOT
RESULTS5 = os.path.join(cm.RESULTS, "D72_rank5")
RANK = 5
STAGES = ("A", "B", "C", "H4", "H3", "P3", "H2", "P2")
STAGE_DOC = {"A": "independent full 5-covers of depth >= 2 (census5, filter F1), hidden matcher without hidden term",
             "B": "dependent full 5-covers of distinct states (routes R1, R1', R2, R3), slice matcher with family",
             "C": "5-multisets with a repeated state and nonzero merged coefficients, slice matcher with blocks",
             "H4": "4-term bases + one hidden term per flat orbit (independent bases of depth <= 1 excluded, filter F2)",
             "H3": "3-covers + two hidden terms per flat-pair orbit (depth <= 1: equal flats, same support; filter F3)",
             "P3": "3-term bases + a cancelling pair at 000 per subspace-pair orbit (ghost)",
             "H2": "2-covers + three hidden terms per flat-triple orbit",
             "P2": "2-covers + a cancelling triple at 000 per subspace-triple orbit (ghost)"}
MIN_DEPTH = 2


def load_lists5(which="D72", expect_sha256=None, name=None):
    """The item lists: data/lists5_<which>.json, or the file `name` (also
    the environment variable LISTS5_FILE), e.g. the orbit-reduced lists
    lists5_D72_orbits_Gp.json of lists5_orbits.py, whose class-B and
    class-C lists hold one representative per orbit of the twisted group."""
    name = name or os.environ.get("LISTS5_FILE") or f"lists5_{which}.json"
    path = os.path.join(DATA, name)
    doc = json.load(open(path))
    body = {k: v for k, v in doc.items() if k not in ("sha256", "seconds")}
    if cm.sha256_json(body) != doc["sha256"]:
        raise ValueError(f"{path}: sha256 does not match its content")
    if expect_sha256 is not None and doc["sha256"] != expect_sha256:
        raise ValueError(f"{path}: sha256 {doc['sha256'][:16]} differs from the partition's {expect_sha256[:16]}")
    return doc


def load_census5(which="D72", expect_sha256=None, require_complete=True):
    """The census summary (census5.py summary): one line per unit file with
    its content hash and survivor count; the covers stay in the unit files."""
    path = os.path.join(DATA, f"census5_{which}_5_summary.json")
    doc = json.load(open(path))
    keys = ("which", "r", "n_pivots_total", "min_depth", "N", "dictionary_sha256", "units", "survivors", "discarded",
            "depth_hist", "complete")
    if cm.sha256_json({k: doc[k] for k in keys}) != doc["content_sha256"]:
        raise ValueError(f"{path}: content hash does not match its content")
    if require_complete and not doc["complete"]:
        raise ValueError(f"{path}: the census summary is not complete")
    if doc["min_depth"] != MIN_DEPTH:
        raise ValueError(f"{path}: min_depth {doc['min_depth']}, expected {MIN_DEPTH}")
    if expect_sha256 is not None and doc["content_sha256"] != expect_sha256:
        raise ValueError(f"{path}: content hash differs from the partition's")
    return doc


def load_unit(census5, u):
    """The covers of census unit u (index into the summary's units), with the
    file's content hash checked against the summary: from the memory-mapped
    cache data/census5_cache/<file>.npy when its sidecar holds the summary's
    content hash (census5.py D72 cache), else from the unit file itself."""
    import census5 as c5
    unit = census5["units"][u]
    path = os.path.join(DATA, unit["file"])
    npy, sha = os.path.join(c5.CACHE, unit["file"] + ".npy"), os.path.join(c5.CACHE, unit["file"] + ".sha")
    if os.path.exists(npy) and os.path.exists(sha) and open(sha).read().strip() == unit["content_sha256"]:
        arr = np.load(npy, mmap_mode="r")
        if len(arr) == unit["survivors"]:
            return arr                                   # (survivors, 5) int32, memory-mapped: slice, then convert
    rec = json.load(open(path))
    if c5.sha256_json({k: rec[k] for k in c5.CONTENT_KEYS}) != rec["content_sha256"]:
        raise ValueError(f"{path}: content hash does not match its content")
    if rec["content_sha256"] != unit["content_sha256"] or len(rec["covers"]) != unit["survivors"]:
        raise ValueError(f"{path}: differs from the census summary")
    return np.array(rec["covers"], dtype=np.int32).reshape(-1, 5)


def stage_items5(lists, census5, a_chunk=20000):
    """(stage, cover, hidden, mode) items in a fixed order. Stage A items are
    ranges of census unit files: ("A", (unit index, lo, hi), 0, "unit");
    mode "same_support" marks the restricted H3 bases (filter F3)."""
    items = []
    for u, unit in enumerate(census5["units"]):
        for lo in range(0, unit["survivors"], a_chunk):
            items.append(("A", (u, lo, min(lo + a_chunk, unit["survivors"])), 0, "unit"))
    items += [("B", tuple(c), 0, None) for c in lists["B"]["covers"]]
    items += [("C", tuple(c), 0, None) for c in lists["C"]["covers"]]
    H4 = lists["H4"]
    items += [("H4", tuple(c), 1, None) for c, d in zip(H4["independent"], H4["independent_depth"]) if d >= MIN_DEPTH]
    items += [("H4", tuple(c), 1, None) for c in H4["dependent"]]
    items += [("H4", tuple(c), 1, None) for c in H4["repeated"]]
    items += [("H4", tuple(c), 1, None) for c in H4["cancelling_pairs"]]
    H3 = lists["H3"]
    items += [("H3", tuple(c), 2, None if d >= MIN_DEPTH else "same_support")
              for c, d in zip(H3["independent"], H3["independent_depth"])]
    items += [("H3", tuple(c), 2, None) for c in H3["dependent"]]
    items += [("H3", tuple(c), 2, None) for c in H3["repeated"]]
    bases3 = [tuple(c) for c in H3["independent"]] + [tuple(c) for c in H3["dependent"]] + [tuple(c) for c in H3["repeated"]]
    items += [("P3", c, 0, "ghost_pair") for c in bases3]
    items += [("H2", tuple(c), 3, None) for c in lists["H2"]["covers"]]
    items += [("P2", tuple(c), 0, "ghost_triple") for c in lists["H2"]["covers"]]
    return items


def configs_for(stage, mode, flats_table):
    """The flat configurations the matcher runs for an item of the stage:
    a list of dicts {"flats": [...]} or {"ghost": [...]} (one per orbit of
    the sliced-qubit permutations), with the orbit size."""
    if stage in ("A", "B", "C"):
        return [{"flats": [], "ghost": None, "orbit": 1}]
    if stage == "H4":
        return [{"flats": e["flats"], "ghost": None, "orbit": e["orbit"]} for e in flats_table["H4"]]
    if stage == "H3":
        out = [{"flats": e["flats"], "ghost": None, "orbit": e["orbit"]} for e in flats_table["H3"]]
        if mode == "same_support":
            out = [c for c in out if c["flats"][0] == c["flats"][1]]
        return out
    if stage == "P3":
        # two copies on the flat {000} are the same point term: a dependent term set, not a decomposition
        return [{"flats": [], "ghost": e["flats"], "orbit": e["orbit"]} for e in flats_table["P3"]
                if sum(1 for f in e["flats"] if f == [0]) < 2]
    if stage == "H2":
        return [{"flats": e["flats"], "ghost": None, "orbit": e["orbit"]} for e in flats_table["H2"]]
    if stage == "P2":
        return [{"flats": [], "ghost": e["flats"], "orbit": e["orbit"]} for e in flats_table["P2"]
                if sum(1 for f in e["flats"] if f == [0]) < 2]
    raise ValueError(stage)
