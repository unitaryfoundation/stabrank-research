"""Compiled census of the base covers of D(7,2) along three qubits at 000
(base target D(4,2) over the 36,720 four-qubit states), with the 2-adic
depth filter (RANK5_DESIGN.md, sections 3 and 4; kernel cpp/src/dicke_census.cpp).

    python census5.py D72 5 --pivots a b [--min-depth 2]   # 5-covers of pivots a..b-1 -> data/census5_D72_5_a_b.json
    python census5.py D72 4 --pivots a b [--min-depth -1]  # the rank-4 route through the same kernel (control)
    python census5.py D72 3                                # the complete 3-cover census
    python census5.py D72 control                          # controls against the stored census files and counts
    python census5.py D72 5 --pivots p p+1 --partners a b  # one pivot, partner chunk a..b-1 (the early pivots, split for the pod)
    python census5.py D72 bench --pivots a b [--r 5]       # throughput and the extrapolation over the work model
    python census5.py D72 work                             # per-pivot work model -> data/pivot_work_D72.json
    python census5.py D72 ranges --target-s S --ns-per-step NS   # work units of about S seconds for the pod chain
    python census5.py D72 merge                            # tile check, merged survivors -> data/census5_D72_5_merged.json
    python census5.py D72 summary                          # tile check and counts without the survivor list -> census5_D72_5_summary.json
    python census5.py D72 cache                            # per-unit cover caches data/census5_cache/<unit>.npy (+ .sha) for the stage A batches
    python census5.py D72 recheck --recheck K --recheck-seed S   # re-run K units and compare content hashes

The enumeration is the pivot/partner loop of step_l_census.py (one pivot per
orbit of the admissible group, the partner minimal in its stabilizer orbit,
members in orbits at or above the pivot's), moved into the kernel together
with the exact decision of every candidate over Z[i]. A census file keeps the
survivors (independent full covers of depth at least --min-depth) with their
valuations, the depth histogram of every independent full cover found, the
count of covers discarded by the filter, and the dependent spanning sets the
kernel met; its sha256 covers the decision content only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from fractions import Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "verify_challenge"))
sys.path.insert(0, HERE)

import dicke_cover as dc  # noqa: E402
import dicke_lib as dl  # noqa: E402

DATA = os.path.join(HERE, "data")
CONTENT_KEYS = ("which", "target", "base", "r", "pivots", "n_pivots_total", "partners", "n_partners_total", "min_depth",
                "N", "dictionary_sha256", "covers", "valuations", "depth_hist", "survivors", "discarded",
                "dependent_found_by_kernel", "dead_coefficient", "not_spanning")


def kernel():
    try:
        from stabrank import stabrank_core as core
    except ImportError:
        return None
    return core if hasattr(core, "dicke_census_pivot") else None


def canonical_json(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def sha256_json(obj):
    return hashlib.sha256(canonical_json(obj).encode()).hexdigest()


def git_commit():
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=HERE, capture_output=True, text=True,
                              check=True).stdout.strip()
    except Exception:  # noqa: BLE001
        marker = os.path.join(ROOT, "GIT_COMMIT")      # written by pod/rank5_pod_setup.sh (the pod has no .git)
        return open(marker).read().strip() if os.path.exists(marker) else None


def v2(n):
    n = int(n)
    assert n != 0
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


class Census:
    """The base-slice geometry of `which`, its dictionary and group (through
    DickeCoverEnumerator), and the kernel inputs."""

    def __init__(self, which, seed=17):
        self.which = which
        self.geom = dc.Geometry(7, 2, 3) if which == "D72" else dc.Geometry(7, 1, 3)
        self.E = dc.DickeCoverEnumerator(self.geom, 0, D=dl.load_dictionary(4), verbose=False, seed=seed)
        self.seed = seed
        self.core = kernel()
        if self.core is None:
            raise RuntimeError("stabrank_core without dicke_census_pivot: rebuild the extension")
        self.codes = np.ascontiguousarray(self.E.codes, dtype=np.int8)        # (N, 16) phase codes
        self.psi = np.ascontiguousarray(self.geom.table[0].astype(np.int64))  # delta_{4,2} as a 0/1 vector
        self.Q1 = np.ascontiguousarray(self.E.Q1, dtype=np.int64)
        self.dictionary_sha256 = hashlib.sha256(self.codes.tobytes()).hexdigest()
        self.N = self.E.N

    def n_pivots(self):
        return len(self.E.reps)

    def plan(self, p):
        i = int(self.E.reps[p])
        members, partners = self.E.pivot_plan(i)
        mask = np.zeros(self.N, dtype=np.uint8)
        mask[members] = 1
        return i, mask, np.ascontiguousarray(np.sort(partners).astype(np.int64))

    def work(self, p):
        """Inner-step counts of the kernel at r = 4 and r = 5 for pivot p: the
        members above each partner, summed, and their squares halved."""
        i, mask, partners = self.plan(p)
        members = np.flatnonzero(mask)
        above = np.array([(members > j).sum() for j in partners], dtype=float)
        return float(above.sum()), float((above ** 2).sum() / 2)

    def pivot(self, p, r, min_depth=-1, partner_range=None):
        """The kernel on orbit representative p, optionally on the partner
        chunk a..b-1 of its sorted partner list: (idx (n, r) int32 sorted rows,
        val (n, r) int8, flags (n, 4), stats with n_partners_total)."""
        i, mask, partners = self.plan(p)
        n_total = len(partners)
        if partner_range is not None:
            a, b = partner_range
            if not (0 <= a < b <= n_total):
                raise ValueError(f"partner chunk {a}..{b - 1} outside 0..{n_total - 1} of pivot {p}")
            partners = np.ascontiguousarray(partners[a:b])
        idx, val, flags, stats = self.core.dicke_census_pivot(self.Q1, self.codes, self.psi, i, partners, mask,
                                                              int(r), int(self.seed), int(min_depth))
        stats["n_partners_total"] = n_total
        return idx[:, :r], val[:, :r], flags, stats

    def decide(self, covers):
        """Exact decision of index tuples: (val (n, r), flags (n, 4))."""
        idx = np.ascontiguousarray(np.array(covers, dtype=np.int32).reshape(len(covers), -1))
        val, flags = self.core.dicke_census_decide(self.codes, self.psi, idx)
        return val[:, :idx.shape[1]], flags

    def valuations_fraction(self, cover):
        """Independent reference for the valuations: the unique coefficients of
        an independent cover by Gaussian elimination over Q (real and
        imaginary parts separately), v_pi(z) = v_2(N(z))."""
        idx = list(cover)
        r = len(idx)
        C = self.E.C[:, idx]                                    # (16, r) complex with entries 0, +-1, +-i
        RE, IM = np.rint(C.real).astype(int), np.rint(C.imag).astype(int)
        rows, rhs = [], []
        for x in range(C.shape[0]):
            rows.append([Fraction(int(RE[x, k])) for k in range(r)] + [Fraction(-int(IM[x, k])) for k in range(r)])
            rhs.append(Fraction(int(self.psi[x])))
            rows.append([Fraction(int(IM[x, k])) for k in range(r)] + [Fraction(int(RE[x, k])) for k in range(r)])
            rhs.append(Fraction(0))
        m, n = len(rows), 2 * r
        A = [row + [rhs[t]] for t, row in enumerate(rows)]
        ri = 0
        for col in range(n):
            pr = next((t for t in range(ri, m) if A[t][col] != 0), None)
            if pr is None:
                raise ValueError("dependent cover")
            A[ri], A[pr] = A[pr], A[ri]
            pv = A[ri][col]
            A[ri] = [a / pv for a in A[ri]]
            for t in range(m):
                if t != ri and A[t][col] != 0:
                    f = A[t][col]
                    A[t] = [a - f * b for a, b in zip(A[t], A[ri])]
            ri += 1
        for t in range(ri, m):
            if A[t][n] != 0:
                raise ValueError("the target is not in the span")
        sol = [A[t][n] for t in range(n)]
        out = []
        for k in range(r):
            nrm = sol[k] ** 2 + sol[r + k] ** 2
            if nrm == 0:
                raise ValueError("zero coefficient")
            out.append(v2(nrm.numerator) - v2(nrm.denominator))
        return out


# ------------------------------------------------------------- census ----

def run_range(C, r, lo, hi, min_depth, log=print, partner_range=None):
    """Census of pivots lo..hi-1 at r (or of one partner chunk of the single
    pivot lo); returns the record (without hashes)."""
    if partner_range is not None and hi != lo + 1:
        raise ValueError("a partner chunk needs a single pivot")
    covers, vals, dep = [], [], []
    n_partners_total = None
    hist = np.zeros(32, dtype=np.int64)
    stats_sum = {k: 0 for k in ("candidates", "triples", "members", "discarded", "dependent_spanning", "not_spanning",
                                "dead_coefficient", "slow_paths", "overflow")}
    times, per_pivot = [], []
    for m, p in enumerate(range(lo, hi)):
        t = time.time()
        idx, val, flags, st = C.pivot(p, r, min_depth, partner_range=partner_range)
        n_partners_total = st["n_partners_total"]
        times.append(time.time() - t)
        indep = (flags[:, 1] == 1) & (flags[:, 2] == 1)
        covers.append(idx[indep])
        vals.append(val[indep])
        for row in idx[flags[:, 1] == 0]:
            if C.E.is_full(tuple(int(v) for v in row)):
                dep.append([int(v) for v in row])
        hist += np.array(st["depth_hist"], dtype=np.int64)
        for k in stats_sum:
            stats_sum[k] += int(st[k])
        per_pivot.append({"pivot": p, "state": int(C.E.reps[p]), "survivors": int(indep.sum()),
                          "discarded": int(st["discarded"]), "candidates": int(st["candidates"]),
                          "triples": int(st["triples"]), "seconds": times[-1]})
        if m < 3 or m % 25 == 0 or times[-1] > 5:
            log(f"  pivot {p} (state {int(C.E.reps[p])}): {int(indep.sum())} survivors, {st['discarded']} discarded, "
                f"{st['candidates']} candidates, {st['triples']} triples, {times[-1]:.1f}s", flush=True)
    idx = np.concatenate(covers) if covers else np.zeros((0, r), dtype=np.int32)
    val = np.concatenate(vals) if vals else np.zeros((0, r), dtype=np.int8)
    order = np.lexsort(idx.T[::-1]) if len(idx) else np.zeros(0, dtype=int)
    idx, val = idx[order], val[order]
    if len(idx) > 1 and np.any(np.all(idx[1:] == idx[:-1], axis=1)):
        raise AssertionError("a cover was listed twice: the pivot/partner logic is broken")
    rec = {"which": C.which, "target": C.geom.label(), "base": C.geom.slice_label(0), "r": r, "pivots": [lo, hi],
           "n_pivots_total": C.n_pivots(), "min_depth": min_depth, "N": C.N, "dictionary_sha256": C.dictionary_sha256,
           "partners": list(partner_range) if partner_range is not None else None, "n_partners_total": n_partners_total,
           "covers": idx.tolist(), "valuations": val.astype(int).tolist(),
           "depth_hist": {str(d): int(h) for d, h in enumerate(hist) if h},
           "survivors": int(len(idx)), "discarded": stats_sum["discarded"],
           "dependent_found_by_kernel": sorted(dep), "dead_coefficient": stats_sum["dead_coefficient"],
           "not_spanning": stats_sum["not_spanning"],
           "candidates": stats_sum["candidates"], "triples": stats_sum["triples"], "members": stats_sum["members"],
           "slow_paths": stats_sum["slow_paths"], "overflow": stats_sum["overflow"],
           "seconds": float(sum(times)), "seconds_per_pivot": times, "per_pivot": per_pivot,
           "seed": C.seed, "kernel": C.core.dicke_census_version(), "git_commit": git_commit()}
    return rec


def finish(rec):
    rec["content_sha256"] = sha256_json({k: rec[k] for k in CONTENT_KEYS})
    rec["sha256"] = sha256_json({k: v for k, v in rec.items() if k != "sha256"})
    return rec


def census_path(which, r, lo, hi, n_total, partner_range=None):
    tag = f"_{lo}_{hi}" if (lo, hi) != (0, n_total) else ""
    if partner_range is not None:
        tag += f"_p{partner_range[0]}_{partner_range[1]}"
    return os.path.join(DATA, f"census5_{which}_{r}{tag}.json")


# ------------------------------------------------------- units, merge ----

def units(C, model, target_s, ns_per_step, overhead_s=0.5, r=5, log=print):
    """Work units of about target_s seconds: consecutive pivot ranges, and
    partner chunks of a pivot whose modeled time exceeds the target (the
    kernel is independent across partners, so a chunk of the sorted partner
    list is an exact piece of the pivot). Returns a list of (lo, hi, a, b)
    with a = b = None for a plain range."""
    key = "steps5" if r == 5 else "steps4"
    rows = model["rows"]
    out, lo, acc = [], 0, 0.0
    for p, row in enumerate(rows):
        t = row[key] * ns_per_step / 1e9 + overhead_s
        if t > target_s:
            if p > lo:
                out.append((lo, p, None, None))
            # split by partners: the work of partner j is (members above j)^2 / 2; the plan
            # gives the exact per-partner weights
            i, mask, partners = C.plan(p)
            members = np.flatnonzero(mask)
            w = np.array([(members > j).sum() for j in partners], dtype=float) ** 2 / 2 * ns_per_step / 1e9
            chunks = max(1, int(np.ceil(w.sum() / target_s)))
            bounds = [0]
            cum, step = np.cumsum(w), w.sum() / chunks
            for c in range(1, chunks):
                bounds.append(int(np.searchsorted(cum, c * step)))
            bounds.append(len(partners))
            bounds = sorted(set(bounds))
            for a, b in zip(bounds[:-1], bounds[1:]):
                out.append((p, p + 1, a, b))
            lo, acc = p + 1, 0.0
            continue
        if acc + t > target_s and p > lo:
            out.append((lo, p, None, None))
            lo, acc = p, 0.0
        acc += t
    if lo < len(rows):
        out.append((lo, len(rows), None, None))
    plain = sum(1 for u in out if u[2] is None)
    log(f"{len(out)} units of about {target_s}s at {ns_per_step} ns per step: {plain} pivot ranges, "
        f"{len(out) - plain} partner chunks over {len({u[0] for u in out if u[2] is not None})} split pivots; "
        f"modeled total {sum(row[key] for row in rows) * ns_per_step / 1e9 / 3600:.1f} CPU-h")
    return out


def census5_files(which, r=5):
    import glob
    return sorted(f for f in glob.glob(os.path.join(DATA, f"census5_{which}_{r}_*.json"))
                  if "merged" not in f and "summary" not in f)


def merge(C, r=5, log=print):
    """Check that the unit files tile the pivots (and the partners of every
    split pivot) exactly once with one min_depth, dictionary, and kernel;
    sum the counts; write the merged survivor list with its content hash.
    Returns the problems (empty when the merge passes)."""
    problems, recs = [], []
    for fn in census5_files(C.which, r):
        rec = json.load(open(fn))
        if rec.get("which") != C.which or rec.get("r") != r:
            problems.append(f"{fn}: not a {C.which} {r}-cover census")
            continue
        if sha256_json({k: rec[k] for k in CONTENT_KEYS}) != rec.get("content_sha256"):
            problems.append(f"{fn}: content hash does not match its content")
        recs.append((os.path.basename(fn), rec))
    if not recs:
        return ["no census files"]
    n_total = C.n_pivots()
    covered = {}                                   # pivot -> list of partner chunks or "all"
    for fn, rec in recs:
        lo, hi = rec["pivots"]
        if rec["partners"] is None:
            for p in range(lo, hi):
                covered.setdefault(p, []).append("all")
        else:
            covered.setdefault(lo, []).append(tuple(rec["partners"]) + (rec["n_partners_total"],))
    for p in range(n_total):
        parts = covered.get(p)
        if not parts:
            problems.append(f"pivot {p} missing")
        elif parts == ["all"]:
            continue
        elif "all" in parts:
            problems.append(f"pivot {p} covered twice")
        else:
            chunks = sorted(parts)
            n_part = {c[2] for c in chunks}
            if len(n_part) != 1 or [c[0] for c in chunks] != [0] + [c[1] for c in chunks[:-1]] or chunks[-1][1] != n_part.pop():
                problems.append(f"pivot {p}: partner chunks {chunks} do not tile its partner list")
    keys = {"min_depth": set(), "dictionary_sha256": set(), "kernel": set(), "N": set(), "seed": set()}
    for _, rec in recs:
        for k in keys:
            keys[k].add(json.dumps(rec.get(k)))
    for k, v in keys.items():
        if len(v) != 1:
            problems.append(f"{k} differs across files: {sorted(v)}")
    covers, vals, dep = [], [], []
    hist, discarded, cand, secs = {}, 0, 0, 0.0
    for _, rec in recs:
        covers += rec["covers"]
        vals += rec["valuations"]
        dep += rec["dependent_found_by_kernel"]
        for d, h in rec["depth_hist"].items():
            hist[d] = hist.get(d, 0) + h
        discarded += rec["discarded"]
        cand += rec["candidates"]
        secs += rec["seconds"]
    order = sorted(range(len(covers)), key=lambda t: covers[t])
    covers, vals = [covers[t] for t in order], [vals[t] for t in order]
    if any(covers[t] == covers[t + 1] for t in range(len(covers) - 1)):
        problems.append("a survivor appears in two files")
    out = {"which": C.which, "r": r, "n_pivots_total": n_total, "min_depth": recs[0][1]["min_depth"], "N": C.N,
           "dictionary_sha256": C.dictionary_sha256, "kernel": recs[0][1]["kernel"],
           "files": {fn: rec["content_sha256"] for fn, rec in recs}, "complete": not problems,
           "covers": covers, "valuations": vals, "dependent_found_by_kernel": sorted(dep),
           "depth_hist": dict(sorted(hist.items())), "survivors": len(covers), "discarded": discarded,
           "candidates": cand, "cpu_seconds": secs}
    out["content_sha256"] = sha256_json({k: out[k] for k in ("which", "r", "n_pivots_total", "min_depth", "N",
                                                              "dictionary_sha256", "covers", "valuations",
                                                              "dependent_found_by_kernel", "depth_hist", "survivors",
                                                              "discarded")})
    path = os.path.join(DATA, f"census5_{C.which}_{r}_merged.json")
    with open(path, "w") as f:
        json.dump(out, f)
    log(f"merged {len(recs)} files: {len(covers)} survivors at depth >= {out['min_depth']}, {discarded} discarded, "
        f"depth histogram {out['depth_hist']}, {len(dep)} dependent, {cand} candidates, {secs / 3600:.1f} CPU-h; "
        f"{'complete' if not problems else 'INCOMPLETE'}; content sha256 {out['content_sha256'][:16]}; wrote {path}")
    for p in problems:
        log("  " + p)
    return problems


def _summary_file(args):
    """The per-file facts of the summary (worker): name, problems, pivots,
    partners, n_partners_total, content hash, counts, keys, depth histogram."""
    fn, which, r = args
    rec = json.load(open(fn))
    name = os.path.basename(fn)
    problems = []
    if rec.get("which") != which or rec.get("r") != r:
        return {"name": name, "problems": [f"{name}: not a {which} {r}-cover census"], "skip": True}
    if sha256_json({k: rec[k] for k in CONTENT_KEYS}) != rec.get("content_sha256"):
        problems.append(f"{name}: content hash does not match its content")
    if len(rec["covers"]) != rec["survivors"]:
        problems.append(f"{name}: survivors {rec['survivors']} but {len(rec['covers'])} covers listed")
    return {"name": name, "problems": problems, "skip": False, "pivots": rec["pivots"], "partners": rec["partners"],
            "n_partners_total": rec.get("n_partners_total"), "content_sha256": rec["content_sha256"],
            "survivors": rec["survivors"], "discarded": rec["discarded"], "candidates": rec["candidates"],
            "seconds": rec["seconds"], "dependent": len(rec["dependent_found_by_kernel"]),
            "depth_hist": rec["depth_hist"], "keys": {k: json.dumps(rec.get(k)) for k in ("min_depth", "dictionary_sha256", "kernel", "N", "seed")}}


CACHE = os.path.join(DATA, "census5_cache")


def _cache_file(args):
    """Worker: the covers of one unit file as data/census5_cache/<name>.npy
    (int32, survivors x r) with the sidecar <name>.sha holding the verified
    content hash; skipped when the sidecar already holds the file's hash."""
    fn, r = args
    name = os.path.basename(fn)
    npy, sha = os.path.join(CACHE, name + ".npy"), os.path.join(CACHE, name + ".sha")
    rec = json.load(open(fn))
    if sha256_json({k: rec[k] for k in CONTENT_KEYS}) != rec.get("content_sha256"):
        return name, "content hash does not match"
    if os.path.exists(sha) and open(sha).read().strip() == rec["content_sha256"] and os.path.exists(npy):
        return name, "present"
    arr = np.array(rec["covers"], dtype=np.int32).reshape(-1, r)
    if len(arr) != rec["survivors"]:
        return name, f"survivors {rec['survivors']} but {len(arr)} covers"
    np.save(npy + ".tmp.npy", arr)
    os.replace(npy + ".tmp.npy", npy)
    with open(sha, "w") as f:
        f.write(rec["content_sha256"] + "\n")
    return name, f"cached {len(arr)}"


