"""Shared setup for the deep-stage batch pipeline of the rank-4 exclusions of
D(7,2) and W_7 (NOTES.md, section 6): paths, canonical hashing, the census
and degenerate-list loaders with their hash checks, the stage definitions,
and the exact re-decision of a stored hit against the Dicke target."""
from __future__ import annotations

import glob
import hashlib
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "verify_challenge"))
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402
from slice_cover import FOURTH, P2, Field, _rank_mod, exact_codes  # noqa: E402

DATA = os.path.join(HERE, "data")
RESULTS = os.path.join(HERE, "results")
N1 = 3
RANK = 4
STAGES = ("A", "B", "C", "H3", "H2")
STAGE_DOC = {"A": "independent full 4-covers (census), hidden matcher, no hidden term",
             "B": "dependent full 4-covers of distinct states, slice matcher (coefficient family)",
             "C": "full 4-covers with a repeated state, slice matcher (blocks), cancelling pairs included",
             "H3": "full 3-covers (independent, dependent, (a, a, b)) plus one hidden term",
             "H2": "full 2-covers plus two hidden terms"}
NUM_TOL = 1e-8
TARGETS = {"D72": (7, 2), "W7": (7, 1)}


def geometry(which):
    n, k = TARGETS[which]
    return dc.Geometry(n, k, N1)


def canonical_json(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def sha256_json(obj):
    return hashlib.sha256(canonical_json(obj).encode()).hexdigest()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def lower_priority():
    try:
        os.nice(19)
    except OSError:
        pass


def git_commit():
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True,
                                       stderr=subprocess.DEVNULL).strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def write_hashed(path, body):
    body = dict(body)
    body.pop("sha256", None)
    body["sha256"] = sha256_json(body)
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(body, f)
        f.write("\n")
    os.replace(tmp, path)
    return body["sha256"]


def load_hashed(path, what):
    with open(path) as f:
        doc = json.load(f)
    body = {k: v for k, v in doc.items() if k != "sha256"}
    if sha256_json(body) != doc.get("sha256"):
        raise ValueError(f"{what} {path}: sha256 does not match its content")
    return doc


# ------------------------------------------------------------- census ----

def census_files(which, r=4):
    return sorted(glob.glob(os.path.join(DATA, f"census_{which}_{r}_*.json"))
                  + glob.glob(os.path.join(DATA, f"census_{which}_{r}.json")))


def merge_census(which, r=4, require_complete=True):
    """The union of the 4-cover census files (step_l_census.py), whose pivot
    ranges must tile [0, n_pivots) exactly once; returns (sorted covers,
    record with the file hashes and per-pivot seconds)."""
    files = census_files(which, r)
    ranges, covers, seconds, n_total, hashes = [], set(), {}, None, {}
    for fn in files:
        rec = json.load(open(fn))
        if rec["which"] != which or rec["r"] != r:
            raise ValueError(f"{fn}: not a {which} {r}-cover census")
        lo, hi = rec["pivots"]
        n_total = rec["n_pivots_total"] if n_total is None else n_total
        if rec["n_pivots_total"] != n_total:
            raise ValueError(f"{fn}: pivot count differs")
        ranges.append((lo, hi))
        covers.update(tuple(int(x) for x in c) for c in rec["covers"])
        for i, s in enumerate(rec["seconds_per_pivot"]):
            seconds[lo + i] = s
        hashes[os.path.basename(fn)] = sha256_file(fn)
    ranges.sort()
    pos = 0
    for lo, hi in ranges:
        if lo != pos:
            if require_complete:
                raise ValueError(f"{which} {r}-cover census: pivots {pos}..{lo - 1} missing or overlapping")
        pos = max(pos, hi)
    complete = ranges and ranges[0][0] == 0 and pos == n_total and all(
        ranges[i][1] == ranges[i + 1][0] for i in range(len(ranges) - 1))
    if require_complete and not complete:
        raise ValueError(f"{which} {r}-cover census incomplete: ranges {ranges} of {n_total} pivots")
    return sorted(covers), {"files": hashes, "ranges": ranges, "n_pivots": n_total, "complete": bool(complete),
                            "seconds_per_pivot": {str(k): v for k, v in sorted(seconds.items())}}


