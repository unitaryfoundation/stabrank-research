"""Symmetric-relaxation filter for the multiplicity-4 sub-case of the
10-word search.

The forced remainder A = sum_t alpha_t d_t^{(x)5} is a symmetric tensor.
The linear map Phi(v_1 (x) ... (x) v_5) = prod_j (v_j[0] x + v_j[1] y) sends
a word to a fully split binary quintic (roots among the six stabilizer
slopes; 252 distinct ones up to scale) and A to
F = sum_t alpha_t (x + m_t y)^5 (with d_1 = b giving y^5).  Any 4-word
expansion of A maps to a 4-term expansion of F, so

    split-rank(F) <= word-rank(A),

and split-rank(F) >= 5 excludes the candidate.  split-rank is computed
exactly by a small min-support MILP (252 columns, 12 real equalities).

Usage: python sym_filter.py [nproc]
"""

from __future__ import annotations

import itertools
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np
import scipy.sparse as sp

import hword as H
import search_w6_10_rest as W

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
DEG = 5


def linear_form(letter: str) -> np.ndarray:
    """coefficients [x, y] of the linear form of ray d_letter."""
    d = H.RAY[letter]
    return np.array([d[0], d[1]], dtype=complex)


def poly_mul(p: np.ndarray, q: np.ndarray) -> np.ndarray:
    return np.convolve(p, q)


def split_quintics() -> tuple[list[tuple[str, ...]], np.ndarray]:
    cols = []
    labels = []
    for ms in itertools.combinations_with_replacement(H.LETTERS, DEG):
        p = np.array([1.0 + 0j])
        for c in ms:
            p = poly_mul(p, linear_form(c))
        labels.append(ms)
        cols.append(p)
    return labels, np.stack(cols, axis=1)


LABELS, QMAT = split_quintics()


def target_poly(alpha: np.ndarray) -> np.ndarray:
    F = np.zeros(DEG + 1, dtype=complex)
    for a, t in zip(alpha, W.VAND5):
        p = np.array([1.0 + 0j])
        for _ in range(DEG):
            p = poly_mul(p, linear_form(t[0]))
        F += a * p
    return F


def split_rank(F: np.ndarray, M: float = 64.0) -> tuple[int, list[tuple[str, ...]]]:
    r = H.solve_min_support(sp.csc_matrix(QMAT), [F], M=M, threads=1, verbose=False)
    assert r.status == "Optimal", r.status
    assert r.max_abs_coef < M - 1e-6
    return len(r.support), [LABELS[i] for i in r.support]


def job(args: tuple[str, list[int]]) -> tuple[str, list[int], int]:
    p, assign = args
    alpha = W.remainder_coefs(p, tuple(assign))
    rk, _ = split_rank(target_poly(alpha))
    return p, assign, rk


def main() -> None:
    nproc = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    # sanity: Phi is consistent with the word picture
    A = W.vec(W.remainder_coefs("0", (0, 1, 2, 3, 4, 0)))
    F = target_poly(W.remainder_coefs("0", (0, 1, 2, 3, 4, 0)))
    # coefficient of x^{5-i} y^i equals sum over |x|=i of A_x
    for i in range(DEG + 1):
        s = sum(A[x] for x in range(2**DEG) if bin(x).count("1") == i)
        assert abs(s - F[i]) < 1e-9, (i, s, F[i])
    prev = json.load(open(os.path.join(RES, "w6_10word_rest_mult4.json")))["mult4"]["survivors"]
    print(f"{len(prev)} candidates, {nproc} processes", flush=True)
    t0 = time.time()
    hist: dict[int, int] = {}
    survivors = []
    with mp.Pool(nproc) as pool:
        for i, (p, assign, rk) in enumerate(pool.imap_unordered(job, [(p, a) for p, a in prev], chunksize=8)):
            hist[rk] = hist.get(rk, 0) + 1
            if rk <= 4:
                survivors.append([p, assign, rk])
            if i % 500 == 0:
                print(f"  {i}/{len(prev)} done, split-rank histogram {dict(sorted(hist.items()))}, {time.time()-t0:.0f}s", flush=True)
    print(f"split-rank histogram {dict(sorted(hist.items()))}; {len(survivors)} candidates with split-rank <= 4; {time.time()-t0:.0f}s", flush=True)
    json.dump({"histogram": hist, "survivors": survivors, "wall": time.time() - t0},
              open(os.path.join(RES, "w6_10word_rest_mult4_sym.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