def cache(C, r=5, log=print, procs=None):
    """Build the per-unit cover caches (deep5.load_unit reads them by memory
    map, so a stage A batch reads its 20,000 covers instead of parsing a
    unit file of up to 2.7 GB); parallel over files. Returns the problems."""
    os.makedirs(CACHE, exist_ok=True)
    files = census5_files(C.which, r)
    procs = procs or min(16, os.cpu_count() or 1)
    from multiprocessing import Pool
    with Pool(procs) as pool:
        out = pool.map(_cache_file, [(fn, r) for fn in files], chunksize=1)
    problems = [f"{n}: {m}" for n, m in out if not (m == "present" or m.startswith("cached"))]
    log(f"cache: {sum(1 for _, m in out if m.startswith('cached'))} units written, "
        f"{sum(1 for _, m in out if m == 'present')} present, {len(problems)} problems")
    for pr in problems:
        log("  " + pr)
    return problems


def summary(C, r=5, log=print, procs=None):
    """The merge without the concatenated survivor list: checks the tiling
    of the unit files (pivots and partner chunks), their content hashes and
    common settings, sums the counts, and writes census5_<which>_<r>_summary.json
    with one line per unit (file, content hash, survivors), the depth
    histogram, and a content hash over the per-unit hashes. The survivor
    lists stay in the unit files, which the stage A batches read by name and
    hash. The per-file pass (42 GB of unit files at D(7,2)) runs in
    `procs` processes (default 16). Returns the
    problems (empty when the summary is complete)."""
    problems, units = [], []
    n_total = C.n_pivots()
    covered = {}
    keys = {"min_depth": set(), "dictionary_sha256": set(), "kernel": set(), "N": set(), "seed": set()}
    hist, discarded, cand, secs, survivors, dep = {}, 0, 0, 0.0, 0, 0
    files = census5_files(C.which, r)
    procs = procs or min(16, os.cpu_count() or 1)      # the largest unit files parse to tens of GB each
    if procs > 1 and len(files) > 1:
        from multiprocessing import Pool
        with Pool(procs) as pool:
            facts = pool.map(_summary_file, [(fn, C.which, r) for fn in files], chunksize=1)
    else:
        facts = [_summary_file((fn, C.which, r)) for fn in files]
    for f in facts:
        problems += f["problems"]
        if f["skip"]:
            continue
        lo, hi = f["pivots"]
        if f["partners"] is None:
            for p in range(lo, hi):
                covered.setdefault(p, []).append("all")
        else:
            covered.setdefault(lo, []).append(tuple(f["partners"]) + (f["n_partners_total"],))
        for k in keys:
            keys[k].add(f["keys"][k])
        for d, h in f["depth_hist"].items():
            hist[d] = hist.get(d, 0) + h
        discarded += f["discarded"]
        cand += f["candidates"]
        secs += f["seconds"]
        survivors += f["survivors"]
        dep += f["dependent"]
        units.append({"file": f["name"], "content_sha256": f["content_sha256"], "survivors": f["survivors"],
                      "pivots": f["pivots"], "partners": f["partners"], "seconds": f["seconds"]})
    if not units:
        return ["no census files"]
    for p in range(n_total):
        parts = covered.get(p)
        if not parts:
            problems.append(f"pivot {p} missing")
        elif parts == ["all"]:
            continue
        elif "all" in parts:
            problems.append(f"pivot {p} covered twice")
        else:
            chunks = sorted(parts)
            n_part = {c[2] for c in chunks}
            if len(n_part) != 1 or [c[0] for c in chunks] != [0] + [c[1] for c in chunks[:-1]] or chunks[-1][1] != n_part.pop():
                problems.append(f"pivot {p}: partner chunks {chunks} do not tile its partner list")
    for k, v in keys.items():
        if len(v) != 1:
            problems.append(f"{k} differs across files: {sorted(v)}")
    units.sort(key=lambda u: u["file"])
    out = {"which": C.which, "r": r, "n_pivots_total": n_total, "min_depth": json.loads(sorted(keys["min_depth"])[0]),
           "N": C.N, "dictionary_sha256": C.dictionary_sha256, "kernel": json.loads(sorted(keys["kernel"])[0]),
           "complete": not problems, "units": units, "n_units": len(units), "survivors": survivors,
           "discarded": discarded, "dependent_found_by_kernel": dep, "depth_hist": dict(sorted(hist.items())),
           "candidates": cand, "cpu_seconds": secs, "problems": problems}
    out["content_sha256"] = sha256_json({k: out[k] for k in ("which", "r", "n_pivots_total", "min_depth", "N",
                                                              "dictionary_sha256", "units", "survivors", "discarded",
                                                              "depth_hist", "complete")})
    path = os.path.join(DATA, f"census5_{C.which}_{r}_summary.json")
    with open(path, "w") as f:
        json.dump(out, f)
    log(f"summary of {len(units)} unit files: {survivors} survivors at depth >= {out['min_depth']}, {discarded} discarded, "
        f"depth histogram {out['depth_hist']}, {dep} dependent, {cand} candidates, {secs / 3600:.1f} CPU-h; "
        f"{'complete' if not problems else 'INCOMPLETE'}; content sha256 {out['content_sha256'][:16]}; wrote {path}")
    for p in problems[:20]:
        log("  " + p)
    return problems


