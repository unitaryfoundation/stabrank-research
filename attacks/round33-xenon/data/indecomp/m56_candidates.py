"""Word dictionaries from stored decompositions of |H>^m, m = 4, 5, 6.

Candidates: the span of each stored minimal decomposition (the 30 rank-4
lists at m = 4, the board witnesses at m = 5 and m = 6), the span of a
decomposition together with its image under one or two symmetries of
|T>^m (qubit permutations, K = S X on one qubit, the antiunitary X^(x)m
followed by conjugation, and Z^(x)m, which sends |T>^m to its Galois
conjugate and so preserves every dictionary statistic), and the span of two
distinct decompositions. For every candidate the letters are listed (by
projection of the full dictionary at m = 4, 5; flat by flat at m = 6, and
both ways at m = 5 as a control), then s, the per-component cover numbers,
R_1 and R_2 by MILP.

Usage: m56_candidates.py [--m 4 5 6] [--workers W] [--random R] [--out DIR]
"""

from __future__ import annotations

import argparse
import itertools
import json
import os
import sys
import time
from multiprocessing import get_context

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import indecomp as ic  # noqa: E402
from common import term_vector  # noqa: E402

_CACHE = {}


def from_repo_frame(v, m):
    C = np.linalg.inv(ic.repo_clifford())
    out = np.asarray(v, dtype=complex).reshape((2,) * m)
    for q in range(m):
        out = np.moveaxis(np.tensordot(C, out, axes=([1], [q])), 0, q)
    return out.reshape(-1)


def integerize(v):
    """Scale a stabilizer vector so its entries are exactly in {0, +-1, +-i}."""
    v = np.asarray(v, dtype=complex)
    nz = np.flatnonzero(np.abs(v) > 1e-9)
    w = v / v[nz[0]]
    out = np.rint(w.real) + 1j * np.rint(w.imag)
    if np.abs(out - w).max() > 1e-6:
        raise ValueError("not a {0, +-1, +-i} pattern")
    return out


def load_terms(path, m):
    with open(path) as f:
        rec = json.load(f)
    terms = rec["witness"]["terms"] if "witness" in rec else rec
    return [integerize(from_repo_frame(term_vector(t, 2, m), m)) for t in terms]


def load_m4_lists():
    with open(os.path.join(ic.ROOT, "research", "constructions", "data", "qubit_H_m4_rank4.json")) as f:
        rec = json.load(f)
    return [[integerize(from_repo_frame(term_vector(t, 2, 4), 4)) for t in dec]
            for dec in rec["decompositions"]]


def symmetries(m, n_random, seed=3):
    """Named symmetries of |T>^m (or of its Galois plane) as (name, U, anti)."""
    K = np.array([[0, 1], [1j, 0]])
    X = np.array([[0, 1], [1, 0]])
    Z = np.diag([1, -1])
    I2 = np.eye(2)
    out = []
    for i, j in itertools.combinations(range(m), 2):
        perm = list(range(m))
        perm[i], perm[j] = j, i
        out.append((f"swap{i}{j}", ic.qubit_perm_matrix(perm, m), False))
    if m >= 3:
        perm = list(range(1, m)) + [0]
        out.append(("cycle", ic.qubit_perm_matrix(perm, m), False))
    for i in range(m):
        out.append((f"K{i}", ic.kron_all([K if q == i else I2 for q in range(m)]), False))
    out.append(("Kall", ic.kron_all([K] * m), False))
    out.append(("Xconj", ic.kron_all([X] * m), True))
    out.append(("Zall", ic.kron_all([Z] * m), False))
    out.append(("ZallXconj", ic.kron_all([Z @ X] * m), True))
    rng = np.random.default_rng(seed)
    for r in range(n_random):
        perm = list(rng.permutation(m))
        sub = rng.integers(0, 2, size=m)
        anti = bool(rng.integers(0, 2))
        gal = bool(rng.integers(0, 2))
        U = ic.qubit_perm_matrix(perm, m) @ ic.kron_all([K if s else I2 for s in sub])
        if anti:
            U = U @ ic.kron_all([X] * m)
        if gal:
            U = ic.kron_all([Z] * m) @ U
        out.append((f"rand{r}", U, anti))
    return out


def apply(sym, vecs):
    _, U, anti = sym
    return [integerize(U @ (v.conj() if anti else v)) for v in vecs]


def dictionary_for(m):
    if m not in _CACHE:
        _CACHE[m] = ic.stab_dictionary(m) if m <= 5 else None
    return _CACHE[m]


def letters_of(vecs, m, control=False):
    """Letters in span(vecs): dictionary projection at m <= 5, flats at m = 6."""
    B = ic.orth_basis(vecs)
    D = dictionary_for(m)
    if D is not None:
        hits = ic.letters_in_dict(B, D)
        L = ic.decode(D[hits])
        if control:
            F = ic.letters_in(B, m)
            if {ic.vec_key(x) for x in F} != {ic.vec_key(x) for x in L}:
                raise AssertionError("flat enumeration disagrees with the dictionary")
        return L
    F = ic.letters_in(B, m)
    return np.array([integerize(x) for x in F]) if F else np.zeros((0, 1 << m), dtype=complex)


