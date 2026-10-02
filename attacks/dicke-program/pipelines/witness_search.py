"""Heuristic witness search (upper bounds) with exact verification of hits.

    witness_search.py TARGET RANK [--strategy anneal|warm|sym] [--seeds N]
                      [--seed0 S] [--iters I] [--cooling C] [--real]
                      [--clifford R] [--warm-from FILE] [--orbit-sizes a,b,..]
                      [--shift-unit g] [--tag TAG] [--budget SECONDS]
                      [--out DIR] [--prio P] [--worker W]

Targets (0/1 indicator vectors, normalized):
    D(n,k)        the Dicke state on n qubits of weight k
    W(a,b)        W_a tensor W_b, block qubit order (first a, then b qubits)
    Wi(a,a)       W_a tensor W_a, interleaved order (a_1 b_1 a_2 b_2 ...), so
                  the simultaneous cyclic shift is the qubit shift by 2
    G(n:01,02,..) the edge indicator of a graph (hyperedges as digit strings
                  over 0..9, so n <= 10)

Strategies:
    anneal  the repository annealer (stabrank_core.run_sa_pauli_expansion),
            one chain per process, random stabilizer start; --fixdim d keeps
            every term at support dimension d (support-preserving Clifford
            moves), --dims k1,..,kr starts from random flats of those
            dimensions and keeps them (no resets)
    warm    the same annealer started from the terms of a known witness
            (--warm-from, witness JSON with "terms"), pruned to RANK by
            repeatedly dropping the least significant term
    hop     iterated local search: the first seed anneals from a random
            start; every later seed takes the worker's best basis so far,
            replaces --hop-replace random terms by random stabilizer states,
            and anneals again from --temp (use a lower --temp than 1)
    sym     the cyclic-orbit symmetric ansatz (run_symmetric_sa, C++ engine)
            with --shift-unit and --orbit-sizes (sum = RANK); without
            --orbit-sizes it cycles through the admissible partitions

Every run appends one JSON line to OUT/runs_TAG.jsonl. A residual below 1e-9
is verified exactly in two independent ways (a Fraction-arithmetic solve over
Q(i) on the Gaussian-integer term vectors and a sympy solve on the challenge
verifier's stabilizer_vector), and a verified hit is written to
OUT/hits/<target>_rank<r>_<tag>_seed<s>.json, after which the worker exits 0.
The best (lowest-residual) final basis of the worker is saved to
OUT/best/<...>.npz for later completion searches.
"""
from __future__ import annotations

import argparse
import datetime
import itertools
import json
import math
import os
import socket
import sys
import time
from fractions import Fraction

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "verify_challenge"))

from to_witness import term_from_vector, NotStabilizer  # noqa: E402


# ------------------------------------------------------------------ targets --

def _idx(bits, n):
    """Index of the basis vector with 1s at the qubit positions in bits
    (qubit 0 is the most significant bit, as in the challenge verifier)."""
    return sum(1 << (n - 1 - b) for b in bits)


def parse_target(spec):
    """(name, n, integer 0/1 vector, description)."""
    s = spec.replace(" ", "")
    if s.startswith("D(") and s.endswith(")"):
        n, k = (int(x) for x in s[2:-1].split(","))
        v = np.zeros(1 << n, dtype=np.int64)
        for bits in itertools.combinations(range(n), k):
            v[_idx(bits, n)] = 1
        return f"D{n}_{k}", n, v, f"Dicke state D({n},{k})"
    if (s.startswith("W(") or s.startswith("Wi(")) and s.endswith(")"):
        inter = s.startswith("Wi(")
        a, b = (int(x) for x in s[s.index("(") + 1:-1].split(","))
        n = a + b
        if inter and a != b:
            raise ValueError("Wi(a,b) needs a == b")
        v = np.zeros(1 << n, dtype=np.int64)
        for i in range(a):
            for j in range(b):
                if inter:
                    bits = (2 * i, 2 * j + 1)
                else:
                    bits = (i, a + j)
                v[_idx(bits, n)] = 1
        return (f"W{a}x{b}{'i' if inter else ''}", n, v,
                f"W_{a} tensor W_{b}, {'interleaved' if inter else 'block'} qubit order")
    if s.startswith("G(") and s.endswith(")"):
        head, edges = s[2:-1].split(":")
        n = int(head)
        v = np.zeros(1 << n, dtype=np.int64)
        for e in edges.split(","):
            bits = [int(c) for c in e]
            if len(set(bits)) != len(bits) or max(bits) >= n:
                raise ValueError(f"bad edge {e}")
            v[_idx(bits, n)] = 1
        name = f"G{n}_{len(edges.split(','))}e_{abs(hash(edges)) % 10 ** 6:06d}"
        return name, n, v, f"hypergraph indicator on {n} vertices, edges {edges}"
    raise ValueError(f"unknown target {spec}")


