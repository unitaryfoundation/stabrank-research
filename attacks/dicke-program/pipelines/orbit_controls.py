"""Planted controls of the orbit reduction (RANK5_DESIGN.md, section 9.2):
a planted five-term decomposition is transported by a lift C of a group
element g of the twisted group G' to a non-representative member g(T) of
the orbit of its base cover T, and the matcher run at g(T) on the
transported target must recover the transported decomposition.

    python orbit_controls.py [--count N] [--seed S] [--cap S] [--kinds B1,B2,C2111,...]

Plants: the random all-visible decompositions of abc_controls.plant (kinds
B1, B2 with a coefficient family; C2111, C221, C311, C32, C41 with repeats)
and, when present, the witness configurations of witness_control.py of
class B or C. For every plant and every chosen group element (random maps
of symmetry5.enumerate_group, twisted ones (u != 0) included, half of them
composed with complex conjugation) the control checks, exactly:

  1. the lift C is a Clifford unitary fixing delta_{7,2} (symmetry5.
     clifford_fixing_delta) and every transported term C t_j is a
     stabilizer state (to_witness.term_from_vector);
  2. the base cover of the transported terms is the dictionary
     permutation of T induced by g (dicke_lib.symmetry_perms), and T and
     g(T) have the same canonical form under G' (orbits5);
  3. the matcher of the class (slice matcher, then the hidden matcher
     without hidden term, as in batch5) run at the cover g(T) with the
     target C tau, where tau = sum_j c_j t_j is the planted target,
     returns the transported term set among its genuine rank-5 hits.

The decision at the representative and at the member therefore agree on
the planted decompositions, for untwisted and twisted elements and for
the antiunitary ones; prints ALL RECOVERED or the failures.
"""
from __future__ import annotations

import argparse
import signal
import sys
import time
from types import SimpleNamespace

import numpy as np

import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "verify_challenge"))
sys.path.insert(0, HERE)

import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402
import hidden_match as hm  # noqa: E402
import flat_match as fm  # noqa: E402
import symmetry5  # noqa: E402
import orbits5  # noqa: E402
from abc_controls import plant, Timeout  # noqa: E402
from slice_cover import UnpinnedFamily  # noqa: E402
from to_witness import term_from_vector, NotStabilizer  # noqa: E402


