"""Planted positive controls of the hidden-term matcher and of the stage C
slice matcher.

    python step_o_planted.py [--count N] [--seed S] [--hidden 0,1,2] [--cap S]
                             [--matcher hidden|pauli|slice] [--pattern 2,2] [--shape pair]

With --shape pair the first two visible terms sit on distinct base states
with the same 8-point support and carry coefficients of equal modulus
(the pair class of NOTES.md 7.2 and 8.7, on which the two-pass matcher's
pointwise pruning is empty); the other terms are random as below.

With --matcher pauli the two-pass matcher of pauli_match.py is used (one
hidden term at most). With --matcher slice the stage C matcher
(dicke_cover.DickeSliceMatcher, blocks for repeated states) is run on a
planted multiset base with the multiplicity pattern --pattern (default
2,2, the a, a, b, b multisets; 2,1,1 and 3,1 are the other stage C
patterns): one random base state per part, that many distinct random
terms on it at 000, random nonzero Gaussian-integer coefficients with
every merged coefficient nonzero, and the matcher must return the planted
term set among its genuine hits. --pattern with --matcher hidden or pauli
runs that matcher on the same planted multisets with no hidden term (the
coefficient family then has one parameter per repeat); the hidden matcher
is the fallback batch.py takes when the slice matcher raises
UnpinnedFamily. A
run that raises (UnpinnedFamily, or any error) is counted separately from
a miss, since a batch records it as undecided rather than dropping it.

For each case a random four-term "decomposition" is planted: v = 4 - h
visible terms with base point 000 and h hidden terms with a random
weight-1 base point, each a random stabilizer state along the sliced
qubits (random base state from the four-qubit dictionary, random direction
space avoiding 000 for the hidden ones, random basis codes and pair
signs), with random nonzero Gaussian-integer coefficients; every planted
term is checked to be a stabilizer state by to_witness.term_from_vector.
The target is their sum, and the matcher, given only the visible base
cover and h, must return the planted term set among its genuine hits.
Random states carry no Pauli relation, so these controls exercise the
birth and continuation logic without the cancellation degeneracy of W_7.
"""
import itertools
import os
import sys
import time
import signal
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402
import hidden_match as hm  # noqa: E402
import pauli_match as pm  # noqa: E402
from slice_cover import P1, P2, Field, exact_codes, _rank_mod, UnpinnedFamily  # noqa: E402
from to_witness import term_from_vector  # noqa: E402