def load_degenerate(which, expect_sha256=None):
    path = os.path.join(DATA, f"degenerate_{which}.json")
    doc = json.load(open(path))
    body = {k: v for k, v in doc.items() if k not in ("sha256", "seconds")}
    if sha256_json(body) != doc["sha256"]:
        raise ValueError(f"{path}: sha256 does not match its content")
    if expect_sha256 is not None and doc["sha256"] != expect_sha256:
        raise ValueError(f"{path}: sha256 {doc['sha256'][:16]} differs from the partition's {expect_sha256[:16]}")
    return doc


def stage_items(which, covers4, deg):
    """(stage, cover, hidden) items of every stage, in a fixed order."""
    items = [("A", tuple(c), 0) for c in covers4]
    items += [("B", tuple(c), 0) for c in deg["dependent4"]]
    items += [("C", tuple(c), 0) for c in deg["repeated4"]]
    items += [("C", tuple(c), 0) for c in deg["cancelling_pairs"]]
    c3 = json.load(open(os.path.join(DATA, f"census_{which}_3.json")))
    items += [("H3", tuple(c), 1) for c in c3["covers"]]
    items += [("H3", tuple(c), 1) for c in deg["dependent3"] if tuple(c) not in {tuple(x) for x in c3["covers"]}]
    items += [("H3", tuple(c), 1) for c in deg["repeated3"]]
    items += [("H2", tuple(c), 2) for c in deg["covers2"]]
    return items


# --------------------------------------------------------------- hits ----

def term_from_codes(codes):
    c = np.asarray(codes, dtype=np.int64)
    return np.where(c > 0, FOURTH[(c - 1) % 4], 0).astype(complex)


def decide_terms(codes_list, geom):
    """Exact re-decision of a candidate decomposition given as phase codes:
    whether the Dicke target lies in the span of the terms mod P2 and
    numerically, the numerical rank, and the coefficients."""
    terms = [term_from_codes(c) for c in codes_list]
    A = np.column_stack(terms)
    psi = geom.full
    c, *_ = np.linalg.lstsq(A, psi, rcond=None)
    res = float(np.linalg.norm(A @ c - psi))
    rank = int(np.linalg.matrix_rank(A, tol=1e-8))
    F2 = Field(P2)
    U2 = F2.codes_to_field(np.array([np.asarray(x, dtype=np.int8) for x in codes_list]))
    r0 = _rank_mod(U2, P2)
    r1 = _rank_mod(np.vstack([U2, geom.table.reshape(-1) % P2]), P2)
    exact = bool(r0 == r1)
    numeric = bool(res < NUM_TOL)
    nonzero = bool(np.all(np.abs(c) > 1e-9))
    return {"exact_mod_p2": exact, "numeric": numeric, "agree": exact == numeric,
            "decomposition": exact and numeric and rank == len(terms) and nonzero,
            "span": exact and numeric, "rank": rank, "terms_count": len(terms),
            "independent": rank == len(terms), "nonzero": nonzero,
            "residual": res, "coeffs": [[float(z.real), float(z.imag)] for z in c]}


def hit_record(h, stage, cover, hidden, geom):
    codes = [exact_codes(t)[0].tolist() for t in h["terms"]]
    d = decide_terms(codes, geom)
    det = {"stage": stage, "cover": [int(u) for u in cover], "hidden": int(hidden), "terms": codes,
           "free_parameters": int(h.get("free_parameters", 0)),
           **{k: d[k] for k in ("exact_mod_p2", "numeric", "agree", "decomposition", "span", "rank",
                                "terms_count", "independent", "nonzero")}}
    return det, {"residual": d["residual"], "coeffs": d["coeffs"]}