# -------------------------------------------------------------- exact checks --

def term_int_vector(term, n):
    """The Gaussian-integer vector sum_y i^{l.y} (-1)^{Q(y)} |x0 + W y> as two
    int arrays (real, imaginary). Mirrors stabrank_verify.stabilizer_vector
    for p = 2 without the normalization."""
    k = int(term["k"])
    x0 = [int(a) % 2 for a in term["x0"]]
    W = [[int(a) % 2 for a in row] for row in term["W"]]
    Q = [[int(a) % 2 for a in row] for row in term["Q"]]
    ell = [int(a) % 4 for a in term["l"]]
    re = np.zeros(1 << n, dtype=np.int64)
    im = np.zeros(1 << n, dtype=np.int64)
    seen = set()
    for y in itertools.product(range(2), repeat=k):
        x = [(x0[c] + sum(y[r] * W[r][c] for r in range(k))) % 2 for c in range(n)]
        pos = 0
        for c in x:
            pos = pos * 2 + c
        if pos in seen:
            raise ValueError("W is not injective")
        seen.add(pos)
        q = sum(Q[i][j] * y[i] * y[j] for i in range(k) for j in range(i, k))
        lin = sum(ell[i] * y[i] for i in range(k))
        e = (lin + 2 * q) % 4
        re[pos], im[pos] = [(1, 0), (0, 1), (-1, 0), (0, -1)][e]
    return re, im


