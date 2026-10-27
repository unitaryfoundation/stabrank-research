"""Remaining sub-cases of the 10-word search for u^{(x)6} (necessary-condition
filters, exact at the second level).

A 10-word solution S has column multiplicities <= 4.  Let p be a most
frequent letter in column 1 (n_p in {2, 3, 4}; n_p = 2 only if every column
has multiplicities <= 2).

  n_p = 4: killing p leaves the Vandermonde set V (six distinct tails).
           The remainder is A = sum_t alpha_t d_t^{(x)5} with all alpha_t
           != 0 (alpha_t = c_t (1 - g(d_l)/f_p(d_l)), and g(d)/f_p(d) = 1
           would need slope w).  rank(A) <= 4 needs, for the most frequent
           first letter q of its four words, rank(f_q(A)) <= 3 (exact test).
  n_p = 3, coincident tails: V with t0 lifted twice gives the pencil
           A(lambda) = sum_{t != t0} alpha_t t - lambda t0; rank <= 3 needs
           some q with rank(f_q(A(lambda))) <= 2 for some lambda, which the
           pencil test decides (f_q(t0) is a word or zero).
  n_p = 3, distinct tails: search_w6_10.py (box).
  n_p = 2: all columns <= 2; killing p leaves an 8-word 5-qubit spanning
           set with columns <= 2 -- see README (not searched).

A filter pass is only a necessary condition; the script reports how many
assignments survive and runs the full search on survivors where possible.
"""

from __future__ import annotations

import itertools
import json
import os
import sys
import time

import numpy as np

import extend_search as X
import hword as H
import pencil as P
import rank3 as R

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
VAND5 = ("+++++", "-----", "00000", "11111", "iiiii", "jjjjj")
LET = H.LETTERS


def remainder_coefs(p: str, assign: tuple[int, ...], skip: int | None = None) -> np.ndarray:
    """alpha_t for A = sum_t alpha_t t (t in VAND5); alpha_{skip} = 0."""
    c, _ = H.exact_coefs(VAND5, H.u_power(5))
    f = X.kill_functional(p)
    g = np.array([0.0, 1.0]) if p == "1" else np.array([1.0, 0.0])
    others = [l for l in LET if l != p]
    alpha = np.zeros(6, dtype=complex)
    j = 0
    for i in range(6):
        if i == skip:
            continue
        l = others[assign[j]]
        j += 1
        alpha[i] = c[i] * (1 - (g @ X.RAYV[l]) / (f @ X.RAYV[l]))
    return alpha


def vec(alpha: np.ndarray) -> np.ndarray:
    return sum(a * H.word_vector(t) for a, t in zip(alpha, VAND5))


def case_mult4(verbose: bool = True) -> dict:
    t0 = time.time()
    survivors = []
    tested = 0
    for p in "0+-":
        for assign in itertools.product(range(5), repeat=6):
            if max(assign.count(a) for a in range(5)) > 4:
                continue
            alpha = remainder_coefs(p, assign)
            assert np.min(np.abs(alpha)) > 1e-9
            A = vec(alpha)
            tested += 1
            ok = False
            for q in LET:
                fA = X.apply_qubit0(X.kill_functional(q), A)
                if R.expand_rank_le3(fA) is not None:
                    ok = True
                    break
            if ok:
                survivors.append((p, assign))
        if verbose:
            print(f"  mult-4 case p={p}: {tested} tested, {len(survivors)} survivors so far, {time.time()-t0:.0f}s", flush=True)
    return {"tested": tested, "survivors": [[p, list(a)] for p, a in survivors], "wall": time.time() - t0}


def case_mult3_coincident(verbose: bool = True) -> dict:
    t0 = time.time()
    survivors = []
    tested = 0
    for p in "0+-":
        for i0 in range(6):
            t0w = VAND5[i0]
            for assign in itertools.product(range(5), repeat=5):
                alpha = remainder_coefs(p, assign, skip=i0)
                A0 = vec(alpha)
                tested += 1
                ok = False
                for q in LET:
                    fq = X.kill_functional(q)
                    fA0 = X.apply_qubit0(fq, A0)
                    ft = fq @ X.RAYV[t0w[0]]
                    if abs(ft) < 1e-12:
                        if X.expand_rank_le2(fA0) is not None:
                            ok = True
                            break
                    else:
                        # f_q(A0 - lam t0) = fA0 - lam ft t0tail
                        if P.pencil_rank_le2(fA0 / ft, t0w[1:]) is not None:
                            ok = True
                            break
                if ok:
                    survivors.append((p, i0, assign))
        if verbose:
            print(f"  mult-3 coincident case p={p}: {tested} tested, {len(survivors)} survivors so far, {time.time()-t0:.0f}s", flush=True)
    return {"tested": tested, "survivors": [[p, i0, list(a)] for p, i0, a in survivors], "wall": time.time() - t0}