def arg(name, default, cast=str):
    return cast(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


count = arg("--count", 20, int)
seed = arg("--seed", 5, int)
hiddens = [int(h) for h in arg("--hidden", "1,2,0").split(",")]
cap = arg("--cap", 120.0, float)
matcher = arg("--matcher", "hidden")
pattern = tuple(int(g) for g in arg("--pattern", "2,2").split(",")) if ("--pattern" in sys.argv or matcher == "slice") else None
shape = arg("--shape", None)                             # "pair": two visible states, same support, equal modulus
assert shape in (None, "pair"), "--shape takes pair"
if pattern is not None:
    hiddens = [0]                                        # a repeated visible base, no hidden term
    assert len(pattern) >= 2 and max(pattern) >= 2 and sum(pattern) == 4, "a stage C pattern has four terms and a repeat"
rng = np.random.default_rng(seed)
t0 = time.time()
geom = dc.Geometry(7, 1, 3)
D4 = dl.load_dictionary(4)
E = dc.DickeCoverEnumerator(geom, 0, D=D4)
M = hm.HiddenMatcher(E, verbose="--verbose" in sys.argv)
if matcher == "pauli":
    PM = pm.PauliMatcher(E, verbose="--verbose" in sys.argv)
    PM.M = M                                             # share the patched target and confirmation
    PM.P.M = M
    PM.S.use_symmetry = False                            # a planted target is not symmetric under the sliced-qubit permutations
if matcher == "slice":
    SM = dc.DickeSliceMatcher(E, verbose="--verbose" in sys.argv)
F1, F2 = Field(P1), Field(P2)
GAUSS = [1, 1j, -1, -1j, 2, 2j, -2, -2j, 1 + 1j, 1 - 1j, -1 + 1j, -1 - 1j]


def to_field(vec, F):
    re, im = np.rint(vec.real).astype(np.int64), np.rint(vec.imag).astype(np.int64)
    return (re + im * F.i) % F.p


def random_subspace(avoid):
    """A random subspace of F_2^3 not containing `avoid` (0 is always in)."""
    while True:
        k = rng.integers(0, 4)
        gens = rng.choice(range(1, 8), size=k, replace=False) if k else []
        span = {0}
        for g in gens:
            span |= {s ^ int(g) for s in span}
        if avoid not in span or avoid == 0:
            return sorted(span - {0})


def random_term(base, hidden, idx=None):
    idx = int(rng.integers(E.N)) if idx is None else int(idx)
    o = M.options(idx)
    W = random_subspace(base if hidden else -1)
    # basis: greedy over W
    basis, span = [], {0}
    for w in W:
        if w not in span:
            basis.append(w)
            span |= {s ^ w for s in span}
    t = hm.Term(idx, o, base, hidden)
    for w in basis:
        opts = [op for op in t.options(w) if op[0] != hm.ABSENT]
        t = opts[rng.integers(len(opts))][1]
    # composite offsets in a fixed order, random signs through options
    for w in W:
        if w not in t.codes:
            opts = t.options(w)
            t = opts[rng.integers(len(opts))][1]
    return t


def plant_pair(v):
    """v visible terms at 000 of which the first two have distinct base
    states with the same 8-point support (the equal-modulus same-support
    pair of NOTES.md 7.2 and 8.7; the coefficients are made equal in
    modulus by the caller)."""
    if not hasattr(plant_pair, "groups"):
        groups = {}
        for i in range(E.N):
            s = tuple(np.flatnonzero(np.abs(E.C[:, i]) > 1e-9).tolist())
            if len(s) == 8:
                groups.setdefault(s, []).append(i)
        plant_pair.groups = [g for g in groups.values() if len(g) >= 2]
    g = plant_pair.groups[rng.integers(len(plant_pair.groups))]
    a, b = rng.choice(g, size=2, replace=False)
    terms = [random_term(0, False, a), random_term(0, False, b)]
    while len(terms) < v:
        t = random_term(0, False)
        if t.idx not in (a, b):
            terms.append(t)
    return terms


def plant_repeated(pattern):
    """Terms of a multiset base with the given multiplicities: one random
    base state per part, distinct copies (as vectors) on it, all at 000."""
    idxs = rng.choice(E.N, size=len(pattern), replace=False)
    terms = []
    for idx, g in zip(idxs, pattern):
        copies = []
        while len(copies) < g:
            t = random_term(0, False, idx)
            if all(dc.dec_key([t.vector(4)]) != dc.dec_key([c.vector(4)]) for c in copies):
                copies.append(t)
        terms += copies
    return terms


signal.signal(signal.SIGALRM, lambda s, f: (_ for _ in ()).throw(TimeoutError()))
summary = {}
for h in hiddens:
    rec, over, miss, raised, times = 0, 0, 0, 0, []
    for case in range(count):
        v = 4 - h
        if pattern is not None:
            terms = plant_repeated(pattern)
        elif shape == "pair":
            terms = plant_pair(v)
            for _ in range(h):
                terms.append(random_term(int(rng.choice([4, 2, 1])), True))
        else:
            terms = [random_term(0, False) for _ in range(v)]
            for _ in range(h):
                terms.append(random_term(int(rng.choice([4, 2, 1])), True))
        vecs = [t.vector(4) for t in terms]
        for vec in vecs:
            term_from_vector(vec, 2, 7)                      # raises if not a stabilizer state
        cover = tuple(sorted(t.idx for t in terms[:v]))
        if np.linalg.matrix_rank(np.column_stack(vecs), tol=1e-8) < 4:
            continue                                         # dependent terms: not this control
        if pattern is None and len(set(cover)) < v:
            continue                                         # repeated visible state: not this control
        coeffs = np.array([GAUSS[rng.integers(len(GAUSS))] for _ in range(4)])
        if shape == "pair" and pattern is None:
            coeffs[1] = coeffs[0] * (1j ** rng.integers(4))   # equal modulus on the same-support pair
        target = np.column_stack(vecs) @ coeffs
        distinct = sorted(set(cover))
        if pattern is not None:
            merged = [sum(c for c, t in zip(coeffs, terms) if t.idx == u) for u in distinct]
            if any(abs(m) < 1e-9 for m in merged):
                continue                                     # a cancelling pair is the other stage C list
        # the visible cover must be full and independent for the pinned path
        A = E.C[:, distinct]
        if np.linalg.matrix_rank(A, tol=1e-8) < len(distinct):
            continue
        # patch the matcher's target
        T = target.reshape(8, 16)
        E.psi = T[0].copy()
        E.psi1, E.psi2 = to_field(T[0], F1), to_field(T[0], F2)
        M.R1, M.R2, M.RC = to_field(T, F1), to_field(T, F2), T.astype(complex)
        M.confirm_helper.geom = SimpleNamespace(full=target)
        M.confirm_helper.full2 = to_field(target, F2)
        if matcher == "pauli":
            PM.S.set_target(T)
            PM.P.RC = T.astype(complex)
        if matcher == "slice":
            SM.R1, SM.R2, SM.RC = to_field(T, F1), to_field(T, F2), T.astype(complex)
            SM.geom = SimpleNamespace(full=target)
            SM.full2 = to_field(target, F2)
        want = dc.dec_key(vecs)
        signal.setitimer(signal.ITIMER_REAL, cap)
        t = time.time()
        err = None
        try:
            if matcher == "pauli":
                hits, st = PM.run(cover, h)
            elif matcher == "slice":
                hits, st = SM.run(cover, 0)
            else:
                hits, st = M.run(cover, h)
            timed = False
        except TimeoutError:
            hits, st, timed = [], {}, True
        except (UnpinnedFamily, Exception) as exc:            # noqa: BLE001
            hits, st, timed, err = [], {}, False, f"{type(exc).__name__}: {exc}"
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
        times.append(time.time() - t)
        good = [x for x in hits if dc.genuine(x, 4)]
        ok = any(dc.dec_key(x["terms"]) == want for x in good)
        if timed:
            over += 1
        elif err is not None:
            raised += 1
        elif ok:
            rec += 1
        else:
            miss += 1
        if not ok or case < 2:
            flats = [(t.base, sorted(t.codes)) for t in terms]
            verdict = "RECOVERED" if ok else ("OVER CAP" if timed else ("RAISED " + err if err else "MISS"))
            sol = st.get("coord_solutions") if matcher == "slice" else st.get("point_solutions")
            print(f"  h={h} case {case}: cover {cover}, flats {flats}: {verdict}, "
                  f"{len(good)} genuine hits, stats {sol}, {times[-1]:.2f}s", flush=True)
    summary[h] = (rec, miss, over, raised, np.mean(times) if times else 0, np.max(times) if times else 0)
    label = (f"{matcher} matcher, pattern {','.join(map(str, pattern))}" if pattern is not None
             else f"{matcher} matcher, hidden {h}" + (", same-support equal-modulus pair" if shape == "pair" else ""))
    print(f"{label}: {rec} recovered, {miss} missed, {over} over cap, {raised} raised, of {rec + miss + over + raised}; "
          f"{summary[h][4]:.2f}s mean, {summary[h][5]:.1f}s max", flush=True)
print(f"total {time.time() - t0:.0f}s")