def recheck(C, k, seed, r=5, log=print):
    """Re-run k unit files drawn by seed and compare content hashes."""
    files = census5_files(C.which, r)
    rng = np.random.default_rng(seed)
    pick = sorted(rng.choice(len(files), size=min(k, len(files)), replace=False).tolist())
    problems = []
    for t in pick:
        rec = json.load(open(files[t]))
        lo, hi = rec["pivots"]
        pr = tuple(rec["partners"]) if rec["partners"] is not None else None
        t0 = time.time()
        new = finish(run_range(C, r, lo, hi, rec["min_depth"], log=lambda *a, **kw: None, partner_range=pr))
        same = new["content_sha256"] == rec["content_sha256"]
        log(f"  {os.path.basename(files[t])}: {time.time() - t0:.0f}s, content hash stored {rec['content_sha256'][:16]} "
            f"re-run {new['content_sha256'][:16]} {'MATCH' if same else 'DIFFERENT'}")
        if not same:
            problems.append(os.path.basename(files[t]))
    log(f"recheck of {len(pick)} units (seed {seed}): {'PASSED' if not problems else 'FAILED ' + str(problems)}")
    return problems


# ----------------------------------------------------------- controls ----

def control(C, log=print):
    """Controls against the stored census files and the exact counts of
    genesis/dicke/proofs/rank5_costing_counts.json. Raises on a mismatch."""
    problems = []
    t0 = time.time()
    # r = 3: the complete census (3,317 independent and 1 dependent full 3-cover)
    rec = run_range(C, 3, 0, C.n_pivots(), -1, log=lambda *a, **k: None)
    stored = json.load(open(os.path.join(DATA, "census_D72_3.json")))
    got = sorted([list(c) for c in rec["covers"]] + rec["dependent_found_by_kernel"])
    want = sorted(stored["covers"])
    log(f"r = 3, all {C.n_pivots()} pivots: {rec['survivors']} independent + {len(rec['dependent_found_by_kernel'])} "
        f"dependent full 3-covers in {rec['seconds']:.1f}s; stored {len(want)} ({stored['independent']} independent); "
        f"depth histogram {rec['depth_hist']}")
    if got != want:
        problems.append(f"r = 3: {len(set(map(tuple, got)) - set(map(tuple, want)))} new, "
                        f"{len(set(map(tuple, want)) - set(map(tuple, got)))} missing")
    if rec["depth_hist"] != {"0": 1061, "1": 845, "2": 1168, "3": 226, "4": 17}:
        problems.append(f"r = 3 depth histogram {rec['depth_hist']} differs from the costing counts")
    # r = 4: the stored pivots 0, 1, 240, 340 and the exact depth counts on them
    hist = {}
    for fn, lo, hi in [("census_D72_4_0_1.json", 0, 1), ("census_D72_4_240_241.json", 240, 241),
                       ("census_D72_4_340_341.json", 340, 341)]:
        rec = run_range(C, 4, lo, hi, -1, log=lambda *a, **k: None)
        stored = json.load(open(os.path.join(DATA, fn)))
        got = sorted([list(c) for c in rec["covers"]] + rec["dependent_found_by_kernel"])
        want = sorted(stored["covers"])
        log(f"r = 4, pivots {lo}..{hi - 1}: {rec['survivors']} independent full 4-covers in {rec['seconds']:.1f}s "
            f"(stored {len(want)}, Python {stored['seconds']:.0f}s), {rec['candidates']} candidates; "
            f"depth histogram {rec['depth_hist']}")
        if got != want:
            problems.append(f"r = 4 pivots {lo}..{hi - 1}: {len(set(map(tuple, got)) - set(map(tuple, want)))} new, "
                            f"{len(set(map(tuple, want)) - set(map(tuple, got)))} missing")
        for d, h in rec["depth_hist"].items():
            hist[d] = hist.get(d, 0) + h
    want_hist = {"0": 4080, "1": 2036, "2": 2292, "3": 149, "4": 15}
    log(f"r = 4 depth histogram over pivots 0, 1, 240, 340: {dict(sorted(hist.items()))} "
        f"(costing counts {want_hist}; survivors {sum(h for d, h in hist.items() if int(d) >= 2)} of 8,572 expected 2,456)")
    if hist != want_hist:
        problems.append(f"r = 4 depth histogram {hist} differs from the costing counts {want_hist}")
    # r = 5: pivot 340 (1,103 covers, NOTES 8.12), pivots 337..354 (23,072 covers, 11,556 of depth >= 2), pivot 320 (586, all >= 2)
    rec = run_range(C, 5, 340, 341, -1, log=lambda *a, **k: None)
    log(f"r = 5, pivot 340: {rec['survivors']} independent full 5-covers in {rec['seconds']:.2f}s (NOTES 8.12: 1,103 in "
        f"30.8 s of Python), {rec['candidates']} candidates, {rec['triples']} triples; depth histogram {rec['depth_hist']}")
    if rec["survivors"] != 1103:
        problems.append(f"r = 5 pivot 340: {rec['survivors']} covers, expected 1,103")
    rec = run_range(C, 5, 337, 355, -1, log=lambda *a, **k: None)
    surv = sum(h for d, h in rec["depth_hist"].items() if int(d) >= 2)
    log(f"r = 5, pivots 337..354: {rec['survivors']} covers in {rec['seconds']:.1f}s, depth histogram {rec['depth_hist']}, "
        f"{surv} of depth >= 2 (costing counts: 23,072 and 11,556)")
    if rec["survivors"] != 23072 or surv != 11556 or rec["depth_hist"] != {"1": 11516, "2": 9141, "3": 2206, "4": 201, "5": 8}:
        problems.append(f"r = 5 pivots 337..354: {rec['survivors']} covers, {surv} survivors, histogram {rec['depth_hist']}")
    rec = run_range(C, 5, 320, 321, 2, log=lambda *a, **k: None)
    log(f"r = 5, pivot 320 with the filter at depth 2: {rec['survivors']} survivors, {rec['discarded']} discarded in "
        f"{rec['seconds']:.1f}s (costing counts: 586, all of depth 2)")
    if rec["survivors"] != 586 or rec["discarded"] != 0 or rec["depth_hist"] != {"2": 586}:
        problems.append(f"r = 5 pivot 320: {rec['survivors']} survivors, {rec['discarded']} discarded, {rec['depth_hist']}")
    # valuations against the Fraction reference on a sample of the pivot-340 covers
    rng = np.random.default_rng(3)
    covers = [tuple(c) for c in rec["covers"]]
    pick = [covers[k] for k in rng.choice(len(covers), size=min(60, len(covers)), replace=False)]
    val, flags = C.decide(pick)
    bad = 0
    for row, v, f in zip(pick, val, flags):
        ref = C.valuations_fraction(row)
        if list(int(x) for x in v) != ref or int(f[0]) != -min(ref) or f[1] != 1 or f[2] != 1 or f[3] != 1:
            bad += 1
    log(f"valuations of {len(pick)} covers against the Fraction reference: {bad} disagreements")
    if bad:
        problems.append(f"{bad} valuation disagreements")
    log(f"controls finished in {time.time() - t0:.0f}s: {'PASSED' if not problems else 'FAILED'}")
    for p in problems:
        log("  " + p)
    return problems


