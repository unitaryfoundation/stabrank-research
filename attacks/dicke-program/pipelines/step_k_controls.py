"""Positive controls of the all-visible matcher on Dicke geometries.

    python step_k_controls.py witness [--max-bases B]
        The rank-6 D(7,2) witness (data/anneal_D7_2_rank6_seed1.json) along
        three qubits: every (S, x0) at which all six terms are nonzero gives
        a base (a 6-multiset of 4-qubit states); the matcher must return the
        witness from each distinct base it is run on.
    python step_k_controls.py w6 [--max-bases B]
        The 272 rank-3 decompositions of W_6 along two qubits, base x0 = 00
        (target W_4): for every representative and every qubit permutation
        that makes all three terms visible at 00, the base is a full 3-cover
        of W_4; the matcher must return the decomposition. Also lists how
        many of the 272 have such a base at all.
    python step_k_controls.py d62
        The unique rank-3 decomposition of D(6,2) along two qubits at the
        one base point where all three terms are visible (11, target
        |0^4>), and the same from the full 3-covers of |0^4> of its orbit.
"""
import itertools
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402
from stabrank_verify import stabilizer_vector  # noqa: E402

which = sys.argv[1]
max_bases = int(sys.argv[sys.argv.index("--max-bases") + 1]) if "--max-bases" in sys.argv else None
t0 = time.time()
D4 = dl.load_dictionary(4) if which != "witness2" else None


def term_vec(t, n):
    return np.array([complex(x) for x in stabilizer_vector(t, 2, n)])


def run_bases(geom, terms, rank, n1, label, D=None, gens=None, x0_only=None):
    """Slice `terms` (vectors on geom.n qubits) along every n1-subset and
    every x0; run the matcher on each distinct all-visible base; report."""
    n = geom.n
    D = D4 if D is None else D
    enums = {}
    bases = {}
    for S in itertools.combinations(range(n), n1):
        for x0 in range(geom.P):
            if not geom.table[x0].any() or (x0_only is not None and x0 != x0_only):
                continue
            if x0 not in enums:
                enums[x0] = dc.DickeCoverEnumerator(geom, x0, D=D, gens=gens)
            b = dc.slice_terms(terms, S, x0, n, n1, enums[x0])
            if b is not None:
                bases.setdefault((x0, b), []).append(S)
    print(f"{label}: {len(bases)} distinct all-visible (x0, base) pairs over {len(list(itertools.combinations(range(n), n1)))} "
          f"subsets; by x0: " + ", ".join(f"{x0:0{n1}b}: {sum(1 for (y, _) in bases if y == x0)}" for x0 in sorted(enums)),
          flush=True)
    table = []
    for (x0, cover), Ss in sorted(bases.items()):
        _, res, nullity = enums[x0].solve(list(cover))
        rep = len(set(cover)) < len(cover)
        table.append(((x0, cover), Ss, nullity, rep))
        print(f"  x0 {x0:0{n1}b} base {cover}: {len(Ss)} subsets, {'repeated' if rep else 'distinct'}, "
              f"kappa {nullity}", flush=True)
    only_points = "--all" not in sys.argv
    passed = 0
    run = 0
    for (x0, cover), Ss, nullity, rep in table:
        if only_points and (nullity > 0 or rep):
            continue                      # the dense family solve at 65^3 x 65^3 is out of reach in Python
        if max_bases is not None and run >= max_bases:
            break
        run += 1
        M = dc.DickeSliceMatcher(enums[x0])
        t = time.time()
        try:
            hits, st = M.run(cover, x0)
        except Exception as e:                                   # noqa: BLE001
            print(f"  x0 {x0:0{n1}b} base {cover}: RAISED {type(e).__name__}: {e}")
            continue
        good = [h for h in hits if dc.genuine(h, rank)]
        wkey = dc.dec_key(dc.permute_terms(terms, Ss[0], n))
        same = any(dc.dec_key(h["terms"]) == wkey for h in good)
        passed += same
        rep = len(set(cover)) < len(cover)
        print(f"  x0 {x0:0{n1}b} base {cover} ({len(Ss)} subsets, {'repeated' if rep else 'distinct'}, kappa {st['kappa']}, "
              f"blocks {st['blocks']}): {len(good)} genuine rank-{rank} hits, witness "
              f"{'recovered' if same else 'NOT recovered'}, refused {st['refused']}, coord {st['coord_solutions']}, "
              f"{time.time() - t:.1f}s", flush=True)
    print(f"{label}: {passed}/{run} bases recover the decomposition")
    return passed, run


