"""Orbit reduction of the rank-5 item lists at D(7,2) under the symmetry
groups of symmetry5.py (RANK5_DESIGN.md, section "Perlmutter route").

    python orbits5.py D72 count [--group G|Gp] [--routes R1,R1p,R2,R3,repeated] [--part i/n] [--limit N]
                               [--procs P] [--write]
    python orbits5.py D72 merge [--group G|Gp] [--write]   # union of per-route count files
    python orbits5.py D72 measured      # the orbit data of the measured class-B items

The class-B list of lists5.py (70,352,543 dependent five-covers of distinct
states) is the merge of the routes R1, R1', R2, R3, deduplicated as sorted
index tuples only. R1 and R1' run over the census 4-covers (one 4-cover
per pivot/partner class, a partial G-reduction), R2 over the 3-covers
(likewise), R3 over the SIX full 2-covers (the complete list, no
reduction) and every dependent triple: so the five-covers are reduced by
no group at all beyond the choice of their 4- or 3-sub-cover, and a
five-cover appears once per sub-cover route that produces it. The
class-C list (repeated multisets) is likewise unreduced.

This module canonicalizes every item under a permutation group of the
dictionary: the canonical form of a (multi)set is the lexicographically
least sorted image under the group, encoded as a pair of 64-bit keys
(hi = a0 N + a1, lo = (a2 N + a3) N + a4 with N = 36,720). The orbit
count is the number of distinct keys; the stabilizer order of an item
is the number of group elements fixing it (orbit size = order /
stabilizer). Routes are read from the part files in data/lists5_parts so
that each orbit is attributed to every route that produced a member.
Records: data/orbits5_D72_<group>.npz (the unique keys with orbit size,
kappa, route mask, and the decoded representative) and
results/D72_rank5/orbits/orbits5_D72_<group>.json (counts and hashes).
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import os
import re
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

DATA = os.path.join(HERE, "data")
PARTS = os.path.join(DATA, "lists5_parts")
RESULTS = os.path.join(HERE, "results", "D72_rank5", "orbits")
N = 36720
ROUTES = ["R1", "R1p", "R2", "R3", "repeated"]

_GROUP = None


def load_group(which="Gp"):
    """The group as an array (order x N) of permutations, closed from the
    stored generators."""
    z = np.load(os.path.join(DATA, "symmetry5_D72.npz"))
    gens = z["G_generators"] if which == "G" else z["Gp_generators"]
    ident = np.arange(N, dtype=np.int32)
    seen = {ident.tobytes(): ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for h in frontier:
            for p in gens:
                k = p[h].astype(np.int32)
                kb = k.tobytes()
                if kb not in seen:
                    seen[kb] = k
                    nxt.append(k)
        frontier = nxt
    G = np.array(list(seen.values()), dtype=np.int32)
    expect = int(z["G_order"] if which == "G" else z["Gp_order"])
    assert len(G) == expect, (len(G), expect)
    return G


def parse_covers(blob, width=5):
    """Integer rows from the bytes of a JSON list of lists."""
    tr = bytes.maketrans(b"[],", b"   ")
    arr = np.fromstring(blob.translate(tr).decode(), dtype=np.int64, sep=" ")
    assert arr.size % width == 0, arr.size
    return arr.reshape(-1, width).astype(np.int32)


def read_part(path):
    """(route, covers, kappa or pattern) of one part file, parsed at byte level."""
    raw = open(path, "rb").read()
    m = re.search(rb'"route": "([A-Za-z0-9]+)"', raw)
    route = m.group(1).decode()
    i = raw.index(b'"covers": [') + len(b'"covers": ')
    j = raw.index(b']]', i) + 2 if raw[i:i + 2] == b"[[" else raw.index(b"]", i) + 1
    covers = parse_covers(raw[i:j]) if j - i > 2 else np.zeros((0, 5), dtype=np.int32)
    kap = None
    k = raw.find(b'"kappa": [')
    if k >= 0:
        k += len(b'"kappa": ')
        e = raw.index(b"]", k) + 1
        kap = np.fromstring(raw[k:e].translate(bytes.maketrans(b"[],", b"   ")).decode(), dtype=np.int64, sep=" ").astype(np.int8)
    p = raw.find(b'"pattern": [')
    if p >= 0:
        p += len(b'"pattern": ')
        e = raw.index(b"]", p) + 1
        pats = json.loads(raw[p:e])
        kap = np.array([{"2,1,1,1": 11, "2,2,1": 12, "3,1,1": 13, "3,2": 14, "4,1": 15}[s] for s in pats], dtype=np.int8)
    return route, covers, kap


def keys_of(rows):
    """(hi, lo) uint64 keys of sorted rows (n x 5)."""
    r = rows.astype(np.uint64)
    hi = r[:, 0] * np.uint64(N) + r[:, 1]
    lo = (r[:, 2] * np.uint64(N) + r[:, 3]) * np.uint64(N) + r[:, 4]
    return hi, lo


def decode(hi, lo):
    n = np.uint64(N)
    a0, a1 = hi // n, hi % n
    a4 = lo % n
    t = lo // n
    a3, a2 = t % n, t // n
    return np.stack([a0, a1, a2, a3, a4], axis=1).astype(np.int32)


NETWORK5 = [(0, 1), (3, 4), (2, 4), (2, 3), (0, 3), (0, 2), (1, 4), (1, 3), (1, 2)]


def sort5(cols):
    """Sorts five equal-length integer arrays elementwise (a sorting network),
    returning the five sorted columns; faster than np.sort along axis 1."""
    c = list(cols)
    for i, j in NETWORK5:
        lo, hi = np.minimum(c[i], c[j]), np.maximum(c[i], c[j])
        c[i], c[j] = lo, hi
    return c


def keys_of_cols(c):
    n = np.uint64(N)
    hi = c[0].astype(np.uint64) * n + c[1].astype(np.uint64)
    lo = (c[2].astype(np.uint64) * n + c[3].astype(np.uint64)) * n + c[4].astype(np.uint64)
    return hi, lo


def canon_chunk(rows):
    """Canonical keys and stabilizer orders of the rows under the module group."""
    G = _GROUP
    rows = np.sort(rows, axis=1)
    hi0, lo0 = keys_of(rows)
    best_hi, best_lo = hi0.copy(), lo0.copy()
    stab = np.zeros(len(rows), dtype=np.int32)
    cols = [np.ascontiguousarray(rows[:, k]) for k in range(5)]
    for p in G:
        hi, lo = keys_of_cols(sort5([p[c] for c in cols]))
        stab += (hi == hi0) & (lo == lo0)
        better = (hi < best_hi) | ((hi == best_hi) & (lo < best_lo))
        best_hi = np.where(better, hi, best_hi)
        best_lo = np.where(better, lo, best_lo)
    return best_hi, best_lo, stab


def canon_chunk_brute(rows):
    return canon_chunk(rows)


# ------------------------------------------------------ coset canonical form --
# The least element of the canonical image of T is a0 = min over members t of
# root(t) (the least index in the orbit of t), and the group elements that
# achieve it are the cosets Stab(a0) o g_t over the members t with root a0,
# where g_t is any fixed element with g_t(t) = a0. The canonical form is the
# minimum over those cosets only, and the stabilizer of T is counted on them:
# g = g_{t'}^{-1} h g_t fixes T iff h(g_t T) = g_{t'} T as sorted multisets.

_ROOTS = _GIDX = _STAB = None


def _init(group):
    global _GROUP, _ROOTS, _GIDX, _STAB
    _GROUP = group
    _ROOTS = group.min(axis=0)
    gidx = np.zeros(N, dtype=np.int32)
    for s in range(0, N, 2048):
        blk = group[:, s:s + 2048] == _ROOTS[None, s:s + 2048]
        gidx[s:s + 2048] = np.argmax(blk, axis=0)
    _GIDX = gidx
    _STAB = {}
    for a0 in np.unique(_ROOTS).tolist():
        _STAB[a0] = np.flatnonzero(group[:, a0] == a0).astype(np.int32)


def canon_chunk_coset(rows):
    G, roots, gidx = _GROUP, _ROOTS, _GIDX
    rows = np.sort(rows, axis=1)
    n, w = rows.shape
    R = roots[rows]
    a0 = R.min(axis=1)
    # pair rows (item i, member t with root a0), distinct members only
    pr_i, pr_t = [], []
    for k in range(w):
        m = R[:, k] == a0
        if k:
            m &= rows[:, k] != rows[:, k - 1]
        idx = np.flatnonzero(m)
        pr_i.append(idx), pr_t.append(rows[idx, k])
    pr_i, pr_t = np.concatenate(pr_i), np.concatenate(pr_t)
    order = np.argsort(pr_i, kind="stable")
    pr_i, pr_t = pr_i[order], pr_t[order]
    # translated tuples T' = g_t(T), sorted; their keys are the stabilizer targets
    Tp = np.sort(G[gidx[pr_t][:, None], rows[pr_i]], axis=1)      # g_t applied to the members of T, per pair row
    thi, tlo = keys_of(Tp)
    # per item: the keys of all its pair rows (up to w), padded
    starts = np.searchsorted(pr_i, np.arange(n))
    counts = np.bincount(pr_i, minlength=n)
    tgt_hi = np.full((n, w), np.iinfo(np.uint64).max, dtype=np.uint64)
    tgt_lo = np.zeros((n, w), dtype=np.uint64)
    for j in range(w):
        sel = np.flatnonzero(counts > j)
        tgt_hi[sel, j] = thi[starts[sel] + j]
        tgt_lo[sel, j] = tlo[starts[sel] + j]
    best_hi = np.full(n, np.iinfo(np.uint64).max, dtype=np.uint64)
    best_lo = np.zeros(n, dtype=np.uint64)
    stab = np.zeros(n, dtype=np.int64)
    pa0 = a0[pr_i]
    for a in np.unique(pa0).tolist():
        sel = np.flatnonzero(pa0 == a)
        items = pr_i[sel]
        cols = [np.ascontiguousarray(Tp[sel, k]) for k in range(w)]
        th, tl = tgt_hi[items], tgt_lo[items]
        bh = np.full(len(sel), np.iinfo(np.uint64).max, dtype=np.uint64)
        bl = np.zeros(len(sel), dtype=np.uint64)
        st = np.zeros(len(sel), dtype=np.int64)
        for h in _STAB[a]:
            p = G[h]
            hi, lo = keys_of_cols(sort5([p[c] for c in cols]))
            st += ((hi[:, None] == th) & (lo[:, None] == tl)).sum(axis=1)
            better = (hi < bh) | ((hi == bh) & (lo < bl))
            bh = np.where(better, hi, bh)
            bl = np.where(better, lo, bl)
        np.add.at(stab, items, st)
        # min over the pair rows of each item
        for i_, h_, l_ in zip(items.tolist(), bh.tolist(), bl.tolist()):
            if h_ < best_hi[i_] or (h_ == best_hi[i_] and l_ < best_lo[i_]):
                best_hi[i_], best_lo[i_] = h_, l_
    # each stabilizer element g is counted once per member t with root a0 (t' = g(t) is then determined)
    stab //= counts
    return best_hi, best_lo, stab.astype(np.int32)


_MM = {}


def _load_mm(path):
    """Memory-mapped array by path, cached per worker process."""
    if path not in _MM:
        _MM[path] = np.load(path, mmap_mode="r")
    return _MM[path]


def _work(args):
    """One chunk: rows[start:end] of the memory-mapped rows under the
    memory-mapped group (loaded and prepared once per worker)."""
    rows_path, start, end, group_path = args
    if globals().get("_GROUP_PATH") != group_path:
        _init(np.ascontiguousarray(_load_mm(group_path)))
        globals()["_GROUP_PATH"] = group_path
    rows = np.asarray(_load_mm(rows_path)[start:end])
    return canon_chunk_coset(rows)


def _shm_dir():
    for d in ("/dev/shm", os.environ.get("TMPDIR", ""), "/tmp"):
        if d and os.path.isdir(d) and os.access(d, os.W_OK):
            return d
    return "."


def canonicalize(rows, group, procs, chunk=50_000, log=None):
    """Canonical keys and stabilizer orders of all rows. With procs > 1 the
    group and the rows are written once to memory-mapped files and the
    chunks are processed by spawned workers (no fork: a forked Pool
    deadlocked on Perlmutter after its first chunks), each worker preparing
    the coset tables once."""
    t0 = time.time()
    if procs <= 1:
        _init(group)
        out_hi, out_lo, out_st = [], [], []
        for n, s in enumerate(range(0, len(rows), chunk)):
            h, l, st = canon_chunk_coset(rows[s:s + chunk])
            out_hi.append(h), out_lo.append(l), out_st.append(st)
            if log and n % 10 == 0:
                log(f"    {n + 1}/{(len(rows) + chunk - 1) // chunk} chunks, {time.time() - t0:.0f}s")
        return np.concatenate(out_hi), np.concatenate(out_lo), np.concatenate(out_st)
    import tempfile
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    d = tempfile.mkdtemp(prefix="orbits5_", dir=_shm_dir())
    group_path, rows_path = os.path.join(d, "group.npy"), os.path.join(d, "rows.npy")
    np.save(group_path, np.ascontiguousarray(group, dtype=np.int32))
    np.save(rows_path, np.ascontiguousarray(rows, dtype=np.int32))
    tasks = [(rows_path, s, min(s + chunk, len(rows)), group_path) for s in range(0, len(rows), chunk)]
    out = [None] * len(tasks)
    done = 0
    try:
        with ProcessPoolExecutor(procs, mp_context=mp.get_context("spawn")) as ex:
            futures = {ex.submit(_work, t): i for i, t in enumerate(tasks)}
            from concurrent.futures import as_completed
            for f in as_completed(futures):
                out[futures[f]] = f.result()
                done += 1
                if log and (done % 50 == 0 or done == len(tasks)):
                    log(f"    {done}/{len(tasks)} chunks, {time.time() - t0:.0f}s")
    finally:
        for pth in (group_path, rows_path):
            try:
                os.remove(pth)
            except OSError:
                pass
        try:
            os.rmdir(d)
        except OSError:
            pass
    return (np.concatenate([o[0] for o in out]), np.concatenate([o[1] for o in out]),
            np.concatenate([o[2] for o in out]))


def sha256_json(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def count(a, log):
    t0 = time.time()
    group = load_group(a.group)
    order = len(group)
    log(f"group {a.group}: order {order}")
    routes = a.routes.split(",")
    files = sorted(glob.glob(os.path.join(PARTS, "*.json")))
    per_route = {}
    for fn in files:
        base = os.path.basename(fn)[:-5]
        r = base.split("_")[0]
        if r not in routes:
            continue
        route, covers, kap = read_part(fn)
        assert route == r, (route, r)
        per_route.setdefault(route, [[], []])
        per_route[route][0].append(covers)
        per_route[route][1].append(kap)
    summary = {"which": "D72", "group": a.group, "group_order": order, "routes": {}, "limit": a.limit}
    all_keys = {}
    raw_keys = []
    for route in routes:
        if route not in per_route:
            continue
        covers = np.concatenate(per_route[route][0])
        kap = np.concatenate(per_route[route][1])
        n_list = len(covers)
        if a.limit:
            covers, kap = covers[:a.limit], kap[:a.limit]
        if a.part:
            i, n = (int(v) for v in a.part.split("/"))
            covers, kap = covers[i::n], kap[i::n]
        log(f"route {route}: {n_list} listed items" + (f", first {len(covers)} taken" if a.limit else "")
            + (f", part {a.part}" if a.part else ""))
        hi, lo, stab = canonicalize(covers, group, a.procs, log=log)
        both = np.stack([hi, lo], axis=1)
        if route != "repeated":
            raw_keys.append(np.stack(keys_of(np.sort(covers, axis=1)), axis=1))
        uniq, first, counts = np.unique(both, axis=0, return_index=True, return_counts=True)
        osize = order // stab[first]
        hist_stab = {int(k): int(v) for k, v in zip(*np.unique(stab[first], return_counts=True))}
        hist_mult = {int(k): int(v) for k, v in zip(*np.unique(counts, return_counts=True))}
        hist_kappa = {int(k): int(v) for k, v in zip(*np.unique(kap[first], return_counts=True))}
        # listed items that are exact duplicates within the route
        summary["routes"][route] = {
            "listed": int(n_list), "taken": int(len(covers)), "orbits": int(len(uniq)),
            "reduction": float(len(covers) / max(1, len(uniq))),
            "orbit_size_sum": int(osize.sum()),
            "stabilizer_orders_of_orbits": hist_stab, "members_listed_per_orbit": hist_mult,
            "kappa_or_pattern_of_orbits": hist_kappa,
            "seconds": time.time() - t0}
        log(f"  {route}: {len(uniq)} orbits of {len(covers)} ({len(covers) / max(1, len(uniq)):.1f}x), "
            f"stabilizers {hist_stab}, listed members per orbit {hist_mult}")
        if a.write:                                  # per-route record, so that nothing is lost at a time limit
            os.makedirs(RESULTS, exist_ok=True)
            rtag = f"{a.group}_{route}" + (f"_limit{a.limit}" if a.limit else "") + (f"_part{a.part.replace('/', 'of')}" if a.part else "")
            reps_r = decode(uniq[:, 0], uniq[:, 1])
            np.savez_compressed(os.path.join(DATA, f"orbits5_D72_{rtag}.npz"), reps=reps_r, stabilizer=stab[first].astype(np.int32),
                                kappa=kap[first].astype(np.int8), routes=np.full(len(uniq), 1 << ROUTES.index(route), dtype=np.int8),
                                group_order=order)
            with open(os.path.join(RESULTS, f"orbits5_D72_{rtag}.json"), "w") as f:
                json.dump({"which": "D72", "group": a.group, "group_order": order, "route": route, "part": a.part,
                           "limit": a.limit, **summary["routes"][route],
                           "sha256_representatives": hashlib.sha256(reps_r.tobytes()).hexdigest()}, f, indent=1)
            log(f"  wrote data/orbits5_D72_{rtag}.npz")
        for k_hi, k_lo, s, kp in zip(uniq[:, 0].tolist(), uniq[:, 1].tolist(), stab[first].tolist(), kap[first].tolist()):
            e = all_keys.get((k_hi, k_lo))
            if e is None:
                all_keys[(k_hi, k_lo)] = [s, kp, {route}]
            else:
                e[2].add(route)
    classB = [k for k, v in all_keys.items() if v[1] < 10]
    classC = [k for k, v in all_keys.items() if v[1] >= 10]
    over = {}
    for k, v in all_keys.items():
        tag = "+".join(sorted(v[2]))
        over[tag] = over.get(tag, 0) + 1
    totalB = len(np.unique(np.concatenate(raw_keys), axis=0)) if raw_keys else 0
    summary["B"] = {"listed_union": int(totalB), "orbits": len(classB),
                    "reduction": float(totalB / max(1, len(classB))), "route_overlap_of_orbits": over}
    summary["C"] = {"orbits": len(classC)}
    stabB = np.array([all_keys[k][0] for k in classB], dtype=np.int64)
    if len(classB):
        summary["B"]["stabilizer_orders"] = {int(k): int(v) for k, v in zip(*np.unique(stabB, return_counts=True))}
        summary["B"]["orbit_size_sum"] = int((order // stabB).sum())
    summary["seconds"] = time.time() - t0
    log(f"class B: {len(classB)} orbits from {totalB} listed items ({summary['B']['reduction']:.1f}x); "
        f"class C: {len(classC)} orbits; overlap {over}; {time.time() - t0:.0f}s")
    return 0


def measured(a, log):
    """Orbit data of the measured class-B items (results/D72_rank5/measure/B_*.json)."""
    groups = {g: load_group(g) for g in ("G", "Gp")}
    rows = []
    for fn in sorted(glob.glob(os.path.join(HERE, "results", "D72_rank5", "measure", "B_*.json"))):
        d = json.load(open(fn))
        for it in d["items"]:
            sol = it["runs"][0]["solutions"] if it["runs"] else "?"
            rows.append((it["note"], it["seconds"], sol, it["cover"]))
    covers = np.array([r[3] for r in rows], dtype=np.int32)
    out = []
    for g, G in groups.items():
        _init(G)
        hi, lo, stab = canon_chunk(covers)
        out.append((g, hi, lo, stab))
    log("route seconds first,second | stab_G orbit_G | stab_Gp orbit_Gp | cover")
    for i, r in enumerate(rows):
        g0 = out[0]
        g1 = out[1]
        log(f"{r[0]:3s} {r[1]:7.1f} {r[2]:>12s} | {g0[3][i]:4d} {len(groups['G']) // g0[3][i]:5d} | "
            f"{g1[3][i]:4d} {len(groups['Gp']) // g1[3][i]:5d} | {r[3]}")
    for g, hi, lo, stab in out:
        both = np.stack([hi, lo], axis=1)
        log(f"{g}: {len(np.unique(both, axis=0))} distinct orbits among the {len(rows)} measured items")
    return 0


def merge(a, log):
    """Union of per-route orbit files (data/orbits5_D72_<group>_<routes>.npz) into
    data/orbits5_D72_<group>.npz with the combined counts."""
    files = sorted(glob.glob(os.path.join(DATA, f"orbits5_D72_{a.group}_*.npz")))
    files = [f for f in files if "limit" not in f and os.path.basename(f)[:-4].split("_")[3] in ROUTES]
    if not files:
        log("nothing to merge")
        return 1
    reps, stab, kap, rmask, order = [], [], [], [], None
    for fn in files:
        z = np.load(fn)
        reps.append(z["reps"]), stab.append(z["stabilizer"]), kap.append(z["kappa"]), rmask.append(z["routes"])
        order = int(z["group_order"])
        log(f"  {os.path.basename(fn)}: {len(z['reps'])} orbits")
    reps, stab, kap, rmask = (np.concatenate(v) for v in (reps, stab, kap, rmask))
    uniq, first, inv = np.unique(reps, axis=0, return_index=True, return_inverse=True)
    inv = inv.ravel()
    mask = np.zeros(len(uniq), dtype=np.int8)
    np.bitwise_or.at(mask, inv, rmask)
    stab_u, kap_u = stab[first], kap[first]
    isB = kap_u < 10
    tags = {}
    for m in mask[isB].tolist():
        t = "+".join(r for i, r in enumerate(ROUTES) if m >> i & 1)
        tags[t] = tags.get(t, 0) + 1
    summary = {"which": "D72", "group": a.group, "group_order": order, "files": [os.path.basename(f) for f in files],
               "B": {"orbits": int(isB.sum()), "route_overlap_of_orbits": tags,
                     "stabilizer_orders": {int(k): int(v) for k, v in zip(*np.unique(stab_u[isB], return_counts=True))},
                     "kappa": {int(k): int(v) for k, v in zip(*np.unique(kap_u[isB], return_counts=True))},
                     "orbit_size_sum": int((order // stab_u[isB]).sum())},
               "C": {"orbits": int((~isB).sum()),
                     "stabilizer_orders": {int(k): int(v) for k, v in zip(*np.unique(stab_u[~isB], return_counts=True))},
                     "pattern": {int(k): int(v) for k, v in zip(*np.unique(kap_u[~isB], return_counts=True))}},
               "sha256_representatives": hashlib.sha256(uniq.tobytes()).hexdigest()}
    log(f"class B: {summary['B']['orbits']} orbits (overlap {tags}); class C: {summary['C']['orbits']} orbits")
    if a.write:
        os.makedirs(RESULTS, exist_ok=True)
        np.savez_compressed(os.path.join(DATA, f"orbits5_D72_{a.group}.npz"), reps=uniq, stabilizer=stab_u, kappa=kap_u,
                            routes=mask, group_order=order)
        with open(os.path.join(RESULTS, f"orbits5_D72_{a.group}.json"), "w") as f:
            json.dump(summary, f, indent=1)
        log(f"wrote data/orbits5_D72_{a.group}.npz and results/D72_rank5/orbits/orbits5_D72_{a.group}.json")
    return 0


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("which", choices=["D72"])
    ap.add_argument("mode", choices=["count", "measured", "merge"])
    ap.add_argument("--group", default="Gp", choices=["G", "Gp"])
    ap.add_argument("--routes", default=",".join(ROUTES))
    ap.add_argument("--limit", type=int, default=0, help="take only the first N items of each route (tests)")
    ap.add_argument("--part", default=None, help="i/n: the i-th of n interleaved slices of each route's items")
    ap.add_argument("--procs", type=int, default=1)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args(argv[1:])
    log = lambda s: print(s, flush=True)  # noqa: E731
    if a.mode == "count":
        return count(a, log)
    if a.mode == "merge":
        return merge(a, log)
    return measured(a, log)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