def case_mult3_coincident_filter2(verbose: bool = True) -> dict:
    """Second, lambda-free filter on the survivors of case_mult3_coincident:
    killing the letter q0 of t0 in position 1 gives f_{q0}(A(lambda)) =
    f_{q0}(A0) for every lambda, which must have word rank <= 3 (<= 2 if one
    of the three words starts with q0)."""
    t0 = time.time()
    prev = json.load(open(os.path.join(RES, "w6_10word_rest_mult3c.json")))["mult3_coincident"]["survivors"]
    survivors = []
    for p, i0, assign in prev:
        t0w = VAND5[i0]
        alpha = remainder_coefs(p, tuple(assign), skip=i0)
        A0 = vec(alpha)
        fA0 = X.apply_qubit0(X.kill_functional(t0w[0]), A0)
        if R.expand_rank_le3(fA0) is not None:
            survivors.append([p, i0, assign])
    if verbose:
        print(f"  mult-3 coincident filter 2: {len(prev)} tested, {len(survivors)} survivors, {time.time()-t0:.0f}s", flush=True)
    return {"tested": len(prev), "survivors": survivors, "wall": time.time() - t0}


def case_mult3_coincident_exact(verbose: bool = True) -> dict:
    """Exact pencil rank <= 3 decision on the survivors of filter 2."""
    import pencil3

    t0 = time.time()
    prev = json.load(open(os.path.join(RES, "w6_10word_rest_mult3c2.json")))["mult3_coincident_filter2"]["survivors"]
    found = []
    undecided = []
    for p, i0, assign in prev:
        t0w = VAND5[i0]
        alpha = remainder_coefs(p, tuple(assign), skip=i0)
        A0 = vec(alpha)
        st, lam = pencil3.pencil_rank_le3(A0, t0w)
        if st == "yes":
            found.append([p, i0, assign, [lam.real, lam.imag]])
            print("  FOUND 10-word candidate:", p, i0, assign, lam, flush=True)
        elif st == "undecided":
            undecided.append([p, i0, assign])
    if verbose:
        print(f"  mult-3 coincident exact: {len(prev)} tested, {len(found)} solutions, {len(undecided)} undecided, {time.time()-t0:.0f}s", flush=True)
    return {"tested": len(prev), "found": found, "undecided": undecided, "wall": time.time() - t0}


def case_mult4_filter2(verbose: bool = True) -> dict:
    """Second necessary filter for the multiplicity-4 case.  With four words
    and A = sum of six nonzero pure powers, no first letter has multiplicity
    4 (f_q(A) != 0).  Let q be a most frequent first letter (m in {1,2,3});
    after killing q at most 4 - m words remain, and among those some letter
    q' (possibly none remain) can be killed leaving <= 2 words.  Hence
    exists q, q' with rank(f_{q'} f_q A) <= 2 (q' = q allowed, i.e. two
    kills of the same letter in positions 1 and 2; A is symmetric so the
    positions do not matter)."""
    t0 = time.time()
    prev = json.load(open(os.path.join(RES, "w6_10word_rest_mult4.json")))["mult4"]["survivors"]
    survivors = []
    for p, assign in prev:
        A = vec(remainder_coefs(p, tuple(assign)))
        ok = False
        for q in LET:
            fA = X.apply_qubit0(X.kill_functional(q), A)
            for qp in LET:
                ffA = X.apply_qubit0(X.kill_functional(qp), fA)
                if X.expand_rank_le2(ffA) is not None:
                    ok = True
                    break
            if ok:
                break
        if ok:
            survivors.append([p, assign])
    if verbose:
        print(f"  mult-4 filter 2: {len(prev)} tested, {len(survivors)} survivors, {time.time()-t0:.0f}s", flush=True)
    return {"tested": len(prev), "survivors": survivors, "wall": time.time() - t0}


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "both"
    out = {}
    if which == "mult4b":
        out["mult4_filter2"] = case_mult4_filter2()
    if which == "mult3c2":
        out["mult3_coincident_filter2"] = case_mult3_coincident_filter2()
    if which == "mult3c3":
        out["mult3_coincident_exact"] = case_mult3_coincident_exact()
    if which in ("both", "mult4"):
        out["mult4"] = case_mult4()
        print("mult-4 case:", out["mult4"]["tested"], "tested,", len(out["mult4"]["survivors"]), "survivors", flush=True)
    if which in ("both", "mult3c"):
        out["mult3_coincident"] = case_mult3_coincident()
        print("mult-3 coincident case:", out["mult3_coincident"]["tested"], "tested,", len(out["mult3_coincident"]["survivors"]), "survivors", flush=True)
    os.makedirs(RES, exist_ok=True)
    json.dump(out, open(os.path.join(RES, f"w6_10word_rest_{which}.json"), "w"), indent=1)