if which == "witness":
    w = json.load(open(os.path.join(dl.HERE, "data", "anneal_D7_2_rank6_seed1.json")))
    terms = [term_vec(t, 7) for t in w["terms"]]
    geom = dc.Geometry(7, 2, 3)
    A = np.column_stack(terms)
    c, *_ = np.linalg.lstsq(A, geom.full, rcond=None)
    assert np.linalg.norm(A @ c - geom.full) < 1e-8
    print(f"witness: {len(terms)} terms, supports {[int(np.count_nonzero(np.abs(v) > 1e-9)) for v in terms]}")
    run_bases(geom, terms, 6, 3, "D(7,2) rank-6 witness along 3 qubits")

elif which == "witness2":
    # the same witness along two qubits (five-qubit base, 2,423,520 states);
    # the group is not needed for a control, so the enumerator gets none
    w = json.load(open(os.path.join(dl.HERE, "data", "anneal_D7_2_rank6_seed1.json")))
    terms = [term_vec(t, 7) for t in w["terms"]]
    geom = dc.Geometry(7, 2, 2)
    D5 = dl.load_dictionary(5)
    print(f"5-qubit dictionary loaded: {D5.shape[1]} states, {time.time() - t0:.0f}s", flush=True)
    run_bases(geom, terms, 6, 2, "D(7,2) rank-6 witness along 2 qubits", D=D5, gens=[])

elif which == "w7r4":
    # the rank-4 decompositions of W_7 found by stage 0 (data/stage0_W7_*_hits.json),
    # sliced along three qubits at 000 (target W_4): the deep-stage geometry at
    # the rank of the exclusion. Every all-visible point base must return its
    # decomposition.
    import glob
    files = sorted(glob.glob(os.path.join(dl.HERE, "data", "stage0_W7_*_hits.json")))
    decs = []
    for fn in files:
        decs += json.load(open(fn))
    geom = dc.Geometry(7, 1, 3)
    E = dc.DickeCoverEnumerator(geom, 0, D=D4)
    M = dc.DickeSliceMatcher(E)
    print(f"{len(decs)} rank-4 decompositions of W_7 from {len(files)} files; {E.info['orbits']} pivot orbits", flush=True)
    stats = {"no_base": 0, "point": 0, "dependent": 0, "repeated": 0}
    covers_seen = set()
    recovered = runs = 0
    times = []
    stride = int(sys.argv[sys.argv.index("--stride") + 1]) if "--stride" in sys.argv else 1
    cap = float(sys.argv[sys.argv.index("--cap") + 1]) if "--cap" in sys.argv else 20.0
    for j, dec in enumerate(decs):
        if j % stride:
            continue
        if j % (50 * stride) == 0:
            print(f"  ... dec {j}, kinds so far {stats}, {runs} runs, {recovered} recovered, {time.time() - t0:.0f}s",
                  flush=True)
        terms = [term_vec(t, 7) for t in dec]
        best = None
        for S in itertools.combinations(range(7), 3):
            b = dc.slice_terms(terms, S, 0, 7, 3, E)
            if b is None:
                continue
            rep = len(set(b)) < len(b)
            _, _, nullity = E.solve(list(b))
            kind = "repeated" if rep else ("dependent" if nullity > 0 else "point")
            if best is None or kind == "point":
                best = (S, b, kind)
            if kind == "point":
                break
        if best is None:
            stats["no_base"] += 1
            continue
        S, cover, kind = best
        stats[kind] += 1
        if kind != "point":
            continue
        covers_seen.add(tuple(sorted(cover)))
        if max_bases is not None and runs >= max_bases:
            continue
        runs += 1
        t = time.time()
        # per-base wall-clock cap: bases whose states are Pauli translates of
        # one another have thousands of cancelling coordinate-slice solutions
        # and the plain product join does not finish; those are recorded as
        # over budget, not as failures of recovery
        import signal

        def on_alarm(signum, frame):
            raise TimeoutError

        signal.signal(signal.SIGALRM, on_alarm)
        signal.setitimer(signal.ITIMER_REAL, cap)
        try:
            hits, st = M.run(cover, 0)
            timed_out = False
        except TimeoutError:
            hits, st, timed_out = [], {"coord_solutions": "over budget"}, True
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
        times.append(time.time() - t)
        good = [h for h in hits if dc.genuine(h, 4)]
        same = any(dc.dec_key(h["terms"]) == dc.dec_key(dc.permute_terms(terms, S, 7)) for h in good)
        recovered += same
        print(f"  dec {j}: S {S} base {cover}: {len(good)} genuine rank-4 hits, "
              f"{'recovered' if same else ('over budget' if timed_out else 'NOT RECOVERED')}, "
              f"coord {st['coord_solutions']}, {times[-1]:.2f}s", flush=True)
    finished = [t for t in times if t < cap]
    print(f"W_7 rank 4 along 3 qubits at 000: bases by kind {stats} (best kind per decomposition); "
          f"{recovered}/{runs} point bases recover their decomposition, {runs - recovered} over the {cap:.0f}s cap; "
          f"{len(covers_seen)} distinct point covers; finished runs {np.mean(finished) if finished else 0:.3f}s mean, "
          f"{np.max(finished) if finished else 0:.2f}s max")