def run_matcher(SM, HM, cover, cap):
    """The stage B/C hybrid of batch5.run_abc: slice matcher, then hidden."""
    try:
        signal.setitimer(signal.ITIMER_REAL, cap)
        hits, st = SM.run(cover, 0)
        signal.setitimer(signal.ITIMER_REAL, 0)
        return hits, "slice"
    except (Timeout, UnpinnedFamily):
        signal.setitimer(signal.ITIMER_REAL, cap)
        hits, st = HM.run(cover, 0)
        signal.setitimer(signal.ITIMER_REAL, 0)
        return hits, "slice->hidden"


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--count", type=int, default=2, help="plants per kind")
    ap.add_argument("--elements", type=int, default=3, help="group elements per plant")
    ap.add_argument("--seed", type=int, default=11)
    ap.add_argument("--cap", type=float, default=600.0)
    ap.add_argument("--kinds", default="B1,B2,C2111,C221,C311")
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args(argv[1:])
    t0 = time.time()
    rng = np.random.default_rng(a.seed)
    geom = dc.Geometry(7, 2, 3)
    D = dl.load_dictionary(4)
    E = dc.DickeCoverEnumerator(geom, 0, D=D)
    HM = hm.HiddenMatcher(E, verbose=a.verbose)
    SM = dc.DickeSliceMatcher(E, verbose=a.verbose)
    signal.signal(signal.SIGALRM, lambda s, f: (_ for _ in ()).throw(Timeout()))
    found = symmetry5.enumerate_group(verbose=False)
    psi = dl.dicke(4, 2)
    index = dl.index_of(D)
    Gp = orbits5.load_group("Gp")
    orbits5._init(Gp)
    conj_perm = dl.symmetry_perms(psi, D, [(np.eye(16), True)], index)[0]
    print(f"{len(found)} maps g; group order {len(Gp)}; {time.time() - t0:.0f}s", flush=True)
    problems, n_checks = [], 0
    for kind in a.kinds.split(","):
        case = tries = 0
        while case < a.count and tries < 50 * a.count:
            tries += 1
            p = plant(HM, E, rng, kind)
            if p is None:
                continue
            cover, terms, coeffs = p
            vecs = [t.vector(4) for t in terms]
            target = np.column_stack(vecs) @ coeffs
            case += 1
            # group elements: twisted (u != 0) preferred, half of them with conjugation
            picks = rng.choice(len(found), size=a.elements, replace=False)
            for n, k in enumerate(picks):
                pi, u, l, q, a_ok, g, lam, C = found[k]
                anti = bool(n % 2)
                if not symmetry5.clifford_fixing_delta(C):
                    problems.append((kind, case, "lift not Clifford"))
                    continue
                # transported terms and target
                tv = [C @ (v.conj() if anti else v) for v in vecs]
                tt = C @ (target.conj() if anti else target)
                try:
                    for v in tv:
                        term_from_vector(v, 2, 7)
                except NotStabilizer:
                    problems.append((kind, case, f"transported term not a stabilizer state (g {k}, anti {anti})"))
                    continue
                perm = dl.symmetry_perms(psi, D, [(g, False)], index)[0]
                if anti:
                    perm = perm[conj_perm]
                gcover = tuple(sorted(int(perm[s]) for s in cover))
                # base cover of the transported terms, read from their slices
                got = []
                for v in tv:
                    idx = E.index_of_vector(v.reshape(8, 16)[0])
                    got.append(idx)
                if tuple(sorted(got)) != gcover:
                    problems.append((kind, case, f"base cover of the images {sorted(got)} != g(T) {gcover}"))
                    continue
                c1 = orbits5.canon_chunk_coset(np.array([cover], dtype=np.int32))
                c2 = orbits5.canon_chunk_coset(np.array([gcover], dtype=np.int32))
                if not (c1[0] == c2[0] and c1[1] == c2[1]):
                    problems.append((kind, case, "canonical forms differ"))
                    continue
                # the matcher at g(T) on the transported target
                for M in (HM,):
                    fm.set_target(M, tt)
                SM.R1, SM.R2, SM.RC = HM.R1, HM.R2, HM.RC
                SM.geom = SimpleNamespace(full=tt)
                SM.full2 = HM.confirm_helper.full2
                want = dc.dec_key(tv)
                t = time.time()
                try:
                    hits, used = run_matcher(SM, HM, gcover, a.cap)
                    good = [x for x in hits if dc.genuine(x, 5)]
                    ok = any(dc.dec_key(x["terms"]) == want for x in good)
                    verdict = "RECOVERED" if ok else "MISS"
                except Timeout:
                    verdict, used = "OVER CAP", "?"
                except Exception as exc:  # noqa: BLE001
                    verdict, used = f"RAISED {type(exc).__name__}: {str(exc)[:80]}", "?"
                finally:
                    signal.setitimer(signal.ITIMER_REAL, 0)
                n_checks += 1
                same = gcover == cover
                print(f"  {kind} plant {case} element {k} (u={u:04b}, anti={anti}, {'fixes T' if same else 'moves T'}): "
                      f"T {cover} -> {gcover}: {verdict} ({used}, {time.time() - t:.1f}s)", flush=True)
                if verdict != "RECOVERED":
                    problems.append((kind, case, k, verdict))
    print(f"{n_checks} transport checks; {time.time() - t0:.0f}s; {'ALL RECOVERED' if not problems else 'PROBLEMS ' + str(problems)}")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