def span_key(vecs):
    B = ic.orth_basis(vecs)
    P = B.conj().T @ B
    return np.round(P, 6).tobytes()


def build_candidates(m, n_random):
    cands = []
    if m == 4:
        lists = load_m4_lists()
        for i, j in itertools.combinations(range(len(lists)), 2):
            cands.append((f"m4 pair ({i},{j})", lists[i] + lists[j]))
        base = {"dec0": lists[0], "dec5": lists[5]}
    elif m == 5:
        D5 = load_terms(os.path.join(ic.ROOT, "bounds", "qubit_H-m5-upper-6.json"), 5)
        base = {"W6": D5}
        cands.append(("m5 W6 (rank 6 witness)", D5))
    else:
        D6 = load_terms(os.path.join(ic.ROOT, "bounds", "qubit_H-m6-upper-6.json"), 6)
        D7 = load_terms(os.path.join(ic.ROOT, "bounds", "qubit_H-m6-upper-7.json"), 6)
        base = {"W6": D6, "W7": D7}
        cands.append(("m6 W6 (QPG rank 6)", D6))
        cands.append(("m6 W7 (BSS rank 7)", D7))
        cands.append(("m6 W6+W7", D6 + D7))
    syms = symmetries(m, n_random)
    for name, Dv in base.items():
        for s in syms:
            cands.append((f"m{m} {name}+{s[0]}", Dv + apply(s, Dv)))
        gens = [s for s in syms if not s[0].startswith("rand")]
        for s1, s2 in itertools.combinations(gens, 2):
            if len(gens) > 12 and not (s1[0].startswith("swap") and s2[0].startswith("K")):
                continue
            cands.append((f"m{m} {name}+{s1[0]}+{s2[0]}", Dv + apply(s1, Dv) + apply(s2, Dv)))
    # dedupe by span
    seen = {}
    for name, vecs in cands:
        k = span_key(vecs)
        if k not in seen:
            seen[k] = (name, vecs)
    return list(seen.values())


def _work(args):
    name, vecs, m, r2cap, tl = args
    t0 = time.time()
    v = ic.target_T(m)
    B = ic.orth_basis(vecs)
    if not ic.in_span(v, B, 1e-7):
        raise AssertionError(f"{name}: target not in span")
    L = letters_of(vecs, m, control=(m == 5 and B.shape[0] <= 9))
    st = ic.dictionary_stats(L, m, with_R2=True, r2_cap=r2cap, time_limit=tl)
    st["name"] = name
    st["dim"] = int(B.shape[0])
    st["m"] = m
    st["seconds"] = time.time() - t0
    st.pop("v_parts", None)
    for k in ("R2_a", "R2_b"):
        if st.get(k) is not None:
            st[k] = [[float(c.real), float(c.imag)] for c in st[k]]
    if st.get("R2_words") is not None:
        st["R2_words"] = [list(w) for w in st["R2_words"]]
    st["letters_repo_terms"] = [ic.witness_term(x, m) for x in L] if L.shape[0] <= 400 else None
    return st


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, nargs="+", default=[4, 5, 6])
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--random", type=int, default=24)
    ap.add_argument("--r2cap", type=int, default=300)
    ap.add_argument("--time-limit", type=float, default=300.0)
    ap.add_argument("--out", default=os.path.join(HERE, "results"))
    a = ap.parse_args(argv[1:])
    os.makedirs(a.out, exist_ok=True)
    ctx = get_context("fork")
    for m in a.m:
        t0 = time.time()
        cands = build_candidates(m, a.random)
        print(f"m={m}: {len(cands)} distinct candidate spans", flush=True)
        jobs = [(name, vecs, m, a.r2cap, a.time_limit) for name, vecs in cands]
        rows = []
        with ctx.Pool(a.workers) as pool:
            for i, st in enumerate(pool.imap_unordered(_work, jobs, chunksize=1)):
                rows.append(st)
                if (i + 1) % 20 == 0:
                    print(f"  {i + 1}/{len(jobs)} done, {time.time() - t0:.0f}s", flush=True)
        rows.sort(key=lambda r: (r.get("g2") if r.get("g2") is not None else 9, -r["nL"]))
        with open(os.path.join(a.out, f"m{m}_candidates_stats.json"), "w") as f:
            json.dump(rows, f)
        print(f"{'name':<28} {'dim':>3} {'|L|':>4} {'rk':>3} {'s':>2} {'t_i':>22} {'R1':>3} {'R2':>4} "
              f"{'F1':>6} {'F12':>6} {'g2':>6}")
        for r in rows:
            print(f"{r['name']:<28} {r['dim']:>3} {r['nL']:>4} {r['rank']:>3} {r['s']:>2} "
                  f"{str(r.get('t_per_component')):>22} {str(r.get('R1')):>3} {str(r.get('R2')):>4} "
                  f"{r.get('F1', 0):6.4f} {r.get('F12', 0):6.4f} {r.get('g2', float('nan')):6.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