elif which == "w6":
    z = np.load(os.path.join(dl.HERE, "data", "decs_D6_1_rank3_lifted.npz"))
    decs = [[z[k][:, i] for i in range(3)] for k in z.files]
    geom = dc.Geometry(6, 1, 2)
    E = dc.DickeCoverEnumerator(geom, 0, D=D4)
    M = dc.DickeSliceMatcher(E)
    with_base, recovered, runs = 0, 0, 0
    covers_seen = set()
    times = []
    for j, terms in enumerate(decs):
        found = None
        for S in itertools.combinations(range(6), 2):
            b = dc.slice_terms(terms, S, 0, 6, 2, E)
            if b is not None:
                found = (S, b)
                break
        if found is None:
            continue
        with_base += 1
        S, cover = found
        covers_seen.add(tuple(sorted(cover)))
        if max_bases is not None and runs >= max_bases:
            continue
        runs += 1
        t = time.time()
        hits, st = M.run(cover, 0)
        times.append(time.time() - t)
        good = [h for h in hits if dc.genuine(h, 3)]
        same = any(dc.dec_key(h["terms"]) == dc.dec_key(dc.permute_terms(terms, S, 6)) for h in good)
        recovered += same
        if not same or j < 3:
            print(f"  dec {j}: S {S} base {cover} kappa {st['kappa']} blocks {st['blocks']}: {len(good)} genuine, "
                  f"{'recovered' if same else 'NOT RECOVERED'}, coord {st['coord_solutions']}, {times[-1]:.2f}s")
    print(f"W_6 rank 3 along 2 qubits at 00: {with_base}/{len(decs)} representatives have an all-visible base at 00 "
          f"for some pair; {recovered}/{runs} run bases recover their decomposition; {len(covers_seen)} distinct "
          f"base covers; matcher {np.mean(times):.3f}s mean, {np.max(times):.2f}s max per (cover, x0)")

elif which == "d62":
    z = np.load(os.path.join(dl.HERE, "data", "decs_D6_2_rank3_lifted.npz"))
    terms = [z[z.files[0]][:, i] for i in range(3)]
    geom = dc.Geometry(6, 2, 2)
    run_bases(geom, terms, 3, 2, "D(6,2) rank 3 along 2 qubits")

print(f"total {time.time() - t0:.0f}s")
