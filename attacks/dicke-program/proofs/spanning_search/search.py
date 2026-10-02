#!/usr/bin/env python3
"""Minimum spanning subset search inside a block-profile dictionary.

Numerical steering (floating point) finds candidate subsets; every candidate
that is written to disk has passed an exact modular rank test on the weight
grid, and the certificate files are then checked by the independent verifier
proofs/spanning_vetting/verify_independent.py on all 2^m coordinates.

Method: simultaneous orthogonal matching pursuit (SOMP) of the Dicke targets
against the dictionary, pruning of redundant columns, then a ruin-and-recreate
local search (drop k random columns of the incumbent, regrow by SOMP with a
little Gumbel noise, prune), with periodic restarts from scratch.

Usage:
  search.py --profile 5 5 5 --minutes 20 --seed 1 [--complex] [--target 99]
"""
import argparse
import json
import os
import sys
import time
from math import comb, log2
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from block_atoms import dictionary, codes_to_matrix, targets, row_multiplicities  # noqa: E402

HERE = Path(__file__).resolve().parent
P1, P2 = 2_147_483_647, 1_000_000_007  # primes for the modular rank filter (P2 = 1 mod 4)


# ---------------------------------------------------------------- exact filter

def rank_mod_p(M, p):
    """Rank of an integer matrix modulo the prime p (numpy int64 row reduction;
    p < 2^31 so every product fits in int64)."""
    M = np.array(M, dtype=np.int64) % p
    rows, cols = M.shape
    r = 0
    for c in range(cols):
        nz = np.flatnonzero(M[r:, c])
        if not len(nz):
            continue
        piv = r + int(nz[0])
        if piv != r:
            M[[r, piv]] = M[[piv, r]]
        inv = pow(int(M[r, c]), p - 2, p)
        M[r] = (M[r] * inv) % p
        others = np.flatnonzero(M[:, c])
        others = others[others != r]
        if len(others):
            M[others] = (M[others] - np.outer(M[others, c], M[r])) % p
        r += 1
        if r == rows:
            break
    return r


