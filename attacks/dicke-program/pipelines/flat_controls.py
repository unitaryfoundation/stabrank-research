"""Planted positive controls of the flat matcher (flat_match.py), one kind per
class of the rank-5 hidden stages.

    python flat_controls.py --kind K [--count N] [--seed S] [--cap S] [--verbose]

Kinds (every planted term is a stabilizer state, checked by
to_witness.term_from_vector; the five planted terms are independent; the
target is their sum with random nonzero Gaussian-integer coefficients; the
matcher is given the visible cover, the hidden flats, and must return the
planted term set among its genuine rank-5 hits):

  h4        four visible terms at 000, one hidden term on a random flat
  h3        three visible, two hidden on random distinct flats
  h3same    three visible, two hidden on one flat with distinct base states
  h3par     three visible, two hidden copies of one base state on one flat,
            different codes, coefficients not cancelling at the first point
  h3cancel  three visible, a cancelling pair: two copies of one state on one
            flat, equal slice at the first point, coefficients c and -c,
            different codes later (the ghost of flat_match.py)
  h3supp    three visible, two hidden on one flat with equal supports at
            every point (same X-translates, different phases or Z-parts),
            run with same_support=True
  p3        three visible, a cancelling pair at 000 on two random subspaces
            through 000 (the stage C class T_3 + (b, b) as a ghost)
  h2        two visible, three hidden on random flats
  h2cancel  two visible, a cancelling pair on one flat plus one hidden term
  p2        two visible, a cancelling triple at 000 (c_1 + c_2 + c_3 = 0)
  all       every kind in turn

A run that raises (Undecided or any error) is counted apart from a miss,
since a batch records it as undecided rather than dropping it.
"""
from __future__ import annotations

import argparse
import itertools
import os
import signal
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402
import hidden_match as hm  # noqa: E402
import flat_match as fm  # noqa: E402
from lists5 import all_flats3  # noqa: E402
from to_witness import term_from_vector  # noqa: E402

GAUSS = [1, 1j, -1, -1j, 2, 2j, -2, -2j, 1 + 1j, 1 - 1j, -1 + 1j, -1 - 1j]
FLATS = all_flats3()
HIDDEN = [f for f in FLATS if 0 not in f]
THROUGH = [f for f in FLATS if 0 in f]
ORDER = hm.ALL_POINTS


class Timeout(Exception):
    pass


def random_visible(M, rng, idx):
    t = hm.Term(int(idx), M.options(int(idx)), 0, False)
    for x in ORDER:
        opts = t.options(x)
        present = [op for op in opts if op[0] != hm.ABSENT]
        t = (present if x in t.span else opts)[rng.integers(len(present if x in t.span else opts))][1]
    return t


def random_on_flat(M, rng, idx, flat, base=None, hidden=True, first_code=None, same_as=None):
    """A random term with base slice idx present exactly on `flat` (points),
    base its first point in the processing order (or `base`); first_code
    forces the code at the first offset; same_as (a Term) forces equal
    support masks at every offset."""
    pts = sorted(flat, key=ORDER.index) if base is None else [base] + [x for x in sorted(flat, key=ORDER.index) if x != base]
    b = pts[0]
    o = M.options(int(idx))
    t = hm.Term(int(idx), o, b, hidden, geo={x ^ b: hm.ANY for x in pts[1:]})
    for n, z in enumerate(pts[1:]):
        off = z ^ b
        opts = [op for op in t.options(off) if op[0] != hm.ABSENT]
        if n == 0 and first_code is not None:
            opts = [op for op in opts if op[0] == first_code]
        if same_as is not None:
            want = int(same_as.o.masks[same_as.codes[off]])
            opts = [op for op in opts if int(o.masks[op[0]]) == want]
        if not opts:
            return None
        t = opts[rng.integers(len(opts))][1]
    return t


