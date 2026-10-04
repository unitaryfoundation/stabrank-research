"""Referee controls for S0328 (rank-4 exclusion at D(7,2)).

    s0328_controls.py planted KIND [--count N] [--seed S] [--cap SEC]
    s0328_controls.py d62 [--cap SEC]
    s0328_controls.py real STAGE [--count N] [--seed S] [--cap SEC]

planted: a four-term sum of stabilizer states is planted and the matcher of
the corresponding stage, given only the visible base cover and the hidden
count, must return the planted term set among its genuine hits. The kinds
are the classes that pipelines/step_o_planted.py does not plant:

  B          four distinct visible base states of rank 3 (a real stage B
             cover from data/degenerate_D72.json), slice matcher and hidden
             matcher
  Ccancel    a real cancelling-pair item T_2 + (b, b): two copies of b with
             coefficients c and -c, slice matcher and hidden matcher
  Cdep       the dependent 3-cover (167, 1285, 21746) with one state
             doubled, merged coefficient zero or nonzero at random
  H3far      three visible, one hidden term on a flat with no point of
             weight one ({7}, {6}, {6, 7}, {5, 3}, ...)
  H3dep      the dependent 3-cover plus one hidden term (pencil path)
  H3aab      a multiset (a, a, b) plus one hidden term (pencil path)
  H2diff     two hidden terms with different first points
  H2same     two hidden terms with one first point, different slices there
  H2par      two hidden terms with one first point and parallel slices
             there, coefficients not cancelling

d62: D(6,2) along three qubits at 000, every full 2-cover of D(3,2) with
one hidden term, rank 3. The known decomposition has the point term |1^6>,
whose flat is {111}; the hidden matcher must find it.

real: STAGE in B, C, H3; random items of the regenerated lists are re-run
(slice matcher then hidden matcher for B and C, hidden matcher for H3) and
must give no hit.

Every run also counts the float decisions that fall in a "gray zone": the
candidates of HiddenMatcher._numeric_filter whose verdict changes between
the tolerances 1e-10 and 1e-2 (the pipeline uses 1e-6), and the calls of
slice_cover._affine_solve_C whose relative residual lies between 1e-11 and
1e-3 (the pipeline uses 1e-7). Zero in both means the float tests have at
least four orders of magnitude of margin on each side on these inputs.
"""
import json
import os
import signal
import sys
import time
from types import SimpleNamespace

import s0328_env  # noqa: F401
import numpy as np

import dicke_lib as dl
import dicke_cover as dc
import hidden_match as hm
import slice_cover as sc
from slice_cover import P1, P2, Field, UnpinnedFamily
from to_witness import term_from_vector