def exact_spanning_filter(codes_sel, D_int, complex_phases):
    """Return (rank, spans) with rank the rank of the chosen columns and spans
    whether every target column lies in their span, decided over F_p for a
    prime p (p = 1 mod 4 with i -> sqrt(-1) for complex dictionaries).  This is
    a one-sided filter: a true spanning set always passes; a false positive has
    probability about 1/p per run and is excluded by the final independent
    verification on 2^m coordinates."""
    p = P2
    if complex_phases:
        # sqrt(-1) mod p for p = 1e9+7: find a quadratic non-residue g, i = g^((p-1)/4)
        g = 2
        while pow(g, (p - 1) // 2, p) != p - 1:
            g += 1
        iu = pow(g, (p - 1) // 4, p)
        vals = {-1: 0, 0: 1, 1: iu, 2: p - 1, 3: (p - iu) % p}
    else:
        vals = {-1: 0, 0: 1, 2: p - 1}
    A = [[vals[int(c)] for c in row] for row in codes_sel]
    rA = rank_mod_p(A, p)
    AD = [a + [int(d) for d in drow] for a, drow in zip(A, D_int)]
    rAD = rank_mod_p(AD, p)
    return rA, rA == rAD


# ---------------------------------------------------------------- pursuit

def somp(A, D, rng, temperature=0.0, initial=(), max_steps=None):
    """Simultaneous OMP: greedily add the column with the largest normalized
    projection of the current residual.  A is rows x N (weighted), D rows x K."""
    rows, N = A.shape
    chosen = list(initial)
    if chosen:
        Q, _ = np.linalg.qr(A[:, chosen])
    else:
        Q = np.zeros((rows, 0), dtype=A.dtype)
    residual = D - Q @ (Q.conj().T @ D)
    proj = Q.conj().T @ A
    norms = np.sum(np.abs(A) ** 2, axis=0) - np.sum(np.abs(proj) ** 2, axis=0)
    cross = A.conj().T @ residual
    dead = np.zeros(N, dtype=bool)
    dead[chosen] = True
    steps = 0
    limit = max_steps or rows
    while np.linalg.norm(residual) > 1e-7 and steps < limit:
        score = np.sum(np.abs(cross) ** 2, axis=1) / np.maximum(norms, 1e-30)
        score[norms < 1e-9] = -np.inf
        score[dead] = -np.inf
        if temperature:
            score = score + temperature * max(1e-12, float(np.max(score))) * rng.gumbel(size=N)
        j = int(np.argmax(score))
        v = A[:, j] - Q @ (Q.conj().T @ A[:, j])
        v -= Q @ (Q.conj().T @ v)
        nv = np.linalg.norm(v)
        if nv < 1e-8:
            dead[j] = True
            norms[j] = 0
            continue
        q = v / nv
        h = q.conj() @ A
        c = q.conj() @ residual
        cross -= np.outer(h.conj(), c)
        norms -= np.abs(h) ** 2
        residual -= np.outer(q, c)
        chosen.append(j)
        dead[j] = True
        Q = np.column_stack((Q, q))
        steps += 1
    return chosen, float(np.linalg.norm(residual))


def residual_norm(A, D, chosen):
    if not chosen:
        return float(np.linalg.norm(D))
    Q, _ = np.linalg.qr(A[:, chosen])
    return float(np.linalg.norm(D - Q @ (Q.conj().T @ D)))


def prune(A, D, chosen, rng, tol=1e-7):
    chosen = list(chosen)
    for j in rng.permutation(chosen):
        keep = [k for k in chosen if k != j]
        if residual_norm(A, D, keep) < tol:
            chosen = keep
    return chosen


def independent_subset(A, chosen):
    """Drop columns that are numerically dependent on earlier ones."""
    out = []
    for j in chosen:
        if not out:
            out.append(j)
            continue
        Q, _ = np.linalg.qr(A[:, out])
        v = A[:, j] - Q @ (Q.conj().T @ A[:, j])
        if np.linalg.norm(v) > 1e-7:
            out.append(j)
    return out


# ---------------------------------------------------------------- driver

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", type=int, nargs="+", required=True)
    ap.add_argument("--minutes", type=float, default=10.0)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--complex", action="store_true")
    ap.add_argument("--target", type=int, default=0, help="stop when a set of this size passes")
    ap.add_argument("--initial", type=Path, help="candidate JSON to start from")
    ap.add_argument("--restart-every", type=int, default=400, help="ruin-and-recreate rounds per restart")
    ap.add_argument("--tag", default="")
    ap.add_argument("--outdir", type=Path, default=HERE / "candidates")
    args = ap.parse_args()
    profile = args.profile
    m = sum(profile)
    rng = np.random.default_rng(args.seed)
    t0 = time.time()
    codes, terms, rows = dictionary(profile, complex_phases=args.complex)
    A0 = codes_to_matrix(codes, real=not args.complex)
    D0 = targets(profile, rows)
    D_int = D0.astype(np.int64)
    mult = row_multiplicities(profile, rows)
    N = A0.shape[1]
    print(json.dumps(dict(profile=profile, m=m, rows=len(rows), dictionary=N,
                          complex=args.complex, build_seconds=round(time.time() - t0, 2))), flush=True)
    args.outdir.mkdir(exist_ok=True)

    def weighted(kind):
        if kind == 0:
            w = np.ones(len(rows))
        elif kind == 1:
            w = np.sqrt(mult.astype(float))
        else:
            w = np.exp(rng.normal(0, 0.5, len(rows)))
        return A0 * w[:, None], D0 * w[:, None]

    best = None  # (size, chosen)
    incumbent = []
    if args.initial:
        from block_atoms import term_vector_from_json
        key = {c.tobytes(): j for j, c in enumerate(codes.T)}
        init = json.loads(args.initial.read_text())
        for term in init["terms"]:
            v = term_vector_from_json(profile, term, rows)
            canon = v.copy()
            idx = np.flatnonzero(v >= 0)
            canon[idx] = (v[idx] - v[idx[0]]) % 4
            # dictionary stores the raw phase, so match by canonical form
            hit = None
            for cand in (v, canon):
                hit = key.get(cand.tobytes())
                if hit is not None:
                    break
            if hit is None:
                # fall back: linear scan by canonical ray equality
                for j in range(N):
                    cj = codes[:, j]
                    if np.array_equal(cj >= 0, v >= 0):
                        cc = cj.copy()
                        cc[idx] = (cj[idx] - cj[idx[0]]) % 4
                        if np.array_equal(cc, canon):
                            hit = j
                            break
            assert hit is not None, "initial term not in dictionary"
            incumbent.append(hit)
        incumbent = list(dict.fromkeys(incumbent))
        print(json.dumps(dict(initial_size=len(incumbent))), flush=True)

    def record(chosen, how):
        nonlocal best
        rank, spans = exact_spanning_filter(codes[:, chosen], D_int, args.complex)
        if not spans or rank != len(chosen):
            print(json.dumps(dict(warning="numerical candidate failed exact filter", size=len(chosen), rank=rank, spans=spans)), flush=True)
            return False
        if best is None or len(chosen) < best[0]:
            best = (len(chosen), list(chosen))
            obj = dict(n=m, profile=profile, terms=[terms[j] for j in chosen],
                       provenance=dict(method="SOMP + ruin-and-recreate (proofs/spanning_search/search.py); exact modular filter passed; requires verify_independent.py",
                                       seed=args.seed, complex=args.complex, dictionary_size=N, how=how,
                                       elapsed=round(time.time() - t0, 1)))
            suffix = ("_complex" if args.complex else "_real") + (("_" + args.tag) if args.tag else "")
            path = args.outdir / f"candidate_m{m}_r{len(chosen)}{suffix}.json"
            path.write_text(json.dumps(obj, indent=1) + "\n")
            print(json.dumps(dict(size=len(chosen), ratio=round(log2(len(chosen)) / m, 5), elapsed=round(time.time() - t0, 1),
                                  how=how, file=str(path))), flush=True)
        return True

    deadline = t0 + 60 * args.minutes
    rounds = 0
    while time.time() < deadline:
        A, D = weighted(rounds % 3)
        if not incumbent or (rounds % args.restart_every == args.restart_every - 1):
            temp = 0.0 if rounds == 0 else 0.05 + 0.3 * rng.random()
            chosen, res = somp(A, D, rng, temperature=temp)
            if res > 1e-6 or residual_norm(A, D, chosen) > 1e-6:
                rounds += 1
                continue
            chosen = prune(A, D, chosen, rng)
            if record(chosen, "restart") or best is None:
                pass
            if not incumbent or len(chosen) <= len(incumbent):
                incumbent = chosen
        else:
            k = int(rng.integers(1, min(8, len(incumbent)) + 1))
            drop = set(rng.choice(incumbent, k, replace=False).tolist())
            keep = [j for j in incumbent if j not in drop]
            keep = independent_subset(A, keep)
            temp = 0.0 if rng.random() < 0.3 else 0.02 + 0.2 * rng.random()
            chosen, res = somp(A, D, rng, temperature=temp, initial=keep)
            if res > 1e-6 or residual_norm(A, D, chosen) > 1e-6:
                rounds += 1
                continue
            chosen = prune(A, D, chosen, rng)
            if len(chosen) < len(incumbent):
                if record(chosen, "ruin-recreate k=%d" % k):
                    incumbent = chosen
            elif len(chosen) == len(incumbent) or rng.random() < 0.03:
                # plateau moves keep the walk going
                rank, spans = exact_spanning_filter(codes[:, chosen], D_int, args.complex) if len(chosen) <= len(incumbent) else (0, False)
                if spans and rank == len(chosen):
                    incumbent = chosen
        rounds += 1
        if args.target and best and best[0] <= args.target:
            break
        if rounds % 100 == 0:
            print(json.dumps(dict(rounds=rounds, incumbent=len(incumbent), best=best[0] if best else None,
                                  elapsed=round(time.time() - t0, 1))), flush=True)
    print(json.dumps(dict(finished=True, rounds=rounds, best=best[0] if best else None,
                          ratio=round(log2(best[0]) / m, 5) if best else None, elapsed=round(time.time() - t0, 1))), flush=True)


if __name__ == "__main__":
    main()