def plant(M, E, rng, kind):
    """(cover, flats, ghost, same_support, terms, coeffs) or None to retry."""
    N = E.N
    same_support = False
    ghost = None
    if kind == "h4":
        v, flats = 4, [HIDDEN[rng.integers(35)]]
        terms = [random_visible(M, rng, rng.integers(N)) for _ in range(v)]
        terms += [random_on_flat(M, rng, rng.integers(N), flats[0])]
        coeffs = [GAUSS[rng.integers(len(GAUSS))] for _ in range(5)]
    elif kind in ("h3", "h3same", "h3par", "h3cancel", "h3supp"):
        v = 3
        if kind == "h3":
            i, j = rng.choice(35, size=2, replace=False)
            flats = [HIDDEN[i], HIDDEN[j]]
        else:
            f = HIDDEN[rng.integers(35)]
            if kind == "h3cancel" and len(f) == 1:
                return None
            flats = [f, f]
        terms = [random_visible(M, rng, rng.integers(N)) for _ in range(v)]
        if kind in ("h3", "h3same"):
            a, b = rng.choice(N, size=2, replace=False)
            terms += [random_on_flat(M, rng, a, flats[0]), random_on_flat(M, rng, b, flats[1])]
            coeffs = [GAUSS[rng.integers(len(GAUSS))] for _ in range(5)]
        elif kind == "h3par":
            a = rng.integers(N)
            terms += [random_on_flat(M, rng, a, flats[0]), random_on_flat(M, rng, a, flats[1])]
            coeffs = [GAUSS[rng.integers(len(GAUSS))] for _ in range(5)]
            if abs(coeffs[3] + coeffs[4]) < 1e-9:
                return None
        elif kind == "h3cancel":
            a = rng.integers(N)
            s1 = random_on_flat(M, rng, a, flats[0])
            s2 = random_on_flat(M, rng, a, flats[1])
            terms += [s1, s2]
            c = GAUSS[rng.integers(len(GAUSS))]
            coeffs = [GAUSS[rng.integers(len(GAUSS))] for _ in range(3)] + [c, -c]
        else:
            same_support = True
            a = rng.integers(N)
            cls = np.flatnonzero(M.dict_masks == M.dict_masks[a])
            b = int(cls[rng.integers(len(cls))])
            s1 = random_on_flat(M, rng, a, flats[0])
            s2 = random_on_flat(M, rng, b, flats[1], same_as=s1) if s1 is not None else None
            terms += [s1, s2]
            coeffs = [GAUSS[rng.integers(len(GAUSS))] for _ in range(5)]
    elif kind == "p3":
        v = 3
        i, j = rng.integers(16), rng.integers(16)
        F1, F2 = THROUGH[i], THROUGH[j]
        if len(F1) == 1 and len(F2) == 1:
            return None
        terms = [random_visible(M, rng, rng.integers(N)) for _ in range(v)]
        a = rng.integers(N)
        terms += [random_on_flat(M, rng, a, F1, base=0, hidden=False), random_on_flat(M, rng, a, F2, base=0, hidden=False)]
        c = GAUSS[rng.integers(len(GAUSS))]
        coeffs = [GAUSS[rng.integers(len(GAUSS))] for _ in range(3)] + [c, -c]
        flats, ghost = [], [F1, F2]
    elif kind in ("h2", "h2cancel"):
        v = 2
        terms = [random_visible(M, rng, rng.integers(N)) for _ in range(v)]
        if kind == "h2":
            ids = rng.choice(35, size=3, replace=True)
            flats = [HIDDEN[i] for i in ids]
            terms += [random_on_flat(M, rng, rng.integers(N), f) for f in flats]
            coeffs = [GAUSS[rng.integers(len(GAUSS))] for _ in range(5)]
        else:
            f = HIDDEN[rng.integers(35)]
            if len(f) == 1:
                return None
            g = HIDDEN[rng.integers(35)]
            flats = [f, f, g]
            a = rng.integers(N)
            terms += [random_on_flat(M, rng, a, f), random_on_flat(M, rng, a, f), random_on_flat(M, rng, rng.integers(N), g)]
            c = GAUSS[rng.integers(len(GAUSS))]
            coeffs = [GAUSS[rng.integers(len(GAUSS))] for _ in range(2)] + [c, -c, GAUSS[rng.integers(len(GAUSS))]]
    elif kind == "p2":
        v = 2
        ids = rng.integers(16, size=3)
        Fs = [THROUGH[i] for i in ids]
        if all(len(F) == 1 for F in Fs):
            return None
        terms = [random_visible(M, rng, rng.integers(N)) for _ in range(v)]
        a = rng.integers(N)
        terms += [random_on_flat(M, rng, a, F, base=0, hidden=False) for F in Fs]
        c1, c2 = GAUSS[rng.integers(len(GAUSS))], GAUSS[rng.integers(len(GAUSS))]
        if abs(c1 + c2) < 1e-9:
            return None
        coeffs = [GAUSS[rng.integers(len(GAUSS))] for _ in range(2)] + [c1, c2, -(c1 + c2)]
        flats, ghost = [], Fs
    else:
        raise ValueError(kind)
    if any(t is None for t in terms):
        return None
    cover = tuple(sorted(t.idx for t in terms[:v]))
    if len(set(cover)) < v:
        return None
    vecs = [t.vector(4) for t in terms]
    if np.linalg.matrix_rank(np.column_stack(vecs), tol=1e-8) < 5:
        return None
    for vec in vecs:
        term_from_vector(vec, 2, 7)
    A = E.C[:, list(cover)]
    if np.linalg.matrix_rank(A, tol=1e-8) < v:
        return None                                      # dependent visible base: the pinned-path control
    # a planted ghost at 000 must cancel there: same base slice, coefficients summing to zero (by construction)
    return cover, flats, ghost, same_support, terms, np.array(coeffs, dtype=complex)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--kind", default="all")
    ap.add_argument("--count", type=int, default=6)
    ap.add_argument("--seed", type=int, default=5)
    ap.add_argument("--cap", type=float, default=300.0)
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args(argv[1:])
    kinds = ["h4", "h3", "h3same", "h3par", "h3cancel", "h3supp", "p3", "h2", "h2cancel", "p2"] if a.kind == "all" else [a.kind]
    rng = np.random.default_rng(a.seed)
    t0 = time.time()
    geom = dc.Geometry(7, 2, 3)
    E = dc.DickeCoverEnumerator(geom, 0, D=dl.load_dictionary(4))
    M = fm.FlatMatcher(E, verbose=a.verbose)
    signal.signal(signal.SIGALRM, lambda s, f: (_ for _ in ()).throw(Timeout()))
    summary = {}
    for kind in kinds:
        rec = over = miss = raised = 0
        times = []
        case = 0
        tries = 0
        while case < a.count and tries < 50 * a.count:
            tries += 1
            p = plant(M, E, rng, kind)
            if p is None:
                continue
            cover, flats, ghost, same_support, terms, coeffs = p
            target = np.column_stack([t.vector(4) for t in terms]) @ coeffs
            fm.set_target(M, target)
            want = dc.dec_key([t.vector(4) for t in terms])
            signal.setitimer(signal.ITIMER_REAL, a.cap)
            t = time.time()
            err = None
            timed = False
            try:
                hits, st = M.run(cover, flats, ghost=ghost, same_support=same_support)
            except Timeout:
                hits, st, timed = [], {}, True
            except Exception as exc:                      # noqa: BLE001
                hits, st, err = [], {}, f"{type(exc).__name__}: {exc}"
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
            times.append(time.time() - t)
            good = [x for x in hits if dc.genuine(x, 5)]
            ok = any(dc.dec_key(x["terms"]) == want for x in good)
            if timed:
                over += 1
            elif err:
                raised += 1
            elif ok:
                rec += 1
            else:
                miss += 1
            verdict = "RECOVERED" if ok else ("OVER CAP" if timed else ("RAISED " + err if err else "MISS"))
            if not ok or case < 2 or a.verbose:
                shapes = [(t.base, sorted(t.codes)) for t in terms]
                print(f"  {kind} case {case}: cover {cover}, flats {[sorted(f) for f in flats]}, ghost "
                      f"{[sorted(f) for f in ghost] if ghost else None}, shapes {shapes}: {verdict}, {len(good)} genuine, "
                      f"stats {st.get('point_solutions')} ghost {st.get('ghost_created')}/{st.get('ghost_revealed')}, "
                      f"{times[-1]:.2f}s", flush=True)
            case += 1
        summary[kind] = (rec, miss, over, raised)
        print(f"{kind}: {rec} recovered, {miss} missed, {over} over cap, {raised} raised, of {case}; "
              f"{np.mean(times) if times else 0:.2f}s mean, {np.max(times) if times else 0:.1f}s max", flush=True)
    bad = {k: v for k, v in summary.items() if v[1] or v[3]}
    print(f"total {time.time() - t0:.0f}s; {'ALL RECOVERED' if not bad and not any(v[2] for v in summary.values()) else 'PROBLEMS ' + str(bad)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
