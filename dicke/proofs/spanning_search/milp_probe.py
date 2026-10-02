#!/usr/bin/env python3
"""MILP probe for the minimum spanning subset of a small block dictionary.

Variables: y_j in {0,1} per dictionary column, c_{k,j} continuous per target
k and column j with |c_{k,j}| <= M y_j, and sum_j c_{k,j} A[:, j] = D[:, k].
Minimize sum_j y_j.  Solved with HiGHS through scipy.optimize.milp.

The big-M bound restricts the coefficient magnitudes, so the optimum is the
minimum over spanning subsets admitting coefficients bounded by M; it is an
exact value of the template minimum only under that restriction.  Known
certificates have coefficients of magnitude at most 1 (Notes 2b, 2c), and the
probe reports the largest coefficient magnitude actually used.

Usage: milp_probe.py --profile 5 2 [--complex] [--bigm 8] [--time 600]
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import LinearConstraint, Bounds, milp
from scipy.sparse import coo_matrix

sys.path.insert(0, str(Path(__file__).resolve().parent))
from block_atoms import dictionary, codes_to_matrix, targets  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", type=int, nargs="+", required=True)
    ap.add_argument("--complex", action="store_true")
    ap.add_argument("--bigm", type=float, default=8.0)
    ap.add_argument("--time", type=float, default=600.0)
    ap.add_argument("--upper", type=int, default=0, help="known upper bound (adds the cut sum y <= upper)")
    args = ap.parse_args()
    profile = args.profile
    m = sum(profile)
    codes, terms, rows = dictionary(profile, complex_phases=args.complex)
    A = codes_to_matrix(codes, real=not args.complex)
    D = targets(profile, rows)
    if args.complex:
        # realify: unknowns c = cR + i cI, equations split into real and imaginary parts
        A = np.concatenate([np.concatenate([A.real, -A.imag], axis=1), np.concatenate([A.imag, A.real], axis=1)], axis=0)
        D = np.concatenate([D, np.zeros_like(D)], axis=0)
        ncoef_per_col = 2
    else:
        ncoef_per_col = 1
    R, N = codes.shape[0], codes.shape[1]
    K = D.shape[1]
    Ncol = A.shape[1]  # N or 2N
    # variable layout: y_0..y_{N-1}, then c[k][col] for k in range(K), col in range(Ncol)
    nvar = N + K * Ncol
    t0 = time.time()
    rows_, cols_, vals_ = [], [], []
    rhs_lo, rhs_hi = [], []
    eq = 0
    # equality constraints A c_k = D_k
    for k in range(K):
        for i in range(A.shape[0]):
            nz = np.flatnonzero(A[i])
            for col in nz:
                rows_.append(eq)
                cols_.append(N + k * Ncol + col)
                vals_.append(A[i, col])
            rhs_lo.append(D[i, k])
            rhs_hi.append(D[i, k])
            eq += 1
    # big-M: c_{k,col} - M y_j <= 0 and -c_{k,col} - M y_j <= 0, j = col mod N
    for k in range(K):
        for col in range(Ncol):
            j = col % N
            for sgn in (1, -1):
                rows_ += [eq, eq]
                cols_ += [N + k * Ncol + col, j]
                vals_ += [sgn, -args.bigm]
                rhs_lo.append(-np.inf)
                rhs_hi.append(0.0)
                eq += 1
    if args.upper:
        for j in range(N):
            rows_.append(eq)
            cols_.append(j)
            vals_.append(1.0)
        rhs_lo.append(-np.inf)
        rhs_hi.append(float(args.upper))
        eq += 1
    Acon = coo_matrix((vals_, (rows_, cols_)), shape=(eq, nvar)).tocsr()
    c = np.zeros(nvar)
    c[:N] = 1.0
    integrality = np.zeros(nvar)
    integrality[:N] = 1
    lb = np.concatenate([np.zeros(N), -args.bigm * np.ones(K * Ncol)])
    ub = np.concatenate([np.ones(N), args.bigm * np.ones(K * Ncol)])
    print(json.dumps(dict(profile=profile, m=m, dictionary=N, rows=R, constraints=eq, variables=nvar,
                          bigm=args.bigm, build_seconds=round(time.time() - t0, 1))), flush=True)
    res = milp(c, constraints=LinearConstraint(Acon, rhs_lo, rhs_hi), integrality=integrality,
               bounds=Bounds(lb, ub), options=dict(time_limit=args.time, disp=False, mip_rel_gap=0.0))
    out = dict(status=int(res.status), message=res.message, seconds=round(time.time() - t0, 1))
    if res.x is not None:
        y = res.x[:N]
        chosen = [int(j) for j in np.flatnonzero(y > 0.5)]
        coefs = res.x[N:].reshape(K, Ncol)
        out.update(size=len(chosen), objective=float(res.fun), max_coefficient=float(np.max(np.abs(coefs))),
                   lower_bound=float(getattr(res, "mip_dual_bound", np.nan)), gap=float(getattr(res, "mip_gap", np.nan)))
        out["modes_of_chosen"] = ["".join("F" if md == "free" else "T" for md in terms[j]["modes"]) for j in chosen]
    print(json.dumps(out), flush=True)


if __name__ == "__main__":
    main()
