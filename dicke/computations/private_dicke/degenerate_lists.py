"""Degenerate base lists for the deep stage (three sliced qubits, base 000)
of the rank-4 exclusions of D(7,2) and W_7 (NOTES.md, section 6).

    python degenerate_lists.py D72|W7 [--write]

The visible base at 000 is a full v-cover of the 000-slice target B
(D(4,2) or W_4) as a multiset, v in {2, 3, 4}. The independent full
3-covers and 4-covers come from the pivot census (step_l_census.py); this
module lists the rest, on the model of research/h6_rank5/driver.py
`degenerate_covers` and the completeness count of
docs/notes/qutrit_m4_rank5_review.md, section 2.2, transferred to rank 4:

  dependent 4-covers of four distinct states (v = 4, stage B). With k a
  dependency of the four states and r_i = c_i / k_i on its support: if the
  states have rank 3 and some ratio value appears once at index j, the
  other three are an independent full 3-cover T with u_j in span(T)
  (route one: T plus a state of its span); if the support of k has the
  ratio pattern (2, 2), killing the equal-ratio pair leaves an independent
  full 2-cover T_2 and the pair is parallel modulo T_2 (route two: a
  2-cover plus a pair parallel modulo it, found by the residue kernel);
  if the states have rank 2 every state lies in span(T_2) for a 2-cover
  T_2 among them (route three: a 2-cover plus two states of its span).
  Patterns with all ratios equal are impossible (the support would sum to
  zero and B would lie in the span of fewer states than chi(B) = 2).

  repeated states (v = 4, stage C). A state with nonzero merged
  coefficient: the distinct states form a full 3-cover (T + t, t in T, or
  T + x with x in span(T) and a repeat) or a full 2-cover (T_2 plus two
  states of T_2 or span(T_2), with repeats); all generated from the pools
  T u span(T) and T_2 u span(T_2) with `ok` (a family exists in which no
  unrepeated state is dead). A pair whose coefficients cancel at 000:
  the other two states are a full 2-cover T_2 and the pair is (b, b) for
  b outside T_2 u span(T_2), the "cancelling pair" list, which is kept
  (section 6 of the notes gives the argument for why the hidden-term
  search does not subsume it) and reduced to one representative per orbit
  of the admissible group acting on (T_2, b).

  v = 3 with hidden terms: the dependent full 3-covers (a 2-cover plus a
  state of its span, from the census) and the repeated multisets (a, a, b)
  for 2-covers (a, b) with a's merged coefficient nonzero.

  v = 2: the complete pair list.

Writes data/degenerate_<which>.json with the lists and their sha256.
"""
import hashlib
import itertools
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402
from slice_cover import Family, _reduce, _canon_rows, _groups_by_key  # noqa: E402


