"""Positive controls of the hidden-term matcher on the rank-4 decompositions
of W_7 from stage 0 (data/stage0_W7_*_hits.json).

    python step_n_hidden_controls.py [--v 3] [--limit N] [--stride K] [--cap S]
                                     [--order plain|interleaved] [--matcher hidden|pauli] [--verbose]

--matcher pauli runs pauli_match.PauliMatcher (the two-pass matcher for
Pauli-related covers, NOTES.md section 7) instead of hidden_match.HiddenMatcher.

For every decomposition the triples S are scanned for the base 000 seeing
the largest number of visible terms; with --v 3 (default) the
decompositions whose best triple sees exactly three terms are the
control, and each is sliced at a triple with exactly three visible terms
(the first such triple). With --v 2 the decompositions having some triple
with exactly two visible terms are the control at such a triple, and with
--v 4 those with an all-visible triple (the interleaved join control).
Distinct (cover, hidden) bases are run once each; a decomposition counts
as recovered when its permuted term set is among the genuine rank-4 hits
of its base. Every miss is printed with the base and the matcher's
statistics. --cap S is a per-base wall-clock cap (SIGALRM); a base over the
cap is reported as such, not as a miss.
"""
import glob
import itertools
import json
import os
import signal
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402
import hidden_match as hm  # noqa: E402
import pauli_match as pm  # noqa: E402
from stabrank_verify import stabilizer_vector  # noqa: E402


def arg(name, default, cast=str):
    return cast(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


v_want = arg("--v", 3, int)
limit = arg("--limit", None, int)
stride = arg("--stride", 1, int)
cap = arg("--cap", 600.0, float)
order = hm.PLAIN_ORDER if arg("--order", "interleaved") == "plain" else hm.INTERLEAVED_ORDER
verbose = "--verbose" in sys.argv
matcher = arg("--matcher", "hidden")
t0 = time.time()

decs = []
for fn in sorted(glob.glob(os.path.join(dl.HERE, "data", "stage0_W7_*_hits.json"))):
    decs += json.load(open(fn))
geom = dc.Geometry(7, 1, 3)
D4 = dl.load_dictionary(4)
E = dc.DickeCoverEnumerator(geom, 0, D=D4)
M = pm.PauliMatcher(E, verbose=verbose, order=order) if matcher == "pauli" else hm.HiddenMatcher(E, verbose=verbose, order=order)
print(f"{len(decs)} rank-4 decompositions of W_7; {E.info['orbits']} pivot orbits; matcher {matcher}; "
      f"{time.time() - t0:.0f}s", flush=True)


def term_vec(t):
    return np.array([complex(x) for x in stabilizer_vector(t, 2, 7)])


def visible_cover(terms, S):
    """(cover indices of the terms visible at 000, hidden count) along S."""
    perm = list(S) + [q for q in range(7) if q not in S]
    idx = []
    for v in terms:
        s = v.reshape([2] * 7).transpose(perm).reshape(8, -1)[0]
        if np.linalg.norm(s) > 1e-9:
            j = E.index_of_vector(s)
            if j is None:
                raise AssertionError("a slice is not in the dictionary")
            idx.append(j)
    return tuple(sorted(idx)), 4 - len(idx)


# group the control decompositions by base
bases = {}
maxvis = {}
n_control = 0
for j, dec in enumerate(decs):
    if j % stride:
        continue
    terms = [term_vec(t) for t in dec]
    best, pick = 0, None
    for S in itertools.combinations(range(7), 3):
        cover, hidden = visible_cover(terms, S)
        best = max(best, 4 - hidden)
        if 4 - hidden == v_want and pick is None:
            pick = (S, cover, hidden)
    maxvis[best] = maxvis.get(best, 0) + 1
    if v_want == 3 and best != 3:
        continue
    if pick is None:
        continue
    n_control += 1
    S, cover, hidden = pick
    bases.setdefault((cover, hidden), []).append((j, S, dc.dec_key(dc.permute_terms(terms, S, 7))))
print(f"maximum visible terms at 000 over triples: {dict(sorted(maxvis.items()))}; {n_control} control decompositions "
      f"at v = {v_want}, {len(bases)} distinct bases", flush=True)


def on_alarm(signum, frame):
    raise TimeoutError


signal.signal(signal.SIGALRM, on_alarm)
recovered = missed = over = 0
runs = 0
times = []
misses = []
for (cover, hidden), members in sorted(bases.items()):
    if limit is not None and runs >= limit:
        break
    runs += 1
    t = time.time()
    signal.setitimer(signal.ITIMER_REAL, cap)
    try:
        hits, st = M.run(cover, hidden)
        timed_out = False
    except TimeoutError:
        hits, st, timed_out = [], {"point_solutions": "over budget", "kappa": None, "refused": None}, True
    except ValueError as e:                                  # e.g. two hidden terms with the pauli matcher
        hits, st, timed_out = [], {"point_solutions": f"unsupported: {e}", "kappa": None, "refused": None}, True
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    dt = time.time() - t
    times.append(dt)
    good = {dc.dec_key(h["terms"]) for h in hits if dc.genuine(h, 4)}
    got = [k in good for _, _, k in members]
    if timed_out:
        over += len(members)
    else:
        recovered += sum(got)
        missed += len(got) - sum(got)
    detail = (f"skeletons {st.get('skeletons')}, patterns {st.get('presence_patterns')}"
              if matcher == "pauli" else f"points {st.get('point_solutions')}")
    line = (f"  base {cover} + {hidden} hidden: {len(members)} decompositions, {sum(got)} recovered, "
            f"{len(good)} genuine hits, kappa {st.get('kappa')}, {detail}, "
            f"{'OVER CAP' if timed_out else ''} {dt:.2f}s")
    print(line, flush=True)
    for (j, S, k), ok in zip(members, got):
        if not ok and not timed_out:
            misses.append((j, S, cover, hidden, st))
print(f"v = {v_want}: {recovered} recovered, {missed} missed, {over} over the {cap:.0f}s cap, of {n_control} control "
      f"decompositions on {runs} bases; matcher {np.mean(times):.2f}s mean, {np.median(times):.2f}s median, "
      f"{np.max(times):.1f}s max per base")
for j, S, cover, hidden, st in misses:
    print(f"  MISS dec {j} S {S} base {cover} hidden {hidden}: stats {st}")
print(f"total {time.time() - t0:.0f}s")
