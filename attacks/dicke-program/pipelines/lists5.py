"""Item lists of the rank-5 exclusion at D(7,2) (RANK5_DESIGN.md, section 2;
NOTES.md 8.15), apart from the class A census (census5.py).

    python lists5.py D72 route R1 [--part i/n]       # dependent 5-covers: independent 4-cover + a state of its span
    python lists5.py D72 route R1p                   # dependent 4-cover + a state of its span
    python lists5.py D72 route R2 [--part i/n]       # full 3-cover + a pair parallel modulo its span
    python lists5.py D72 route triples [--part i/n]  # the dependent triples of distinct dictionary states (for R3)
    python lists5.py D72 route R3                    # 2-cover + a dependent triple
    python lists5.py D72 route repeated              # multisets with a repeat and nonzero merged coefficients
    python lists5.py D72 merge [--write]             # the item list data/lists5_D72.json with counts and hashes

Base slice D(4,2) along three qubits at 000 over the 36,720 four-qubit
states (dicke_cover.DickeCoverEnumerator, group G of order 384). Inputs:
data/census5_D72_4.json (every independent full 4-cover with its
valuations, kernel census at min_depth -1), data/census5_D72_3.json (the
independent full 3-covers likewise), data/degenerate_D72.json (the rank-4
lists: dependent 4-covers, repeated 4-multisets, cancelling pairs,
dependent and repeated 3-covers, the six 2-covers).

Class B (dependent full 5-covers of distinct states). Let k be a
dependency among the five states and r_i = c_i / k_i the ratios of a
generic member c of the coefficient family on supp(k); c - r_j k is a
member with exactly the states of ratio r_j killed, the others nonzero.
A singleton ratio class {x} leaves four states with nonzero coefficients
spanning the target, a full 4-cover T_4 (independent: route R1; dependent:
route R1'), with x in span(T_4) from the dependency. The pattern (2, 2) on
a 4-point support, or (3, 2) with the pair killed, leaves a full 3-cover
T_3 and a pair (a, b) with k_a a + k_b b in span(T_3) (route R2, the pair
parallel modulo span(T_3), found by the residue kernel; the dependent
3-cover included). The pattern (3) on a 3-point support leaves a full
2-cover T_2 and a dependency k_a a + k_b b + k_c c = 0 among three
distinct states, a dependent triple (route R3). Patterns (2), (4), (5) are
impossible: (2) makes two distinct dictionary states parallel, (4) and (5)
leave at most one state spanning D(4,2), against chi(D(4,2)) = 2. So every
dependent full 5-cover of distinct states is produced by R1, R1', R2, or
R3; the routes overlap and the merge deduplicates. Every candidate is
decided exactly (span and fullness mod 2013265921 and numerically through
CoverEnumerator.is_cover / is_full), and kappa = 5 - rank is recorded.

Class C (a repeated state, every merged coefficient nonzero): the
distinct states form a full m-cover with multiplicities summing to five:
(2, 1, 1, 1) over every full 4-cover (independent and dependent), (2, 2, 1)
and (3, 1, 1) over every full 3-cover, (3, 2) and (4, 1) over the six
2-covers; `ok` of degenerate_lists.py (a family with no unrepeated state
dead) decides membership. Cancelling groups (a pair or triple of copies
whose coefficients sum to zero at 000) are not listed at rank 5: the
pairs over the 3-covers alone would be about 10^8 orbit representatives
(the stabilizer of a 3-cover in G is small). They are searched by the
ghost-pair matcher (flat_match.py): the remainder is one of the H3 or H2
bases and the pair or triple is born at 000 with unknown state.

Hidden-term stages reuse the rank-4 bases: H4 = every 4-term base of the
rank-4 run (independent 4-covers with their depth for filter F2,
dependent, repeated, cancelling pairs), H3 = the 3-covers (with depth, for
filter F3), H2 = the six 2-covers. The flats of the hidden terms are
parameters of the matcher; one representative per orbit of the
permutations of the three sliced qubits is listed here (they fix 000,
every slice target, and every base cover).

Records: data/lists5_parts/<route>[_i_n].json per route (content hash over
the lists), data/lists5_D72.json for the merge (counts per class, the
lists, and the sha256 of everything but the timings).
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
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
from degenerate_lists import ok, sha256_json  # noqa: E402
from slice_cover import _reduce, _canon_rows, _groups_by_key, _rank_mod, P2  # noqa: E402

DATA = os.path.join(HERE, "data")
PARTS = os.path.join(DATA, "lists5_parts")
N1 = 3


# ------------------------------------------------------------ geometry ----

def all_flats3():
    """Every affine flat of F_2^3 as a sorted tuple of points."""
    out = set()
    for k in range(4):
        for gens in itertools.combinations(range(1, 8), k):
            span = {0}
            for g in gens:
                span |= {s ^ g for s in span}
            if len(span) != 1 << k:
                continue
            for a in range(8):
                out.add(tuple(sorted(s ^ a for s in span)))
    return sorted(out, key=lambda f: (len(f), f))


def perm_point(x, s):
    """Image of the point x of F_2^3 under the permutation s of the three
    sliced qubits (bit 2 is qubit 0)."""
    bits = [(x >> (2 - q)) & 1 for q in range(3)]
    y = 0
    for q in range(3):
        y |= bits[s[q]] << (2 - q)
    return y


PERMS3 = list(itertools.permutations(range(3)))


def flat_image(f, s):
    return tuple(sorted(perm_point(x, s) for x in f))


def flat_multisets(flats, h):
    """Multisets of h flats from `flats`, one per orbit of the permutations of
    the sliced qubits, with the orbit size; sorted."""
    reps = {}
    for ms in itertools.combinations_with_replacement(range(len(flats)), h):
        key = tuple(sorted(flats[i] for i in ms))
        images = {tuple(sorted(flat_image(f, s) for f in key)) for s in PERMS3}
        rep = min(images)
        if rep not in reps:
            reps[rep] = len(images)
    return [{"flats": [list(f) for f in rep], "orbit": n} for rep, n in sorted(reps.items())]


def flat_tables():
    flats = all_flats3()
    hidden = [f for f in flats if 0 not in f]                       # 35 flats missing 000
    through = [f for f in flats if 0 in f]                          # 16 subspaces through 000
    assert len(hidden) == 35 and len(through) == 16
    return {"hidden_flats": [list(f) for f in hidden], "subspaces": [list(f) for f in through],
            "H4": flat_multisets(hidden, 1), "H3": flat_multisets(hidden, 2), "H2": flat_multisets(hidden, 3),
            "P3": flat_multisets(through, 2), "P2": flat_multisets(through, 3)}


# ------------------------------------------------------------ loaders ----

def load_census(which, r):
    path = os.path.join(DATA, f"census5_{which}_{r}.json")
    rec = json.load(open(path))
    if rec["pivots"] != [0, rec["n_pivots_total"]] or rec["min_depth"] != -1:
        raise ValueError(f"{path}: not the complete census at min_depth -1")
    return rec


def depth_of(vals):
    return max(-v for v in vals)


def part_slice(items, part):
    if not part:
        return items
    i, n = (int(v) for v in part.split("/"))
    return items[i::n]


def enumerator(which):
    geom = dc.Geometry(7, 2, 3) if which == "D72" else dc.Geometry(7, 1, 3)
    return dc.DickeCoverEnumerator(geom, 0, D=dl.load_dictionary(4))


# -------------------------------------------------------------- routes ----

def kernel():
    try:
        from stabrank import stabrank_core as core
    except ImportError:
        return None
    return core if hasattr(core, "dicke_census_decide") else None


def decide_dependent5(E, cands):
    """Exact decision of candidate 5-sets of distinct states: full dependent
    covers with kappa = 5 - rank; returns {cover: kappa}. With the census
    kernel the candidates are decided in bulk (dicke_census_decide: span
    and fullness over Z[i], independence), the Python decision otherwise."""
    out = {}
    cands = sorted(ms for ms in cands if len(set(ms)) == 5)
    core = kernel()
    if core is not None and cands:
        codes = np.ascontiguousarray(E.codes, dtype=np.int8)
        psi = np.ascontiguousarray(np.rint(E.psi.real).astype(np.int64))
        for s0 in range(0, len(cands), 200000):
            blk = cands[s0:s0 + 200000]
            idx = np.ascontiguousarray(np.array(blk, dtype=np.int32))
            val, flags = core.dicke_census_decide(codes, psi, idx)
            # flags: [depth, independent, full (-1: undecided for a dependent set), spanning]
            keep = (flags[:, 1] == 0) & (flags[:, 2] != 0) & (flags[:, 3] == 1)
            for j in np.flatnonzero(keep).tolist():
                ms = blk[j]
                if flags[j, 2] == -1 and not E.is_full(ms):
                    continue
                rk = E.rank_mod2(ms, False)
                assert rk < 5
                out[ms] = 5 - rk
        return out
    for ms in cands:
        rk = E.rank_mod2(ms, False)
        if rk == 5:
            continue                                   # independent: class A, census
        if not E.is_cover(ms) or not E.is_full(ms):
            continue
        out[ms] = 5 - rk
    return out


def independent_subset(E, T):
    """A maximal independent subset of the states T (rank mod P2)."""
    basis = []
    for u in T:
        if E.rank_mod2(tuple(basis) + (u,), False) > len(basis):
            basis.append(u)
    return tuple(basis)


def route_R1(E, covers4, log):
    """Full 4-cover plus a state of its span (an independent basis of the
    cover is passed to in_span; for a dependent cover the span is that of
    its three independent states)."""
    cands, t0 = set(), time.time()
    for n, T in enumerate(covers4):
        basis = independent_subset(E, T)
        for x in E.in_span(basis):
            if x in T:
                continue
            cands.add(tuple(sorted(tuple(T) + (x,))))
        if n % 5000 == 0 and n:
            log(f"  R1: {n}/{len(covers4)} covers, {len(cands)} candidates, {time.time() - t0:.0f}s")
    return decide_dependent5(E, cands)


def route_R2(E, covers3, log):
    """Full 3-cover plus a pair (a, b), both outside span(T_3), parallel modulo
    span(T_3) (route two of the rank-4 list, over 3-covers)."""
    F = E.F1
    cands, t0 = set(), time.time()
    for n, T in enumerate(covers3):
        rows = E.U1.copy()
        for b in independent_subset(E, T):
            rows, _ = _reduce(F, rows, rows[b])
        Rc, has = _canon_rows(F, rows)
        ids = np.flatnonzero(has)
        key = (Rc[ids] @ E.rng.integers(1, F.p, size=Rc.shape[1])) % F.p
        for g in _groups_by_key(key):
            if len(g) < 2:
                continue
            for a, b in itertools.combinations(sorted(ids[g].tolist()), 2):
                if a in T or b in T:
                    continue
                cands.add(tuple(sorted(tuple(T) + (a, b))))
        if n % 500 == 0 and n:
            log(f"  R2: {n}/{len(covers3)} covers, {len(cands)} candidates, {time.time() - t0:.0f}s")
    return decide_dependent5(E, cands)


def dependent_triples(E, pivots, log):
    """Dependent triples (a, b, c), a < b < c, of distinct dictionary states
    with a the pivot: b and c parallel modulo u_a (residue kernel), decided
    exactly by the rank mod P2."""
    F = E.F1
    out, t0 = [], time.time()
    f = E.rng.integers(1, F.p, size=(2, E.U1.shape[1] - 1))          # the reduction drops one coordinate
    for n, a in enumerate(pivots):
        rows, _ = _reduce(F, E.U1, E.U1[a])
        Rc, has = _canon_rows(F, rows)
        ids = np.flatnonzero(has & (np.arange(E.N) > a))
        if len(ids) < 2:
            continue
        kk = (Rc[ids] @ f.T) % F.p
        key = kk[:, 0] * F.p + kk[:, 1]
        for g in _groups_by_key(key):
            if len(g) < 2:
                continue
            for b, c in itertools.combinations(sorted(ids[g].tolist()), 2):
                if _rank_mod(np.array([E.U2[a], E.U2[b], E.U2[c]]), P2) == 2:
                    out.append((int(a), int(b), int(c)))
        if n % 2000 == 0 and n:
            log(f"  triples: {n}/{len(pivots)} pivots, {len(out)} triples, {time.time() - t0:.0f}s")
    return sorted(out)


def route_R3(E, covers2, triples, log):
    """Full 2-cover plus a dependent triple of states outside it."""
    cands = set()
    for T2 in covers2:
        s = set(T2)
        for tr in triples:
            if s & set(tr):
                continue
            cands.add(tuple(sorted(tuple(T2) + tuple(tr))))
    log(f"  R3: {len(cands)} candidates")
    return decide_dependent5(E, cands)


def repeated5(E, covers4_all, covers3_all, covers2):
    out = {}
    for T in covers4_all:
        for x in T:
            ms = tuple(sorted(tuple(T) + (x,)))
            if ok(E, ms):
                out[ms] = "2,1,1,1"
    for T in covers3_all:
        for x in T:
            ms = tuple(sorted(tuple(T) + (x, x)))
            if ok(E, ms):
                out[ms] = "3,1,1"
        for x, y in itertools.combinations(T, 2):
            ms = tuple(sorted(tuple(T) + (x, y)))
            if ok(E, ms):
                out[ms] = "2,2,1"
    for T2 in covers2:
        for x in T2:
            ms = tuple(sorted(tuple(T2) + (x, x, x)))
            if ok(E, ms):
                out[ms] = "4,1"
        a, b = T2
        for ms in ((a, a, a, b, b), (a, a, b, b, b)):
            if ok(E, ms):
                out[tuple(sorted(ms))] = "3,2"
    return out


def check(E, covers4, covers3, covers2, dep4, dep3, deg, c4, c3, log):
    """Aggregate-side re-check of data/lists5_D72.json: every part file's
    content hash; the merge recomputed from the parts and equal to the
    stored file; the flat tables, the repeated multisets, route R1', and
    route R3 (from the stored triples) re-enumerated and equal to the
    stored parts; a seeded re-run of two R1 parts, one R2 part, and one
    triples part compared on content hashes. Prints LISTS CHECK PASSED."""
    t0 = time.time()
    problems = []
    stored = json.load(open(os.path.join(DATA, "lists5_D72.json")))
    if sha256_json({k: v for k, v in stored.items() if k not in ("sha256", "seconds")}) != stored["sha256"]:
        problems.append("lists5_D72.json: sha256 does not match its content")
    parts = {}
    for fn in sorted(os.listdir(PARTS)):
        if not fn.endswith(".json"):
            continue
        p = json.load(open(os.path.join(PARTS, fn)))
        if sha256_json({k: v for k, v in p.items() if k not in ("seconds", "content_sha256")}) != p["content_sha256"]:
            problems.append(f"{fn}: content hash does not match")
        parts[fn[:-5]] = p
    if stored["inputs"]["parts"] != {k: v["content_sha256"] for k, v in parts.items()}:
        problems.append("the part files differ from those the stored list was merged from")
    if stored["flats"] != flat_tables():
        problems.append("flat tables differ")
    rep = repeated5(E, covers4 + dep4, covers3 + dep3, covers2)
    if parts["repeated"]["covers"] != [list(k) for k in rep] or parts["repeated"]["pattern"] != list(rep.values()):
        problems.append("repeated multisets differ from a fresh enumeration")
    r1p = route_R1(E, dep4, lambda s: None)
    if parts["R1p"]["covers"] != [list(k) for k in r1p]:
        problems.append("route R1' differs from a fresh enumeration")
    tr = sorted({tuple(t) for k, p in parts.items() if p["route"] == "triples" for t in p["triples"]})
    r3 = route_R3(E, covers2, tr, lambda s: None)
    if parts["R3"]["covers"] != [list(k) for k in r3]:
        problems.append("route R3 differs from a fresh enumeration over the stored triples")
    rng = np.random.default_rng(20261003)
    picks = [f"R1_{int(rng.integers(120))}_120" for _ in range(2)] + [f"R2_{int(rng.integers(8))}_8", f"triples_{int(rng.integers(16))}_16"]
    for name in picks:
        if name not in parts:
            problems.append(f"{name}: part file absent")
            continue
        p = parts[name]
        i, n = (int(v) for v in p["part"].split("/"))
        if p["route"] == "R1":
            res = route_R1(E, part_slice(covers4, p["part"]), lambda s: None)
            body = {"route": "R1", "part": p["part"], "covers": [list(k) for k in res], "kappa": list(res.values())}
        elif p["route"] == "R2":
            res = route_R2(E, part_slice(covers3 + dep3, p["part"]), lambda s: None)
            body = {"route": "R2", "part": p["part"], "covers": [list(k) for k in res], "kappa": list(res.values())}
        else:
            trs = dependent_triples(E, part_slice(list(range(E.N)), p["part"]), lambda s: None)
            body = {"route": "triples", "part": p["part"], "triples": [list(t) for t in trs]}
        same = sha256_json(body) == p["content_sha256"]
        log(f"  re-run {name}: {'MATCH' if same else 'DIFFERENT'}")
        if not same:
            problems.append(f"{name}: re-run differs")
    # the merged counts
    dependent5 = {}
    for p in parts.values():
        if p["route"] in ("R1", "R1p", "R2", "R3"):
            for cov, kap in zip(p["covers"], p["kappa"]):
                dependent5[tuple(cov)] = kap
    if stored["B"]["covers"] != [list(k) for k in sorted(dependent5)]:
        problems.append("class B list differs from the merge of the parts")
    if stored["C"]["covers"] != [list(k) for k in sorted(rep)]:
        problems.append("class C list differs")
    if stored["H4"]["independent"] != c4["covers"] or stored["H3"]["independent"] != c3["covers"] \
            or stored["H4"]["dependent"] != deg["dependent4"] or stored["H2"]["covers"] != deg["covers2"]:
        problems.append("the hidden-stage base lists differ from the census and degenerate files")
    for pr in problems:
        log("  " + pr)
    log(f"lists check {'PASSED' if not problems else 'FAILED'} in {time.time() - t0:.0f}s")
    if not problems:
        log("LISTS CHECK PASSED")
    return 1 if problems else 0


# --------------------------------------------------------------- main ----

def write_part(name, body):
    os.makedirs(PARTS, exist_ok=True)
    body = dict(body)
    body["content_sha256"] = sha256_json({k: v for k, v in body.items() if k not in ("seconds",)})
    path = os.path.join(PARTS, f"{name}.json")
    with open(path, "w") as f:
        json.dump(body, f)
    return path, body["content_sha256"]


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("which", choices=["D72"])
    ap.add_argument("mode", choices=["route", "merge", "check"])
    ap.add_argument("route", nargs="?", choices=["R1", "R1p", "R2", "triples", "R3", "repeated"])
    ap.add_argument("--part", default=None, help="i/n: the i-th of n interleaved slices of the route's input")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args(argv[1:])
    t0 = time.time()
    log = lambda s: print(s, flush=True)  # noqa: E731
    E = enumerator(a.which)
    c4, c3 = load_census(a.which, 4), load_census(a.which, 3)
    deg = json.load(open(os.path.join(DATA, f"degenerate_{a.which}.json")))
    covers4 = [tuple(c) for c in c4["covers"]]
    covers3 = [tuple(c) for c in c3["covers"]]
    covers2 = [tuple(c) for c in deg["covers2"]]
    dep4 = [tuple(c) for c in deg["dependent4"]]
    dep3 = [tuple(c) for c in deg["dependent3"]]
    assert len(covers4) == 626041 and len(covers3) == 3317 and len(dep4) == 14109 and len(covers2) == 6
    tag = a.route + (f"_{a.part.replace('/', '_')}" if a.part else "") if a.route else None
    if a.mode == "check":
        return check(E, covers4, covers3, covers2, dep4, dep3, deg, c4, c3, log)
    if a.mode == "route":
        if a.route == "R1":
            res = route_R1(E, part_slice(covers4, a.part), log)
            body = {"route": "R1", "part": a.part, "covers": [list(k) for k in res], "kappa": list(res.values())}
        elif a.route == "R1p":
            res = route_R1(E, dep4, log)
            body = {"route": "R1p", "part": None, "covers": [list(k) for k in res], "kappa": list(res.values())}
        elif a.route == "R2":
            res = route_R2(E, part_slice(covers3 + dep3, a.part), log)
            body = {"route": "R2", "part": a.part, "covers": [list(k) for k in res], "kappa": list(res.values())}
        elif a.route == "triples":
            tr = dependent_triples(E, part_slice(list(range(E.N)), a.part), log)
            body = {"route": "triples", "part": a.part, "triples": [list(t) for t in tr]}
        elif a.route == "R3":
            tr = []
            for fn in sorted(os.listdir(PARTS)):
                if fn.startswith("triples"):
                    tr += [tuple(t) for t in json.load(open(os.path.join(PARTS, fn)))["triples"]]
            tr = sorted(set(tr))
            log(f"  {len(tr)} dependent triples")
            res = route_R3(E, covers2, part_slice(tr, a.part), log)
            body = {"route": "R3", "part": a.part, "n_triples": len(tr), "covers": [list(k) for k in res],
                    "kappa": list(res.values())}
        else:
            res = repeated5(E, covers4 + dep4, covers3 + dep3, covers2)
            body = {"route": "repeated", "part": None, "covers": [list(k) for k in res], "pattern": list(res.values())}
        body["seconds"] = time.time() - t0
        path, sha = write_part(tag, body)
        n = len(body.get("covers", body.get("triples", [])))
        log(f"{tag}: {n} entries, {time.time() - t0:.0f}s, content sha256 {sha[:16]}; wrote {path}")
        return 0
    # merge
    parts = {fn[:-5]: json.load(open(os.path.join(PARTS, fn))) for fn in sorted(os.listdir(PARTS)) if fn.endswith(".json")}
    dependent5 = {}
    by_route = {}
    for name, p in parts.items():
        if p["route"] in ("R1", "R1p", "R2", "R3"):
            for cov, kap in zip(p["covers"], p["kappa"]):
                dependent5[tuple(cov)] = kap
                by_route.setdefault(p["route"], set()).add(tuple(cov))
    rep = {}
    for name, p in parts.items():
        if p["route"] == "repeated":
            rep = {tuple(c): pat for c, pat in zip(p["covers"], p["pattern"])}
    # H4 bases with depth (independent) from the kernel census
    depth4 = {tuple(c): depth_of(v) for c, v in zip(c4["covers"], c4["valuations"])}
    depth3 = {tuple(c): depth_of(v) for c, v in zip(c3["covers"], c3["valuations"])}
    flats = flat_tables()
    rec = {"which": a.which, "base": "D(4,2)", "N": E.N, "n1": N1, "rank": 5,
           "inputs": {"census5_4_content_sha256": c4["content_sha256"], "census5_3_content_sha256": c3["content_sha256"],
                      "degenerate_sha256": deg["sha256"], "parts": {k: v["content_sha256"] for k, v in parts.items()}},
           "B": {"covers": [list(k) for k in sorted(dependent5)], "kappa": [dependent5[k] for k in sorted(dependent5)],
                 "by_route": {r: len(s) for r, s in sorted(by_route.items())},
                 "by_kappa": {str(k): sum(1 for v in dependent5.values() if v == k) for k in sorted(set(dependent5.values()))}},
           "C": {"covers": [list(k) for k in sorted(rep)], "pattern": [rep[k] for k in sorted(rep)],
                 "by_pattern": {p: sum(1 for v in rep.values() if v == p) for p in sorted(set(rep.values()))}},
           "H4": {"independent": [list(c) for c in covers4], "independent_depth": [depth4[c] for c in covers4],
                  "dependent": [list(c) for c in dep4], "repeated": deg["repeated4"],
                  "cancelling_pairs": deg["cancelling_pairs"]},
           "H3": {"independent": [list(c) for c in covers3], "independent_depth": [depth3[c] for c in covers3],
                  "dependent": [list(c) for c in dep3], "repeated": deg["repeated3"]},
           "H2": {"covers": [list(c) for c in covers2]},
           "flats": flats}
    counts = {"B": len(dependent5), "C": len(rep), "H4": len(covers4) + len(dep4) + len(deg["repeated4"]) + len(deg["cancelling_pairs"]),
              "H4_independent_depth_ge2": sum(1 for c in covers4 if depth4[c] >= 2),
              "H3": len(covers3) + len(dep3) + len(deg["repeated3"]),
              "H3_independent_depth_ge2": sum(1 for c in covers3 if depth3[c] >= 2), "H2": 6,
              "flat_orbits": {k: len(v) for k, v in flats.items() if k in ("H4", "H3", "H2", "P3", "P2")}}
    rec["counts"] = counts
    rec["sha256"] = sha256_json(rec)
    rec["seconds"] = time.time() - t0
    log(f"B {counts['B']} (routes {rec['B']['by_route']}, kappa {rec['B']['by_kappa']}); C {counts['C']} "
        f"{rec['C']['by_pattern']}; H4 {counts['H4']} ({counts['H4_independent_depth_ge2']} independent of depth >= 2 "
        f"+ {len(dep4) + len(deg['repeated4']) + len(deg['cancelling_pairs'])} others); H3 {counts['H3']} "
        f"({counts['H3_independent_depth_ge2']} independent of depth >= 2); flat orbits {counts['flat_orbits']}; "
        f"sha256 {rec['sha256'][:16]}")
    if a.write:
        path = os.path.join(DATA, f"lists5_{a.which}.json")
        with open(path, "w") as f:
            json.dump(rec, f)
        log(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