def sha256_json(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def ok(E, ms):
    """A coefficient family exists over the distinct states of the multiset
    with no unrepeated state dead."""
    distinct = sorted(set(ms))
    fam = Family.from_cover(E, distinct)
    if fam is None:
        return False
    exempt = [i for i, u in enumerate(distinct) if ms.count(u) > 1]
    return not fam.has_zero_coefficient(exempt)


def span_states(E, T):
    return [x for x in E.in_span(tuple(T))]


def dependent4(E, covers3, covers2):
    out = set()
    for T in covers3:
        for x in span_states(E, T):
            ms = tuple(sorted(T + (x,)))
            if E.is_full(ms):
                out.add(ms)
    F = E.F1
    for T2 in covers2:
        sp = span_states(E, T2)
        pool = list(T2) + sp
        # route three: two states of span(T2)
        for x, y in itertools.combinations(sp, 2):
            ms = tuple(sorted(T2 + (x, y)))
            if E.is_full(ms):
                out.add(ms)
        # route two: x, y outside span(T2) with y in span(T2, x)
        rows = E.U1.copy()
        for b in T2:
            rows, _ = _reduce(F, rows, rows[b])
        Rc, has = _canon_rows(F, rows)
        ids = np.flatnonzero(has)
        key = (Rc[ids] @ E.rng.integers(1, F.p, size=Rc.shape[1])) % F.p
        for g in _groups_by_key(key):
            for a, b in itertools.combinations(sorted(ids[g].tolist()), 2):
                ms = tuple(sorted(T2 + (a, b)))
                if len(set(ms)) == 4 and E.is_cover(ms) and E.is_full(ms):
                    out.add(ms)
    return sorted(out)


def repeated4(E, covers3, covers2):
    """Multisets with a repeated state and every merged coefficient nonzero
    for some family member (the cancelling pair is listed separately)."""
    out = set()
    for T in covers3:
        pool = list(T) + span_states(E, T)
        for x in pool:
            ms = tuple(sorted(T + (x,)))
            if len(set(ms)) < 4 and ok(E, ms):
                out.add(ms)
    for T2 in covers2:
        pool = list(T2) + span_states(E, T2)
        for extra in itertools.combinations_with_replacement(pool, 2):
            ms = tuple(sorted(T2 + extra))
            if len(set(ms)) < 4 and ok(E, ms):
                out.add(ms)
    return sorted(out)


def cancelling_pairs(E, covers2):
    """One representative (T2, b) per orbit of the admissible group on the
    pairs (full 2-cover, state outside T2 u span(T2)), as multisets
    T2 + (b, b); also the count before reduction."""
    perms = E.info["perms"]
    excluded = {tuple(T2): set(T2) | set(span_states(E, T2)) for T2 in covers2}
    nodes = [(T2, b) for T2 in covers2 for b in range(E.N) if b not in excluded[tuple(T2)]]
    index = {n: i for i, n in enumerate(nodes)}
    parent = list(range(len(nodes)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for (T2, b), i in index.items():
        for p in perms:
            img = (tuple(sorted(int(p[t]) for t in T2)), int(p[b]))
            j = index.get(img)
            if j is None:
                raise AssertionError("the group does not permute the 2-covers")
            ri, rj = find(i), find(j)
            if ri != rj:
                parent[rj] = ri
    reps = {}
    for (T2, b), i in index.items():
        r = find(i)
        cand = tuple(sorted(T2 + (b, b)))
        if r not in reps or cand < reps[r]:
            reps[r] = cand
    return sorted(reps.values()), len(nodes)


def v3_lists(E, covers2, dependent3):
    rep = set()
    for a, b in covers2:
        for ms in ((a, a, b), (a, b, b)):
            if ok(E, tuple(sorted(ms))):
                rep.add(tuple(sorted(ms)))
    return sorted(tuple(c) for c in dependent3), sorted(rep)


def main(argv):
    which = argv[1]
    t0 = time.time()
    geom = dc.Geometry(7, 2, 3) if which == "D72" else dc.Geometry(7, 1, 3)
    E = dc.DickeCoverEnumerator(geom, 0, D=dl.load_dictionary(4))
    c3 = json.load(open(os.path.join(dl.HERE, "data", f"census_{which}_3.json")))
    assert c3["pivots"] == [0, c3["n_pivots_total"]], "the 3-cover census must be complete"
    covers3 = [tuple(c) for c in c3["covers"] if E.rank_mod2(tuple(c), False) == 3]
    covers2 = [tuple(c) for c in c3["covers2"]]
    dep3 = [tuple(c) for c in c3["dependent3_from_pairs"]]
    assert sorted(covers2) == sorted(tuple(c) for c in E.covers2())
    d4 = dependent4(E, covers3, covers2)
    r4 = repeated4(E, covers3, covers2)
    cp, n_pairs = cancelling_pairs(E, covers2)
    dep3_list, rep3 = v3_lists(E, covers2, dep3)
    rec = {"which": which, "base": geom.slice_label(0), "N": E.N, "pivot_orbits": int(E.info["orbits"]),
           "group_generators": len(E.gens), "census3_sha256": sha256_json(c3),
           "independent3": len(covers3), "covers2": [list(c) for c in covers2],
           "dependent4": [list(c) for c in d4], "repeated4": [list(c) for c in r4],
           "cancelling_pairs": [list(c) for c in cp], "cancelling_pairs_before_reduction": n_pairs,
           "dependent3": [list(c) for c in dep3_list], "repeated3": [list(c) for c in rep3],
           "seconds": time.time() - t0}
    rec["sha256"] = sha256_json({k: v for k, v in rec.items() if k != "seconds"})
    print(f"{which} ({geom.slice_label(0)}): {len(covers2)} full 2-covers, {len(covers3)} independent full 3-covers "
          f"(one per orbit), {len(dep3_list)} dependent 3-covers; v = 4 degenerate: {len(d4)} dependent, {len(r4)} "
          f"repeated with nonzero merged coefficients, {len(cp)} cancelling-pair representatives from {n_pairs} "
          f"(T2, b) pairs; v = 3 repeated (a, a, b): {len(rep3)}; {time.time() - t0:.0f}s; sha256 {rec['sha256'][:16]}")
    pats = {}
    for ms in r4 + cp:
        pat = tuple(sorted((ms.count(u) for u in set(ms)), reverse=True))
        pats[pat] = pats.get(pat, 0) + 1
    print(f"  multiplicity patterns of the repeated lists: {pats}")
    if "--write" in argv:
        path = os.path.join(dl.HERE, "data", f"degenerate_{which}.json")
        with open(path, "w") as f:
            json.dump(rec, f)
        print(f"  wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
