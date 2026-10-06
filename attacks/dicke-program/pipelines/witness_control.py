"""Structural positive control of the rank-5 matchers: the rank-6 witness of
D(7,2) with one term removed (RANK5_DESIGN.md, section 5).

    python witness_control.py [--cap S] [--triples T] [--only CLASS] [--verbose]

For every triple S of sliced qubits and every term t_j of the six-term
witness (data/anneal_D7_2_rank6_seed1.json), the other five terms
decompose the target D(7,2) - c_j t_j. Their slices along S at 000 give a
visible cover (terms visible at 000) and the flats of the hidden ones; a
group of visible terms with one base slice whose coefficients cancel at
000 is a ghost group. The configuration is routed to the matcher class of
the run: five visible -> A (hidden matcher, no hidden term) or B / C
(slice matcher with the hidden fallback); four -> H4, three -> H3, two ->
H2 (flat matcher with the hidden flats); a ghost group -> the flat
matcher with ghost=. The five-term decomposition must be among the
genuine rank-5 hits. Real terms of a Dicke decomposition (point and plane
terms, Pauli-related slices, repeated base states) exercise the matchers
on the structures planted random terms do not have.
"""
from __future__ import annotations

import argparse
import itertools
import json
import os
import signal
import sys
import time
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402
import hidden_match as hm  # noqa: E402
import pauli_match as pm  # noqa: E402
import flat_match as fm  # noqa: E402
from slice_cover import UnpinnedFamily  # noqa: E402
from stabrank_verify import stabilizer_vector  # noqa: E402


class Timeout(Exception):
    pass


def term_vec(t, n):
    return np.array([complex(x) for x in stabilizer_vector(t, 2, n)])