# ------------------------------------------------------------- bench ----

def work_model(C, path, log=print):
    if os.path.exists(path):
        return json.load(open(path))
    t = time.time()
    rows = []
    for p in range(C.n_pivots()):
        w4, w5 = C.work(p)
        i, mask, partners = C.plan(p)
        rows.append({"pivot": p, "state": i, "members": int(mask.sum()), "partners": int(len(partners)),
                     "steps4": w4, "steps5": w5})
    out = {"which": C.which, "n_pivots": C.n_pivots(), "rows": rows, "total_steps4": sum(r["steps4"] for r in rows),
           "total_steps5": sum(r["steps5"] for r in rows), "seconds": time.time() - t}
    json.dump(out, open(path, "w"))
    log(f"work model: {out['total_steps5']:.3e} inner steps at r = 5, {out['total_steps4']:.3e} at r = 4, "
        f"{out['seconds']:.0f}s; wrote {path}")
    return out


def bench(C, r, lo, hi, min_depth, log=print):
    model = work_model(C, os.path.join(DATA, f"pivot_work_{C.which}.json"), log=log)
    rows = {row["pivot"]: row for row in model["rows"]}
    key = "steps5" if r == 5 else "steps4"
    tot_steps, tot_time = 0.0, 0.0
    for p in range(lo, hi):
        t = time.time()
        idx, val, flags, st = C.pivot(p, r, min_depth)
        dt = time.time() - t
        steps = rows[p][key]
        tot_steps += steps
        tot_time += dt
        log(f"  pivot {p}: {rows[p]['members']} members, {rows[p]['partners']} partners, {steps:.3e} steps, "
            f"{len(idx)} survivors, {st['discarded']} discarded, {st['candidates']} candidates, {dt:.2f}s, "
            f"{1e9 * dt / max(steps, 1):.2f} ns per step")
    ns = 1e9 * tot_time / max(tot_steps, 1)
    total = model["total_steps5" if r == 5 else "total_steps4"]
    log(f"pivots {lo}..{hi - 1} at r = {r}: {tot_time:.1f}s over {tot_steps:.3e} steps, {ns:.2f} ns per step; "
        f"full census {total:.3e} steps -> {total * ns / 1e9 / 3600:.1f} CPU-h at this rate")
    big = sorted(model["rows"], key=lambda row: -row[key])[:5]
    log("  largest pivots: " + ", ".join(f"{row['pivot']} ({row[key] * ns / 1e9 / 3600:.1f} h)" for row in big))
    return ns, total


