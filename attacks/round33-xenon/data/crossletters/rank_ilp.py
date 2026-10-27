"""Minimum number of letters spanning |H>^n, by integer programming.

Given a finite letter set L of stabilizer states (Gaussian-integer vectors,
entries in {0, +-1, +-i}) and the target |H>^n = E_n + w O_n with w = e^{i
pi/4}, the Galois automorphism of Q(i, sqrt 2) over Q(i) sends w to -w and
fixes every letter, so span(L) contains |H>^n iff it contains both E_n and
O_n (E_n = (t + sigma t)/2, O_n = (t - sigma t)/(2w)). The ILP therefore
asks for a common support z in {0,1}^L and two complex coefficient vectors
(split into real and imaginary parts, each bounded by M z_j) with

    sum_j (a_j + i b_j) v_j = E_n,    sum_j (a'_j + i b'_j) v_j = O_n,

minimizing sum_j z_j. The equalities are imposed on a maximal set of
linearly independent coordinate rows of [L | E_n | O_n] (QR with column
pivoting on the transpose), which is equivalent to imposing them on every
coordinate. HiGHS (scipy.optimize.milp) solves it; status "optimal" is a
proof of minimality over L for the given M, and the dual bound is reported
when the time limit is hit. Every decomposition found is re-fitted in exact
arithmetic (verify_challenge/fit_coeffs.fit) before it is reported.

Usage (from the repository root):

    uv run --extra challenge python experiments/crossletters/rank_ilp.py \
        --case 8 --set dict [--set sym --set products] [--time-limit 600]
    uv run --extra challenge python experiments/crossletters/rank_ilp.py \
        --case 8 --letters results/letters_<tag>.npz
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

import numpy as np
import scipy.linalg
import scipy.sparse as sps
from scipy.optimize import Bounds, LinearConstraint, milp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "verify_challenge"))
sys.path.insert(0, HERE)

from to_witness import term_from_vector, NotStabilizer  # noqa: E402
from fit_coeffs import fit  # noqa: E402
from census import galois_split, h_target, proj_key, weight  # noqa: E402

RESULTS = os.path.join(HERE, "results")


def term_to_vector(term, n):
    """Unnormalized Gaussian-integer rebuild of a qubit witness term."""
    k = int(term["k"])
    x0 = np.array(term["x0"], dtype=np.int64)
    W = np.array(term.get("W", []), dtype=np.int64).reshape(k, n)
    Q = np.array(term.get("Q", [[0] * k for _ in range(k)]), dtype=np.int64).reshape(k, k)
    ell = np.array(term.get("l", [0] * k), dtype=np.int64)
    v = np.zeros(1 << n, dtype=complex)
    weights = 1 << (n - 1 - np.arange(n))
    for y in range(1 << k):
        yb = np.array([(y >> i) & 1 for i in range(k)], dtype=np.int64)
        x = (x0 + yb @ W) % 2
        q = int(yb @ Q @ yb)  # Q is strictly upper triangular
        lin = int(ell @ yb)
        v[int(x @ weights)] = (1j) ** (lin % 4) * (-1) ** (q % 2)
    return v


def load_census_letters(case, which):
    """Letters from results/census_<case>.json: 'dict', 'sym' (all exactly
    invariant), 'products', or 'cross' (dictionary cross letters only)."""
    path = os.path.join(RESULTS, f"census_{case}.json")
    with open(path) as f:
        d = json.load(f)
    n = d["n"]
    sel = {
        "dict": lambda s: s["in_dict"],
        "sym": lambda s: s["exact"],
        "products": lambda s: s["in_dict"] and s["product"],
        "cross": lambda s: s["in_dict"] and not s["product"],
        "symproducts": lambda s: s["exact"] and s["product"],
    }[which]
    recs = [s for s in d["states"] if sel(s)]
    V = np.array([term_to_vector(s["term"], n) for s in recs])
    names = [s.get("product_name", f"k{s['k']}:{s['x0']}:" + ",".join(map(str, s['term']['l'])))
             for s in recs]
    return n, V, names


def independent_columns(X, tol=1e-9):
    """Indices of a maximal linearly independent set of columns of X, so that
    a linear relation among the rows of X holds iff it holds on these
    columns."""
    _, R, piv = scipy.linalg.qr(X, pivoting=True, mode="economic")
    diag = np.abs(np.diag(R))
    r = int(np.sum(diag > tol * diag[0]))
    return np.sort(piv[:r])


def min_rank(V, targets, M=16.0, time_limit=600.0, disp=False, forbid=None):
    """ILP: minimum number of rows of V whose span contains every target.

    V: (N, D) complex, targets: list of (D,) complex. Returns a dict with the
    status, the support, the coefficients, the objective and the dual bound.
    """
    N, D = V.shape
    S = len(targets)
    X = np.vstack([V] + [t[None, :] for t in targets])
    rows = independent_columns(X)
    Vr = V[:, rows]
    Tr = [t[rows] for t in targets]
    R = len(rows)
    nvar = 2 * S * N + N

    def a_idx(s):
        return np.arange(N) + (2 * s) * N

    def b_idx(s):
        return np.arange(N) + (2 * s + 1) * N

    z_idx = np.arange(N) + 2 * S * N

    eq_blocks, eq_rhs = [], []
    for s in range(S):
        Re, Im = Vr.real.T, Vr.imag.T  # (R, N)
        # Re part: a Re - b Im ; Im part: a Im + b Re
        top = sps.hstack([sps.csr_matrix((R, 2 * s * N)), sps.csr_matrix(Re),
                          sps.csr_matrix(-Im), sps.csr_matrix((R, nvar - 2 * (s + 1) * N))])
        bot = sps.hstack([sps.csr_matrix((R, 2 * s * N)), sps.csr_matrix(Im),
                          sps.csr_matrix(Re), sps.csr_matrix((R, nvar - 2 * (s + 1) * N))])
        eq_blocks += [top, bot]
        eq_rhs += [Tr[s].real, Tr[s].imag]
    A_eq = sps.vstack(eq_blocks).tocsr()
    b_eq = np.concatenate(eq_rhs)

    ineq = []
    for s in range(S):
        for idx in (a_idx(s), b_idx(s)):
            for sign in (1.0, -1.0):
                rows_i = np.arange(N)
                data = np.concatenate([sign * np.ones(N), -M * np.ones(N)])
                cols = np.concatenate([idx, z_idx])
                ineq.append(sps.csr_matrix((data, (np.concatenate([rows_i, rows_i]), cols)),
                                           shape=(N, nvar)))
    A_in = sps.vstack(ineq).tocsr()

    c = np.zeros(nvar)
    c[z_idx] = 1.0
    lb = np.full(nvar, -M)
    ub = np.full(nvar, M)
    lb[z_idx] = 0.0
    ub[z_idx] = 1.0
    if forbid is not None:
        ub[z_idx[forbid]] = 0.0
    integrality = np.zeros(nvar)
    integrality[z_idx] = 1
    cons = [LinearConstraint(A_eq, b_eq, b_eq), LinearConstraint(A_in, -np.inf, 0.0)]
    t0 = time.time()
    res = milp(c, constraints=cons, integrality=integrality, bounds=Bounds(lb, ub),
               options={"disp": disp, "time_limit": time_limit, "mip_rel_gap": 0.0})
    wall = time.time() - t0
    out = {"status": int(res.status), "message": res.message, "wall_s": round(wall, 1),
           "rows": int(R), "n_letters": int(N), "M": M}
    if res.x is not None:
        z = res.x[z_idx]
        supp = [int(j) for j in np.flatnonzero(z > 0.5)]
        coefs = [[complex(res.x[a_idx(s)[j]], res.x[b_idx(s)[j]]) for j in supp] for s in range(S)]
        # Independent numeric check on the full coordinates, so that a
        # misbuilt constraint matrix cannot pass unnoticed.
        A = V[supp].T
        resid = 0.0
        for t in targets:
            cc, *_ = np.linalg.lstsq(A, t, rcond=None)
            resid = max(resid, float(np.linalg.norm(A @ cc - t)))
        out.update({"rank": len(supp), "support": supp, "coefs": coefs,
                    "max_abs_coef": max((abs(cc) for cs in coefs for cc in cs), default=0.0),
                    "objective": float(res.fun), "residual": resid})
        if resid > 1e-6:
            raise AssertionError(f"ILP support does not span the targets: residual {resid}")
    out["dual_bound"] = float(getattr(res, "mip_dual_bound", np.nan)) if res.x is not None else None
    out["proved"] = (res.status == 0)
    return out


# The repository's qubit_H orbit state is cos(pi/8)|0> + sin(pi/8)|1>, the
# Hadamard eigenstate, while the dictionaries are built around the T-form
# (|0> + w|1>)/sqrt 2. Both are H-type and C = S H maps the second to
# e^{i pi/8} times the first, so a decomposition of the T-form target becomes
# a decomposition of the repository target by applying C to every qubit of
# every letter. C is Clifford, so the letters stay stabilizer states.
FRAME_C = np.array([[1, 1], [1j, -1j]]) / np.sqrt(2)


def apply_local(v, C, n):
    """(C (x) ... (x) C) v for a 2x2 matrix C, qubit 0 the most significant."""
    t = np.asarray(v, dtype=complex).reshape((2,) * n)
    for j in range(n):
        t = np.moveaxis(np.tensordot(C, t, axes=([1], [j])), 0, j)
    return t.reshape(-1)


def to_repo_frame(v, n):
    return apply_local(v, FRAME_C, n)


def exact_check(vectors, n, orbit="qubit_H"):
    """Exact witness (terms + coefficient strings) for the repository's
    |H>^n from T-frame letter vectors, or None if the terms do not span the
    target exactly."""
    terms = []
    for v in vectors:
        try:
            terms.append(term_from_vector(to_repo_frame(v, n), 2, n))
        except NotStabilizer as exc:
            raise AssertionError(f"letter is not a stabilizer state: {exc}")
    coeffs = fit(orbit, n, terms)
    if coeffs is None:
        return None
    return {"terms": terms, "coeffs": [str(c) for c in coeffs]}


def report_set(case, n, V, names, tag, M, time_limit, exact=True, targets=None):
    E, O = galois_split(n)
    results = {"case": case, "n": n, "set": tag, "n_letters": int(V.shape[0])}
    jobs = {"H": [E, O], "E": [E], "O": [O]} if targets is None else targets
    for label, tg in jobs.items():
        print(f"[{tag}] n={n} |L|={V.shape[0]} target={label}: solving (M={M}) ...", flush=True)
        r = min_rank(V, tg, M=M, time_limit=time_limit)
        r["letters"] = [names[j] for j in r.get("support", [])]
        status = "optimal (proved)" if r["proved"] else f"{r['message']} (dual bound {r['dual_bound']})"
        print(f"[{tag}] target={label}: rank {r.get('rank')} {status}, rows {r['rows']}, "
              f"{r['wall_s']}s, max|coef| {r.get('max_abs_coef', 0):.3f}", flush=True)
        if label == "H" and exact and "support" in r:
            t1 = time.time()
            w = exact_check([V[j] for j in r["support"]], n)
            r["exact"] = w is not None
            r["exact_wall_s"] = round(time.time() - t1, 1)
            if w is not None:
                r["witness"] = w
            print(f"[{tag}] exact re-fit: {'PASS' if w is not None else 'FAIL'} "
                  f"({r['exact_wall_s']}s)", flush=True)
        results[label] = r
    return results


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", required=True)
    ap.add_argument("--set", action="append", default=[],
                    help="census letter set: dict, sym, products, cross, symproducts")
    ap.add_argument("--letters", help="npz with arrays V (letters) and names")
    ap.add_argument("--M", type=float, default=16.0)
    ap.add_argument("--time-limit", type=float, default=600.0)
    ap.add_argument("--no-exact", action="store_true")
    ap.add_argument("--targets", default="H,E,O")
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv[1:])
    all_results = []
    sets = []
    for which in a.set:
        n, V, names = load_census_letters(a.case, which)
        sets.append((which, n, V, names))
    if a.letters:
        d = np.load(a.letters, allow_pickle=True)
        V = d["V"]
        names = [str(x) for x in d["names"]]
        n = int(round(np.log2(V.shape[1])))
        sets.append((os.path.basename(a.letters), n, V, names))
    for tag, n, V, names in sets:
        E, O = galois_split(n)
        jobs = {}
        for lab in a.targets.split(","):
            jobs[lab] = {"H": [E, O], "E": [E], "O": [O]}[lab]
        res = report_set(a.case, n, V, names, tag, a.M, a.time_limit,
                         exact=not a.no_exact, targets=jobs)
        all_results.append(res)
    out = a.out or os.path.join(RESULTS, f"rank_{a.case}_{'_'.join(t for t, *_ in sets)}.json")
    os.makedirs(RESULTS, exist_ok=True)
    with open(out, "w") as f:
        json.dump(all_results, f, indent=1, default=str)
    print(f"written {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
