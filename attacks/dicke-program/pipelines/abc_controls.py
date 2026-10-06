"""Planted positive controls of the all-visible rank-5 stages A, B, C: five
terms visible at 000 through the slice matcher (dicke_cover.DickeSliceMatcher:
coefficient families, blocks) and the hidden matcher without hidden term
(hidden_match.HiddenMatcher), the two legs of the stage B/C hybrid.

    python abc_controls.py --kind K [--count N] [--seed S] [--cap S] [--matcher slice|hidden|both]

Kinds: A (five distinct independent base states), B1 (four independent
states plus a fifth in their span: kappa = 1), B2 (three independent
states plus two more in their span: kappa = 2), C2111, C221, C311, C32,
C41 (a repeated base state with distinct copies, every merged coefficient
nonzero), all. Every planted term is a random stabilizer state along the
sliced qubits with the given base slice (flat through 000, random codes),
coefficients random nonzero Gaussian integers, the target their sum; the
planted term set must be among the genuine rank-5 hits.
"""
from __future__ import annotations

import argparse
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
from flat_controls import random_visible, GAUSS  # noqa: E402
from slice_cover import UnpinnedFamily  # noqa: E402
from to_witness import term_from_vector  # noqa: E402


class Timeout(Exception):
    pass


def plant(M, E, rng, kind):
    N = E.N
    if kind == "A":
        states = list(rng.choice(N, size=5, replace=False))
        if np.linalg.matrix_rank(E.C[:, states], tol=1e-8) < 5:
            return None
        mult = [1] * 5
    elif kind in ("B1", "B2"):
        k = 4 if kind == "B1" else 3
        base = list(rng.choice(N, size=k, replace=False))
        if np.linalg.matrix_rank(E.C[:, base], tol=1e-8) < k:
            return None
        sp = E.in_span(tuple(base))
        need = 5 - k
        if len(sp) < need:
            return None
        extra = list(rng.choice(sp, size=need, replace=False))
        states = base + [int(x) for x in extra]
        mult = [1] * 5
    else:
        pattern = {"C2111": (2, 1, 1, 1), "C221": (2, 2, 1), "C311": (3, 1, 1), "C32": (3, 2), "C41": (4, 1)}[kind]
        states = list(rng.choice(N, size=len(pattern), replace=False))
        if np.linalg.matrix_rank(E.C[:, states], tol=1e-8) < len(states):
            return None
        mult = list(pattern)
    terms, coeffs, cover = [], [], []
    for s, g in zip(states, mult):
        copies = []
        while len(copies) < g:
            t = random_visible(M, rng, s)
            if all(dc.dec_key([t.vector(4)]) != dc.dec_key([c.vector(4)]) for c in copies):
                copies.append(t)
        cs = [GAUSS[rng.integers(len(GAUSS))] for _ in copies]
        if abs(sum(cs)) < 1e-9:
            return None                                   # a cancelling group: the ghost classes, not these controls
        terms += copies
        coeffs += cs
        cover += [int(s)] * g
    vecs = [t.vector(4) for t in terms]
    if np.linalg.matrix_rank(np.column_stack(vecs), tol=1e-8) < 5:
        return None
    for v in vecs:
        term_from_vector(v, 2, 7)
    return tuple(sorted(cover)), terms, np.array(coeffs, dtype=complex)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--kind", default="all")
    ap.add_argument("--count", type=int, default=4)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--cap", type=float, default=600.0)
    ap.add_argument("--matcher", default="both", choices=("slice", "hidden", "both", "a5"))
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args(argv[1:])
    kinds = ["A", "B1", "B2", "C2111", "C221", "C311", "C32", "C41"] if a.kind == "all" else [a.kind]
    rng = np.random.default_rng(a.seed)
    geom = dc.Geometry(7, 2, 3)
    E = dc.DickeCoverEnumerator(geom, 0, D=dl.load_dictionary(4))
    HM = hm.HiddenMatcher(E, verbose=a.verbose)
    SM = dc.DickeSliceMatcher(E, verbose=a.verbose)
    import a5_match
    A5 = a5_match.A5Matcher(HM)
    signal.signal(signal.SIGALRM, lambda s, f: (_ for _ in ()).throw(Timeout()))
    t0 = time.time()
    problems = []
    for kind in kinds:
        results = {}
        case = tries = 0
        while case < a.count and tries < 50 * a.count:
            tries += 1
            p = plant(HM, E, rng, kind)
            if p is None:
                continue
            cover, terms, coeffs = p
            target = np.column_stack([t.vector(4) for t in terms]) @ coeffs
            fm.set_target(HM, target)
            from types import SimpleNamespace
            SM.R1, SM.R2, SM.RC = HM.R1, HM.R2, HM.RC
            SM.geom = SimpleNamespace(full=target)
            SM.full2 = HM.confirm_helper.full2
            want = dc.dec_key([t.vector(4) for t in terms])
            for name, run in (("slice", lambda: SM.run(cover, 0)), ("hidden", lambda: HM.run(cover, 0)),
                              ("a5", lambda: A5.run(cover, 0))):
                if a.matcher == "both" and name == "a5":
                    continue
                if a.matcher not in ("both", name):
                    continue
                signal.setitimer(signal.ITIMER_REAL, a.cap)
                t = time.time()
                verdict = None
                try:
                    hits, st = run()
                    good = [x for x in hits if dc.genuine(x, 5)]
                    ok = any(dc.dec_key(x["terms"]) == want for x in good)
                    verdict = "RECOVERED" if ok else "MISS"
                    info = st.get("coord_solutions", st.get("point_solutions"))
                except Timeout:
                    verdict, info = "OVER CAP", None
                except (UnpinnedFamily, Exception) as exc:        # noqa: BLE001
                    verdict, info = f"RAISED {type(exc).__name__}: {str(exc)[:80]}", None
                finally:
                    signal.setitimer(signal.ITIMER_REAL, 0)
                dt = time.time() - t
                results.setdefault(name, []).append((verdict, dt))
                if verdict != "RECOVERED" or case < 1:
                    print(f"  {kind} case {case} {name}: cover {cover}: {verdict}, {info}, {dt:.1f}s", flush=True)
            case += 1
        for name, rs in results.items():
            rec = sum(1 for v, _ in rs if v == "RECOVERED")
            over = sum(1 for v, _ in rs if v == "OVER CAP")
            miss = sum(1 for v, _ in rs if v == "MISS")
            raised = len(rs) - rec - over - miss
            print(f"{kind} {name}: {rec} recovered, {miss} missed, {over} over cap, {raised} raised, of {len(rs)}; "
                  f"{np.mean([d for _, d in rs]):.1f}s mean, {np.max([d for _, d in rs]):.1f}s max", flush=True)
            if miss or raised:
                problems.append((kind, name, miss, raised))
    print(f"total {time.time() - t0:.0f}s; {'ALL RECOVERED' if not problems else 'PROBLEMS ' + str(problems)}")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