# --------------------------------------------------------------- main ----

def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("which", choices=["D72", "W7"])
    ap.add_argument("mode", help="3, 4, 5, control, bench, or work")
    ap.add_argument("--pivots", nargs=2, type=int, default=None)
    ap.add_argument("--partners", nargs=2, type=int, default=None, help="partner chunk a b of a single pivot")
    ap.add_argument("--target-s", type=float, default=3600.0)
    ap.add_argument("--ns-per-step", type=float, default=None)
    ap.add_argument("--recheck", type=int, default=3)
    ap.add_argument("--recheck-seed", type=int, default=20261001)
    ap.add_argument("--min-depth", type=int, default=None, help="default 2 at r = 5, -1 (keep all) otherwise")
    ap.add_argument("--r", type=int, default=5)
    ap.add_argument("--seed", type=int, default=17)
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    t0 = time.time()
    C = Census(a.which, seed=a.seed)
    print(f"{C.geom.label()} along 3 qubits, base 000 -> {C.geom.slice_label(0)}: {C.N} states, {C.n_pivots()} pivot "
          f"orbits, kernel {C.core.dicke_census_version()}, dictionary {C.dictionary_sha256[:16]}; "
          f"{time.time() - t0:.1f}s", flush=True)
    if a.mode == "control":
        problems = control(C)
        return 1 if problems else 0
    if a.mode == "work":
        work_model(C, os.path.join(DATA, f"pivot_work_{C.which}.json"))
        return 0
    if a.mode == "merge":
        return 1 if merge(C, a.r) else 0
    if a.mode == "summary":
        return 1 if summary(C, a.r) else 0
    if a.mode == "cache":
        return 1 if cache(C, a.r) else 0
    if a.mode == "recheck":
        return 1 if recheck(C, a.recheck, a.recheck_seed, a.r) else 0
    if a.mode == "ranges":
        model = work_model(C, os.path.join(DATA, f"pivot_work_{C.which}.json"), log=lambda *x, **k: print(*x, file=sys.stderr))
        if a.ns_per_step is None:
            ap.error("ranges needs --ns-per-step (from bench)")
        for lo, hi, pa, pb in units(C, model, a.target_s, a.ns_per_step, r=a.r,
                                    log=lambda *x, **k: print(*x, file=sys.stderr)):
            print(f"{lo} {hi}" + (f" {pa} {pb}" if pa is not None else ""))
        return 0
    lo, hi = a.pivots if a.pivots else (0, C.n_pivots())
    if a.mode == "bench":
        bench(C, a.r, lo, hi, 2 if a.min_depth is None else a.min_depth)
        return 0
    r = int(a.mode)
    min_depth = a.min_depth if a.min_depth is not None else (2 if r == 5 else -1)
    pr = tuple(a.partners) if a.partners else None
    rec = finish(run_range(C, r, lo, hi, min_depth, partner_range=pr))
    path = a.out or census_path(a.which, r, lo, hi, C.n_pivots(), pr)
    with open(path, "w") as f:
        json.dump(rec, f)
    print(f"{C.geom.label()} full {r}-covers of {C.geom.slice_label(0)}, pivots {lo}..{hi - 1} of {C.n_pivots()}: "
          f"{rec['survivors']} survivors at depth >= {min_depth}, {rec['discarded']} discarded, depth histogram "
          f"{rec['depth_hist']}, {len(rec['dependent_found_by_kernel'])} dependent, {rec['candidates']} candidates, "
          f"{rec['seconds']:.0f}s; content sha256 {rec['content_sha256'][:16]}; wrote {path}")
    print(f"total {time.time() - t0:.0f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