def arg(name, default, cast=str):
    return cast(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


GRAY = {"filter_candidates": 0, "filter_gray": 0, "solveC_calls": 0, "solveC_gray": 0,
        "solveC_max_accept": 0.0, "solveC_min_reject": float("inf")}

_orig_filter = hm.HiddenMatcher._numeric_filter


def _filter(self, opts, fam, born, cands, births, rhsC, tol=1e-6):
    out = _orig_filter(self, opts, fam, born, cands, births, rhsC, tol)
    lo = _orig_filter(self, opts, fam, born, cands, births, rhsC, 1e-10)
    hi = _orig_filter(self, opts, fam, born, cands, births, rhsC, 1e-2)
    GRAY["filter_candidates"] += len(cands)
    GRAY["filter_gray"] += int(np.sum(np.asarray(lo) != np.asarray(hi)))
    return out


hm.HiddenMatcher._numeric_filter = _filter

_orig_solveC = sc._affine_solve_C


def _solveC(A, b, tol=1e-7):
    A_ = np.asarray(A, dtype=complex)
    b_ = np.asarray(b, dtype=complex)
    if A_.shape[1]:
        x0, *_ = np.linalg.lstsq(A_, b_, rcond=None)
        rel = float(np.linalg.norm(A_ @ x0 - b_) / max(1.0, np.linalg.norm(b_)))
    else:
        rel = float(np.linalg.norm(b_))
    GRAY["solveC_calls"] += 1
    if 1e-11 < rel < 1e-3:
        GRAY["solveC_gray"] += 1
    if rel <= tol:
        GRAY["solveC_max_accept"] = max(GRAY["solveC_max_accept"], rel)
    else:
        GRAY["solveC_min_reject"] = min(GRAY["solveC_min_reject"], rel)
    return _orig_solveC(A, b, tol)


sc._affine_solve_C = _solveC
hm._affine_solve_C = _solveC


class Timeout(Exception):
    pass


def _alarm(signum, frame):
    raise Timeout()


signal.signal(signal.SIGALRM, _alarm)
GAUSS = [1, 1j, -1, -1j, 2, 2j, -2, -2j, 1 + 1j, 1 - 1j, -1 + 1j, -1 - 1j]


def to_field(vec, F):
    re, im = np.rint(vec.real).astype(np.int64), np.rint(vec.imag).astype(np.int64)
    return (re + im * F.i) % F.p


class Bench:
    def __init__(self, n=7, k=2):
        self.geom = dc.Geometry(n, k, 3)
        self.n2 = n - 3
        self.E = dc.DickeCoverEnumerator(self.geom, 0, D=dl.load_dictionary(self.n2))
        self.M = hm.HiddenMatcher(self.E)
        self.SM = dc.DickeSliceMatcher(self.E)
        self.F1, self.F2 = Field(P1), Field(P2)

    def term(self, rng, idx, base, flat=None, hidden=False):
        """A random stabilizer state along the sliced qubits with slice u_idx
        at `base` and the given flat (a set of points containing base); a
        random flat through base when None (missing 000 for a hidden term)."""
        o = self.M.options(int(idx))
        if flat is None:
            while True:
                k = int(rng.integers(0, 4))
                gens = rng.choice(range(1, 8), size=k, replace=False) if k else []
                span = {0}
                for g in gens:
                    span |= {s ^ int(g) for s in span}
                if not hidden or base not in span:
                    break
            W = sorted(span - {0})
        else:
            W = sorted({x ^ base for x in flat} - {0})
        basis, span = [], {0}
        for w in W:
            if w not in span:
                basis.append(w)
                span |= {s ^ w for s in span}
        assert span == set(W) | {0}, "the flat is not affine"
        t = hm.Term(int(idx), o, base, hidden)
        for w in basis:
            ops = [op for op in t.options(w) if op[0] != hm.ABSENT]
            t = ops[int(rng.integers(len(ops)))][1]
        for w in W:
            if w not in t.codes:
                ops = t.options(w)
                t = ops[int(rng.integers(len(ops)))][1]
        return t

    def patch(self, target):
        T = target.reshape(8, 1 << self.n2)
        E, M, SM = self.E, self.M, self.SM
        E.psi = T[0].copy()
        E.psi1, E.psi2 = to_field(T[0], self.F1), to_field(T[0], self.F2)
        tabs = (to_field(T, self.F1), to_field(T, self.F2), T.astype(complex))
        M.R1, M.R2, M.RC = tabs
        M.confirm_helper.geom = SimpleNamespace(full=target)
        M.confirm_helper.full2 = to_field(target, self.F2)
        SM.R1, SM.R2, SM.RC = tabs
        SM.geom = SimpleNamespace(full=target)
        SM.full2 = to_field(target, self.F2)

    def run(self, which, cover, hidden, cap):
        signal.setitimer(signal.ITIMER_REAL, cap)
        t = time.time()
        try:
            if which == "slice":
                hits, st = self.SM.run(tuple(cover), 0)
            else:
                hits, st = self.M.run(tuple(cover), hidden)
            status = "refused" if st.get("refused") else "done"
        except Timeout:
            hits, status = [], "over cap"
        except UnpinnedFamily:
            hits, status = [], "UnpinnedFamily"
        except Exception as exc:                                  # noqa: BLE001
            hits, status = [], f"raised {type(exc).__name__}: {exc}"
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
        return hits, status, time.time() - t


def weightless_flats():
    """Affine flats of F_2^3 with no point of weight <= 1, each with its
    first point in the processing order 4, 2, 6, 1, 5, 3, 7."""
    order = [4, 2, 6, 1, 5, 3, 7]
    out = []
    pts = [6, 5, 3, 7]
    for a in pts:
        out.append({a})
    for i, a in enumerate(pts):
        for b in pts[i + 1:]:
            out.append({a, b})
    return [(min(f, key=order.index), f) for f in out]


def plant(B, kind, rng, deg):
    """(terms, coefficients, visible count, matchers to run) or None."""
    E = B.E
    if kind == "B":
        cover = deg["dependent4"][int(rng.integers(len(deg["dependent4"])))]
        terms = [B.term(rng, u, 0) for u in cover]
        coeffs = [GAUSS[int(rng.integers(len(GAUSS)))] for _ in range(4)]
        return terms, coeffs, 4, ("slice", "hidden")
    if kind == "Ccancel":
        cover = deg["cancelling_pairs"][int(rng.integers(len(deg["cancelling_pairs"])))]
        b = [u for u in set(cover) if cover.count(u) == 2][0]
        T2 = [u for u in cover if u != b]
        terms = [B.term(rng, u, 0) for u in T2]
        c1, c2 = B.term(rng, b, 0), B.term(rng, b, 0)
        if dc.dec_key([c1.vector(B.n2)]) == dc.dec_key([c2.vector(B.n2)]):
            return None
        c = GAUSS[int(rng.integers(len(GAUSS)))]
        coeffs = [GAUSS[int(rng.integers(len(GAUSS)))] for _ in range(2)] + [c, -c]
        return terms + [c1, c2], coeffs, 4, ("slice", "hidden")
    if kind == "Cdep":
        a, b_, c_ = deg["dependent3"][0]
        dbl = [a, b_, c_][int(rng.integers(3))]
        rest = [u for u in (a, b_, c_) if u != dbl]
        terms = [B.term(rng, u, 0) for u in rest]
        c1, c2 = B.term(rng, dbl, 0), B.term(rng, dbl, 0)
        if dc.dec_key([c1.vector(B.n2)]) == dc.dec_key([c2.vector(B.n2)]):
            return None
        c = GAUSS[int(rng.integers(len(GAUSS)))]
        other = -c if rng.integers(2) else GAUSS[int(rng.integers(len(GAUSS)))]
        coeffs = [GAUSS[int(rng.integers(len(GAUSS)))] for _ in range(2)] + [c, other]
        return terms + [c1, c2], coeffs, 4, ("slice", "hidden")
    if kind in ("H3far", "H3dep", "H3aab"):
        if kind == "H3far":
            vis = [int(v) for v in rng.choice(E.N, size=3, replace=False)]
        elif kind == "H3dep":
            vis = list(deg["dependent3"][0])
        else:
            vis = list(deg["repeated3"][int(rng.integers(len(deg["repeated3"])))])
        terms = [B.term(rng, u, 0) for u in vis]
        if kind == "H3aab":
            rep = [u for u in set(vis) if vis.count(u) == 2][0]
            cp = [t for t in terms if t.idx == rep]
            if dc.dec_key([cp[0].vector(B.n2)]) == dc.dec_key([cp[1].vector(B.n2)]):
                return None
        if kind == "H3far":
            fl = weightless_flats()
            base, flat = fl[int(rng.integers(len(fl)))]
            terms.append(B.term(rng, int(rng.integers(E.N)), base, flat=flat, hidden=True))
        else:
            terms.append(B.term(rng, int(rng.integers(E.N)), int(rng.choice([4, 2, 1])), hidden=True))
        coeffs = [GAUSS[int(rng.integers(len(GAUSS)))] for _ in range(4)]
        return terms, coeffs, 3, ("hidden",)
    if kind in ("H2diff", "H2same", "H2par"):
        vis = [int(v) for v in rng.choice(E.N, size=2, replace=False)]
        terms = [B.term(rng, u, 0) for u in vis]
        if kind == "H2diff":
            h1 = B.term(rng, int(rng.integers(E.N)), 4, hidden=True)
            h2 = B.term(rng, int(rng.integers(E.N)), 2, flat=[{2}, {2, 6}, {2, 1}, {2, 7}][int(rng.integers(4))],
                        hidden=True)
        elif kind == "H2same":
            a, b_ = [int(v) for v in rng.choice(E.N, size=2, replace=False)]
            h1, h2 = B.term(rng, a, 4, hidden=True), B.term(rng, b_, 4, hidden=True)
        else:
            a = int(rng.integers(E.N))
            h1, h2 = B.term(rng, a, 4, hidden=True), B.term(rng, a, 4, hidden=True)
            if dc.dec_key([h1.vector(B.n2)]) == dc.dec_key([h2.vector(B.n2)]):
                return None
        coeffs = [GAUSS[int(rng.integers(len(GAUSS)))] for _ in range(4)]
        if kind == "H2par" and abs(coeffs[2] + coeffs[3]) < 1e-9:
            return None
        return terms + [h1, h2], coeffs, 2, ("hidden",)
    raise SystemExit(f"unknown kind {kind}")


def cmd_planted(kind, count, seed, cap):
    B = Bench()
    deg = json.load(open(os.path.join(s0328_env.PIPE, "data", "degenerate_D72.json")))
    rng = np.random.default_rng(seed)
    tally = {}
    done = 0
    tries = 0
    while done < count and tries < 50 * count:
        tries += 1
        got = plant(B, kind, rng, deg)
        if got is None:
            continue
        terms, coeffs, v, matchers = got
        vecs = [t.vector(B.n2) for t in terms]
        for vec in vecs:
            term_from_vector(vec, 2, 7)
        if np.linalg.matrix_rank(np.column_stack(vecs), tol=1e-8) < 4:
            continue
        target = np.column_stack(vecs) @ np.array(coeffs)
        cover = tuple(sorted(t.idx for t in terms[:v]))
        B.patch(target)
        want = dc.dec_key(vecs)
        done += 1
        for which in matchers:
            hits, status, secs = B.run(which, cover, 4 - v, cap)
            good = [h for h in hits if dc.genuine(h, 4)]
            ok = any(dc.dec_key(h["terms"]) == want for h in good)
            verdict = "RECOVERED" if ok else ("MISS" if status == "done" else status)
            key = (which, "recovered" if ok else ("MISS" if status == "done" else status.split(":")[0]))
            tally[key] = tally.get(key, 0) + 1
            flats = [(t.base, sorted(t.base ^ o for o in t.codes)) for t in terms]
            print(f"  {kind} case {done} [{which}]: cover {cover}, hidden {4 - v}, coefficients {coeffs}, "
                  f"flats {flats}: {verdict}, {len(good)} genuine hits, {secs:.1f}s", flush=True)
    print(f"planted {kind}: " + ", ".join(f"{w} {s} {n}" for (w, s), n in sorted(tally.items())))
    return tally


def _options_any_n2(self, o):
    """hidden_match.Term.options with the number of codes taken from the
    term's option table (the pipeline hard-codes 64, the four-qubit value);
    otherwise the same rules. Used only by the d62 control (n2 = 3)."""
    import itertools
    Term, ABSENT, ANY = hm.Term, hm.ABSENT, hm.ANY
    want = None if self.geo is None else self.geo.get(o, ABSENT)
    if o in self.span:
        if want == ABSENT:
            return []
        bits = self.span[o]
        pairs = list(itertools.combinations(bits, 2))
        free = [p for p in pairs if p not in self.signs]
        out = []
        for sg in itertools.product((0, 1), repeat=len(free)):
            signs = dict(self.signs)
            signs.update(zip(free, sg))
            c = self.bcodes[bits[0]]
            for a in bits[1:]:
                c = self.o.compose(c, self.bcodes[a])
            if sum(signs[p] for p in pairs) % 2:
                c = 4 * (c // 4) + (c % 4 + 2) % 4
            codes = dict(self.codes)
            codes[o] = c
            out.append((c, Term(self.idx, self.o, self.base, self.hidden, self.basis, self.bcodes,
                                signs, self.absent, codes, self.geo)))
        return out
    out = [(ABSENT, Term(self.idx, self.o, self.base, self.hidden, self.basis, self.bcodes,
                         self.signs, self.absent | {o}, self.codes, self.geo))]
    new_span = set(self.span) | {s ^ o for s in self.span}
    if new_span & self.absent or (self.hidden and self.base in new_span):
        return out
    for c in range(self.o.absent):
        codes = dict(self.codes)
        codes[o] = c
        out.append((c, Term(self.idx, self.o, self.base, self.hidden, self.basis + (o,), self.bcodes + (c,),
                            self.signs, self.absent, codes, self.geo)))
    return out


def cmd_d62(cap):
    hm.Term.options = _options_any_n2
    B = Bench(6, 2)
    E = B.E
    covers2 = E.covers2()
    print(f"D(6,2) along three qubits at 000: base D(3,2), {E.N} states, {len(covers2)} full 2-covers")
    ones = np.zeros(64, dtype=complex)
    ones[63] = 1
    key1 = dc.dec_key([ones])[0]
    total, with_point = 0, 0
    for cover in covers2:
        hits, status, secs = B.run("hidden", cover, 1, cap)
        good = [h for h in hits if dc.genuine(h, 3)]
        pt = [h for h in good if key1 in dc.dec_key(h["terms"])]
        born = sorted({tuple(h["born_at"][0]) for h in pt}) if pt else []
        total += len(good)
        with_point += len(pt)
        print(f"  cover {cover}: {status}, {len(good)} genuine rank-3 hits, {len(pt)} containing |1^6> "
              f"(births {born}), {secs:.1f}s", flush=True)
    print(f"d62: {total} genuine rank-3 decompositions of D(6,2) from 2-covers plus one hidden term, "
          f"{with_point} with the point term |1^6> born at 111")
    return with_point


def cmd_real(stage, count, seed, cap):
    B = Bench()
    deg = json.load(open(os.path.join(s0328_env.PIPE, "data", "degenerate_D72.json")))
    c3 = json.load(open(os.path.join(s0328_env.PIPE, "data", "census_D72_3.json")))
    if stage == "B":
        items = [(tuple(c), 0) for c in deg["dependent4"]]
    elif stage == "C":
        items = [(tuple(c), 0) for c in deg["repeated4"]] + [(tuple(c), 0) for c in deg["cancelling_pairs"]]
    elif stage == "H3":
        items = [(tuple(c), 1) for c in c3["covers"]] + [(tuple(c), 1) for c in deg["dependent3"]] \
            + [(tuple(c), 1) for c in deg["repeated3"]]
    else:
        raise SystemExit("stage must be B, C or H3")
    rng = np.random.default_rng(seed)
    pick = sorted(int(v) for v in rng.choice(len(items), size=min(count, len(items)), replace=False))
    tally = {}
    nhits = 0
    for k in pick:
        cover, hidden = items[k]
        if stage in ("B", "C"):
            hits, status, secs = B.run("slice", cover, 0, min(cap, 60.0))
            path = "slice"
            if status != "done":
                hits, status, s2 = B.run("hidden", cover, 0, cap)
                secs += s2
                path = "slice->hidden"
        else:
            hits, status, secs = B.run("hidden", cover, hidden, cap)
            path = "hidden"
        nhits += len(hits)
        key = (path, status.split(":")[0])
        tally[key] = tally.get(key, 0) + 1
        print(f"  {stage} item {k}: cover {cover}, {path}, {status}, {len(hits)} hits, {secs:.1f}s", flush=True)
    print(f"real {stage}: {len(pick)} items, {nhits} hits; " + ", ".join(f"{p} {s} {n}" for (p, s), n in sorted(tally.items())))


def main():
    mode = sys.argv[1]
    t0 = time.time()
    count, seed, cap = arg("--count", 4, int), arg("--seed", 328, int), arg("--cap", 300.0, float)
    if mode == "planted":
        cmd_planted(sys.argv[2], count, seed, cap)
    elif mode == "d62":
        cmd_d62(cap)
    elif mode == "real":
        cmd_real(sys.argv[2], count, seed, cap)
    else:
        raise SystemExit(__doc__)
    print(f"float gray zone: {GRAY}")
    print(f"total {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