def classify(E, HM, terms5, coeffs5):
    """(class, cover, flats, ghost, same_support) for five permuted 7-qubit
    terms (sliced qubits in front) with their coefficients."""
    pres, slices = [], []
    for v in terms5:
        T = v.reshape(8, 16)
        F = [x for x in range(8) if np.linalg.norm(T[x]) > 1e-9]
        pres.append(F)
        idx = E.index_of_vector(T[0]) if 0 in F else None
        if 0 in F and idx is None:
            raise AssertionError("a base slice is not in the dictionary")
        # the scalar of the slice relative to the dictionary state
        lam = None
        if idx is not None:
            u = E.C[:, idx]
            nz = np.flatnonzero(np.abs(u) > 1e-9)[0]
            lam = T[0][nz] / u[nz]
        slices.append((idx, lam))
    vis = [i for i in range(5) if 0 in pres[i]]
    hid = [i for i in range(5) if 0 not in pres[i]]
    groups = {}
    for i in vis:
        groups.setdefault(slices[i][0], []).append(i)
    cover, ghost = [], []
    for idx, members in groups.items():
        merged = sum(coeffs5[i] * slices[i][1] for i in members)
        if abs(merged) < 1e-9 and len(members) >= 2:
            ghost.append(members)
        else:
            cover += [idx] * len(members)
    cover = tuple(sorted(cover))
    flats = [pres[i] for i in hid]
    if len(ghost) > 1 or (ghost and len(ghost[0]) > 3):
        return "unsupported", cover, flats, None, False
    if ghost:
        if hid:
            return "unsupported", cover, flats, None, False
        return ("P3" if len(ghost[0]) == 2 else "P2"), cover, [], [pres[i] for i in ghost[0]], False
    v = len(cover)
    if v == 5:
        distinct = len(set(cover))
        if distinct < 5:
            return "C", cover, [], None, False
        rk = np.linalg.matrix_rank(E.C[:, list(cover)], tol=1e-8)
        return ("A" if rk == 5 else "B"), cover, [], None, False
    if v == 4:
        return "H4", cover, flats, None, False
    if v == 3:
        return "H3", cover, flats, None, False
    if v == 2:
        return "H2", cover, flats, None, False
    return "unsupported", cover, flats, None, False


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--cap", type=float, default=600.0)
    ap.add_argument("--triples", type=int, default=None, help="only the first T triples")
    ap.add_argument("--part", default=None, help="i/n: the i-th of n interleaved slices of the triples")
    ap.add_argument("--only", default=None, help="only this class")
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args(argv[1:])
    t0 = time.time()
    w = json.load(open(os.path.join(dl.HERE, "data", "anneal_D7_2_rank6_seed1.json")))
    terms = [term_vec(t, 7) for t in w["terms"]]
    geom = dc.Geometry(7, 2, 3)
    A = np.column_stack(terms)
    c, *_ = np.linalg.lstsq(A, geom.full, rcond=None)
    assert np.linalg.norm(A @ c - geom.full) < 1e-8 and np.linalg.matrix_rank(A, tol=1e-8) == 6
    E = dc.DickeCoverEnumerator(geom, 0, D=dl.load_dictionary(4))
    HM = hm.HiddenMatcher(E, verbose=a.verbose)
    PM = pm.PauliMatcher(E, verbose=a.verbose)
    SM = dc.DickeSliceMatcher(E, verbose=a.verbose)
    FM = fm.FlatMatcher(E, verbose=a.verbose)
    signal.signal(signal.SIGALRM, lambda s, f: (_ for _ in ()).throw(Timeout()))
    triples = list(itertools.combinations(range(7), 3))[:a.triples]
    if a.part:
        i, n = (int(v) for v in a.part.split("/"))
        triples = triples[i::n]
    summary = {}
    for S in triples:
        pt = dc.permute_terms(terms, S, 7)
        for j in range(6):
            keep = [i for i in range(6) if i != j]
            t5 = [pt[i] for i in keep]
            c5 = [c[i] for i in keep]
            target = sum(ci * ti for ci, ti in zip(c5, t5))
            # the matchers work over Z[i] modulo two primes: the control is valid only when the
            # removed term's coefficient leaves a Gaussian-integer target (the witness has
            # coefficients in Q(sqrt 2); three of its six terms qualify)
            if np.max(np.abs(target - np.rint(target.real) - 1j * np.rint(target.imag))) > 1e-9:
                summary.setdefault("irrational", []).append(("SKIP", 0.0))
                continue
            cls, cover, flats, ghost, ss = classify(E, HM, t5, c5)
            if a.only and cls != a.only:
                continue
            if cls == "unsupported":
                summary.setdefault(cls, []).append(("SKIP", 0.0))
                continue
            for M in (HM, FM):
                fm.set_target(M, target)
            PM.S.set_target(target.reshape(8, 16))
            PM.P.RC = target.reshape(8, 16).astype(complex)
            PM.M = HM
            SM.R1, SM.R2, SM.RC = HM.R1, HM.R2, HM.RC
            SM.geom = SimpleNamespace(full=target)
            SM.full2 = HM.confirm_helper.full2
            want = dc.dec_key(t5)
            signal.setitimer(signal.ITIMER_REAL, a.cap)
            t = time.time()
            used = None
            try:
                if cls == "A":
                    try:
                        signal.setitimer(signal.ITIMER_REAL, min(a.cap, 120))
                        hits, st = HM.run(cover, 0)
                        used = "hidden"
                    except Timeout:
                        signal.setitimer(signal.ITIMER_REAL, a.cap)
                        hits, st = PM.run(cover, 0)
                        used = "pauli"
                elif cls in ("B", "C"):
                    try:
                        signal.setitimer(signal.ITIMER_REAL, min(a.cap, 120))
                        hits, st = SM.run(cover, 0)
                        used = "slice"
                    except (Timeout, UnpinnedFamily):
                        signal.setitimer(signal.ITIMER_REAL, a.cap)
                        hits, st = HM.run(cover, 0)
                        used = "slice->hidden"
                else:
                    hits, st = FM.run(cover, flats, ghost=ghost, same_support=ss)
                    used = "flat"
                good = [x for x in hits if dc.genuine(x, 5)]
                ok = any(dc.dec_key(x["terms"]) == want for x in good)
                verdict = "RECOVERED" if ok else "MISS"
            except Timeout:
                verdict = "OVER CAP"
            except Exception as exc:                          # noqa: BLE001
                verdict = f"RAISED {type(exc).__name__}: {str(exc)[:100]}"
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
            dt = time.time() - t
            summary.setdefault(cls, []).append((verdict, dt))
            if verdict != "RECOVERED" or a.verbose:
                print(f"  S={S} drop {j}: {cls} cover {cover} flats {flats} ghost {ghost}: {verdict} ({used}), {dt:.1f}s",
                      flush=True)
    problems = []
    for cls, rs in sorted(summary.items()):
        rec = sum(1 for v, _ in rs if v == "RECOVERED")
        over = sum(1 for v, _ in rs if v == "OVER CAP")
        miss = sum(1 for v, _ in rs if v == "MISS")
        skip = sum(1 for v, _ in rs if v == "SKIP")
        raised = len(rs) - rec - over - miss - skip
        print(f"{cls}: {rec} recovered, {miss} missed, {over} over cap, {raised} raised, {skip} skipped, of {len(rs)}; "
              f"{np.mean([d for _, d in rs]):.1f}s mean, {np.max([d for _, d in rs]):.1f}s max", flush=True)
        if miss or raised:
            problems.append((cls, miss, raised))
    print(f"total {time.time() - t0:.0f}s; {'ALL RECOVERED' if not problems else 'PROBLEMS ' + str(problems)}")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