def _cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def _cdiv(a, b):
    d = b[0] * b[0] + b[1] * b[1]
    return ((a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d)


def _csub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def exact_fit_fraction(terms, n, tvec):
    """Solve sum_j c_j v_j = tvec exactly over Q(i), where v_j are the
    Gaussian-integer term vectors; returns the coefficients as pairs of
    Fractions, or None if the target is not in the span. Independent of
    sympy; every row is re-checked after the solve."""
    cols = [term_int_vector(t, n) for t in terms]
    r = len(cols)
    N = 1 << n
    rows = [[(Fraction(int(cols[j][0][x])), Fraction(int(cols[j][1][x]))) for j in range(r)]
            + [(Fraction(int(tvec[x])), Fraction(0))] for x in range(N)]
    zero = (Fraction(0), Fraction(0))
    piv_rows = []
    rank = 0
    for col in range(r):
        p = next((i for i in range(rank, N) if rows[i][col] != zero), None)
        if p is None:
            return None  # dependent terms: not a rank-r witness
        rows[rank], rows[p] = rows[p], rows[rank]
        pv = rows[rank][col]
        rows[rank] = [_cdiv(a, pv) for a in rows[rank]]
        for i in range(N):
            if i != rank and rows[i][col] != zero:
                f = rows[i][col]
                rows[i] = [_csub(a, _cmul(f, b)) for a, b in zip(rows[i], rows[rank])]
        piv_rows.append(col)
        rank += 1
    for i in range(rank, N):
        if rows[i][r] != zero:
            return None
    coeffs = [rows[i][r] for i in range(r)]
    # independent re-check on the integer vectors
    for x in range(N):
        sre = sum(c[0] * int(cols[j][0][x]) - c[1] * int(cols[j][1][x]) for j, c in enumerate(coeffs))
        sim = sum(c[0] * int(cols[j][1][x]) + c[1] * int(cols[j][0][x]) for j, c in enumerate(coeffs))
        if sre != int(tvec[x]) or sim != 0:
            return None
    return coeffs


def exact_fit_sympy(terms, n, tvec):
    """Second, independent exact check with the challenge verifier's
    stabilizer_vector (sympy, normalized terms, target normalized by
    sqrt(|support|)). Returns the sympy coefficients or None."""
    import sympy as sp
    from stabrank_verify import stabilizer_vector
    cols = [stabilizer_vector(t, 2, n) for t in terms]
    A = sp.Matrix.hstack(*cols)
    target = sp.Matrix([int(x) for x in tvec]) / sp.sqrt(int(tvec.sum()))
    try:
        sol, params = A.gauss_jordan_solve(target)
    except ValueError:
        return None
    if params.shape[0] != 0:
        return None
    if sp.simplify(A * sol - target) != sp.zeros(1 << n, 1):
        return None
    return [sp.nsimplify(sp.simplify(s)) for s in sol]


def verify_hit(vecs, n, tvec):
    """Parametrize every term exactly and run both exact fits. Returns the
    hit record or raises NotStabilizer / ValueError."""
    terms = [term_from_vector(v, 2, n) for v in vecs]
    cf = exact_fit_fraction(terms, n, tvec)
    if cf is None:
        raise ValueError("fraction fit failed: target not in the exact span")
    cs = exact_fit_sympy(terms, n, tvec)
    if cs is None:
        raise ValueError("sympy fit failed: target not in the exact span")
    return {"terms": terms,
            "coeffs_int": [[str(a), str(b)] for a, b in cf],
            "coeffs_int_convention": "sum_j (re_j + i im_j) * T_j = indicator, with T_j the "
                                     "unnormalized i^{l.y} (-1)^{Q(y)} vector of term j",
            "coeffs_unit": [str(c) for c in cs],
            "coeffs_unit_convention": "challenge verifier stabilizer_vector terms (unit norm) "
                                      "against the unit-norm target"}


# ----------------------------------------------------------------- searches --

def anneal_run(psi, n, rank, seed, a, basis):
    from stabrank.stabrank_core import run_sa_pauli_expansion
    _, funcs, _, err, _, _ = run_sa_pauli_expansion(
        target=psi, n_orig=n, p_prime=2, k_subset_size=rank, initial_basis=basis,
        initial_temperature=a.temp, cooling_rate=a.cooling, num_iterations_at_temp=a.iters,
        min_temperature=a.min_temp, atol=1e-7, two_func_perturb_prob=0.3,
        random_replace_prob=(0.0 if a.dims else 0.05), use_real_qubit_moves=a.real,
        clifford_ratio=a.clifford, early_exit_threshold=1e-9, seed=seed, num_chains=1,
        fixed_dimension=fixed_dim(a))
    return float(err), [np.asarray(f, dtype=complex) for f in funcs]


def fixed_dim(a):
    """The kernel's fixed_dimension argument: -1 (default moves), --fixdim d
    (every term of dimension d, support-preserving Clifford moves, resets
    at dimension d), or with --dims the first listed dimension (resets are
    then switched off, so every term keeps its initial dimension)."""
    if a.dims:
        return int(a.dims.split(",")[0])
    return a.fixdim


def random_term(n, k, rng):
    """A uniformly random affine k-flat with a random Z_4 quadratic phase,
    as a unit vector (p = 2)."""
    while True:
        W = rng.integers(0, 2, size=(k, n))
        # rank over F_2
        M = W.copy() % 2
        r = 0
        for c in range(n):
            piv = next((i for i in range(r, k) if M[i, c]), None)
            if piv is None:
                continue
            M[[r, piv]] = M[[piv, r]]
            for i in range(k):
                if i != r and M[i, c]:
                    M[i] ^= M[r]
            r += 1
        if r == k:
            break
    Q = [[int(rng.integers(0, 2)) if j > i else 0 for j in range(k)] for i in range(k)]
    term = {"k": k, "x0": [int(x) for x in rng.integers(0, 2, size=n)],
            "W": [[int(x) for x in row] for row in W], "Q": Q,
            "l": [int(x) for x in rng.integers(0, 4, size=k)]}
    re, im = term_int_vector(term, n)
    v = re.astype(complex) + 1j * im.astype(complex)
    return v / np.linalg.norm(v)


def random_basis(n, rank, seed, a=None):
    if a is not None and a.dims:
        dims = [int(x) for x in a.dims.split(",")]
        if len(dims) != rank:
            raise ValueError("--dims must list one dimension per term")
        rng = np.random.default_rng(seed)
        return [random_term(n, k, rng) for k in dims]
    if a is not None and a.fixdim >= 0:
        rng = np.random.default_rng(seed)
        return [random_term(n, a.fixdim, rng) for _ in range(rank)]
    from stabrank import generate_random_stabilizer_state
    np.random.seed(seed)
    return [generate_random_stabilizer_state(n, p=2) for _ in range(rank)]


def warm_basis(path, n, rank, psi):
    from stabrank import (can_represent_as_linear_combination,
                          prune_least_significant_basis_function)
    sub = json.load(open(path))
    terms = sub["terms"] if "terms" in sub else sub["witness"]["terms"]
    funcs = []
    for t in terms:
        re, im = term_int_vector(t, n)
        v = re.astype(complex) + 1j * im.astype(complex)
        funcs.append(v / np.linalg.norm(v))
    while len(funcs) > rank:
        funcs, _, _ = prune_least_significant_basis_function(
            psi, funcs, can_represent_as_linear_combination)
    return funcs


def sym_partitions(n, shift_unit, rank):
    """Orbit-size multisets (sizes dividing the group order n/shift_unit)
    summing to rank, largest sizes first."""
    order = n // shift_unit
    sizes = [d for d in range(1, order + 1) if order % d == 0]
    out = []

    def rec(rem, maxsize, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        for s in sizes:
            if s <= maxsize and s <= rem:
                rec(rem - s, s, cur + [s])
    rec(rank, rank, [])
    out.sort(key=lambda t: (-max(t), len(t)))
    return out


def sym_run(psi, n, seed, shift_unit, orbit_sizes, a):
    from stabrank.stabrank_core import run_symmetric_sa
    err, cols, coeffs = run_symmetric_sa(
        np.ascontiguousarray(psi, dtype=complex), n, 2, shift_unit, list(orbit_sizes),
        initial_temperature=a.temp, min_temperature=a.min_temp, cooling_rate=a.cooling,
        iterations_at_temp=a.iters, reseed_prob=0.02, two_seed_prob=0.2,
        early_exit=1e-12, audit_every=5000, seed=seed, num_chains=1)
    return float(err), [np.asarray(c, dtype=complex) for c in cols]


# --------------------------------------------------------------------- main --

def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("target")
    ap.add_argument("rank", type=int)
    ap.add_argument("--strategy", default="anneal", choices=["anneal", "warm", "sym", "hop"])
    ap.add_argument("--hop-replace", type=int, default=2,
                    help="hop: how many terms of the current best basis to replace per seed")
    ap.add_argument("--seeds", type=int, default=1000000)
    ap.add_argument("--seed0", type=int, default=1)
    ap.add_argument("--iters", type=int, default=3000)
    ap.add_argument("--cooling", type=float, default=0.99)
    ap.add_argument("--temp", type=float, default=1.0)
    ap.add_argument("--min-temp", type=float, default=1 / 4000)
    ap.add_argument("--real", action="store_true")
    ap.add_argument("--clifford", type=float, default=0.5)
    ap.add_argument("--fixdim", type=int, default=-1,
                    help="every term of this support dimension (Clifford moves only)")
    ap.add_argument("--dims", default="",
                    help="comma list of support dimensions, one per term; Clifford moves only, "
                         "no resets, so the dimensions are kept throughout")
    ap.add_argument("--warm-from", default="")
    ap.add_argument("--orbit-sizes", default="")
    ap.add_argument("--shift-unit", type=int, default=1)
    ap.add_argument("--tag", default="run")
    ap.add_argument("--budget", type=float, default=3600.0)
    ap.add_argument("--out", default=os.path.join(HERE, "results", "witnesses", "search"))
    ap.add_argument("--prio", type=int, default=9)
    ap.add_argument("--worker", type=int, default=0)
    a = ap.parse_args()

    name, n, tvec, desc = parse_target(a.target)
    psi = tvec.astype(complex) / np.sqrt(float(tvec.sum()))
    os.makedirs(os.path.join(a.out, "hits"), exist_ok=True)
    os.makedirs(os.path.join(a.out, "best"), exist_ok=True)
    log = os.path.join(a.out, f"runs_{a.tag}.jsonl")
    host = socket.gethostname()
    settings = {"iters": a.iters, "cooling": a.cooling, "temp": a.temp, "min_temp": a.min_temp}
    if a.strategy in ("anneal", "warm", "hop"):
        settings.update({"real": a.real, "clifford": a.clifford, "chains": 1})
        if a.strategy == "hop":
            settings["hop_replace"] = a.hop_replace
        if a.dims:
            settings["dims"] = a.dims
        elif a.fixdim >= 0:
            settings["fixdim"] = a.fixdim
    if a.strategy == "warm":
        settings["warm_from"] = os.path.basename(a.warm_from)
    parts = None
    if a.strategy == "sym":
        settings["shift_unit"] = a.shift_unit
        parts = ([tuple(int(x) for x in a.orbit_sizes.split(","))] if a.orbit_sizes
                 else sym_partitions(n, a.shift_unit, a.rank))
        if not parts:
            print("no admissible orbit partition", flush=True)
            return 3
    t_start = time.time()
    best = (None, None, None)
    print(f"{name} ({desc}) rank {a.rank} strategy {a.strategy} {settings} "
          f"seeds from {a.seed0} budget {a.budget:.0f}s", flush=True)
    for seed in range(a.seed0, a.seed0 + a.seeds):
        if time.time() - t_start > a.budget:
            print("budget exhausted", flush=True)
            break
        t0, c0 = time.time(), time.process_time()
        extra = {}
        try:
            if a.strategy == "anneal":
                err, vecs = anneal_run(psi, n, a.rank, seed, a, random_basis(n, a.rank, seed, a))
            elif a.strategy == "warm":
                err, vecs = anneal_run(psi, n, a.rank, seed, a, warm_basis(a.warm_from, n, a.rank, psi))
            elif a.strategy == "hop":
                if best[2] is None:
                    basis = random_basis(n, a.rank, seed, a)
                else:
                    rng = np.random.default_rng(seed)
                    basis = [v.copy() for v in best[2]]
                    fresh = random_basis(n, a.rank, seed, a)
                    for j in rng.choice(a.rank, size=min(a.hop_replace, a.rank), replace=False):
                        basis[j] = fresh[j]
                    extra["hop_from"] = round(best[0], 6)
                err, vecs = anneal_run(psi, n, a.rank, seed, a, basis)
            else:
                part = parts[(seed - a.seed0) % len(parts)]
                extra["orbit_sizes"] = list(part)
                err, vecs = sym_run(psi, n, seed, a.shift_unit, part, a)
        except Exception as exc:  # a kernel exception must not kill the worker
            err, vecs = float("nan"), []
            extra["error"] = repr(exc)
        wall, cpu = time.time() - t0, time.process_time() - c0
        rec = {"when": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
               "target": name, "spec": a.target, "n": n, "rank": a.rank,
               "strategy": a.strategy, "settings": settings, "seed": seed,
               "wall_s": round(wall, 1), "cpu_s": round(cpu, 1), "residual": err,
               "solved": bool(err < 1e-9), "tag": a.tag, "worker": a.worker, "host": host}
        rec.update(extra)
        exact = None
        if err < 1e-9:
            try:
                hit = verify_hit(vecs, n, tvec)
                exact = True
            except (NotStabilizer, ValueError) as exc:
                exact = False
                rec["refit"] = f"failed: {exc}"
        rec["exact"] = exact
        if exact:
            path = os.path.join(a.out, "hits", f"{name}_rank{a.rank}_{a.tag}_seed{seed}.json")
            out = {"target": a.target, "name": name, "description": desc, "n": n,
                   "rank": a.rank, "exact": True, "strategy": a.strategy, "settings": settings,
                   "seed": seed, "residual": err, "when": rec["when"],
                   "supports": [1 << t["k"] for t in hit["terms"]]}
            out.update(hit)
            out.update(extra)
            with open(path, "w") as f:
                json.dump(out, f, indent=1)
            rec["hit_file"] = path
        with open(log, "a") as f:
            f.write(json.dumps(rec, sort_keys=True) + "\n")
        if vecs and (best[0] is None or err < best[0]):
            best = (err, seed, vecs)
            np.savez(os.path.join(a.out, "best", f"{name}_rank{a.rank}_{a.tag}_w{a.worker}.npz"),
                     residual=err, seed=seed, *vecs)
        flag = (" HIT VERIFIED" if exact else (" HIT BUT REFIT FAILED" if exact is False else ""))
        print(f"{name} rank {a.rank} {a.strategy} seed {seed}: residual {err:.4e} "
              f"in {wall:.0f}s{flag}" + (f" {extra}" if extra else ""), flush=True)
        if exact:
            print(f"WIT_HIT {path}", flush=True)
            return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
