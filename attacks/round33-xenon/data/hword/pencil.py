"""Pencil version of the rank <= 2 decision, and case (iii) of the 9-word
search for u^{(x)6}.

Case (iii): a 9-word solution S whose column 1 has a doubled letter p and
in which two words differ only in position 1 (same tail t0).  Killing p
then leaves the Vandermonde set V with t0 lifted twice; the two lifts
combine to e (x) t0 with e in C^2 constrained only by f_p(e) = c_{t0}, i.e.
e = c_{t0} u + lambda d_p.  The forced remainder is d_p (x) (A0 - lambda t0)
and S exists iff rank(A0 - lambda t0) <= 2 for some lambda.

pencil_rank_le2 decides that exactly: either both remainder words share a
first letter (then lambda is forced unless the letter is t0's, in which case
we recurse on tails), or killing the first letter of one of them leaves a
vector of the pencil that must be a single word, which pins lambda through
the (finitely many) 2-word expansions containing the tail of t0.
"""

from __future__ import annotations

import itertools
import json
import os
import time

import numpy as np

import extend_search as X
import hword as H
import latin_search as L
import rank3 as R

LET = H.LETTERS
RAYV = X.RAYV
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
VAND5 = ("+++++", "-----", "00000", "11111", "iiiii", "jjjjj")


def pencil_rank_le2(A0: np.ndarray, t0: str, tol: float = 1e-8):
    """Return (lambda, expansion) with rank(A0 - lambda * t0) <= 2, or None."""
    t0v = H.word_vector(t0)

    def test(lam: complex):
        e = X.expand_rank_le2(A0 - lam * t0v, tol)
        return (lam, e) if e is not None else None

    res = test(0.0)
    if res is not None:
        return res
    n = A0.shape[0]
    if n <= 2:
        return None
    q0 = t0[0]
    t0tail = t0[1:]
    # (a) both words share the first letter q
    for q in LET:
        fq = X.kill_functional(q)
        fA = X.apply_qubit0(fq, A0)
        if q == q0:
            if float(np.max(np.abs(fA))) < tol:
                A0p = X.factor_qubit0(A0, q0, tol)
                if A0p is not None:
                    sub = pencil_rank_le2(A0p, t0tail, tol)
                    if sub is not None:
                        lam, e = sub
                        return lam, [(q0 + w, c) for (w, c) in e]
        else:
            ft = fq @ RAYV[q0]
            r1 = X.rank1_word(fA, tol)
            if r1 is not None and r1[0] == t0tail:
                res = test(r1[1] / ft)
                if res is not None:
                    return res
    # (b) different first letters; kill q1
    for q1 in LET:
        f = X.kill_functional(q1)
        v0 = X.apply_qubit0(f, A0)
        if q1 != q0:
            ft = f @ RAYV[q0]
            for e in R.all_expansions_2(v0, tol):
                for w, c in e:
                    if w == t0tail:
                        res = test(c / ft)
                        if res is not None:
                            return res
        else:
            r = X.rank1_word(v0, tol)
            if r is None:
                continue
            w2, gamma = r
            w2v = H.word_vector(w2)
            for q2 in LET:
                if q2 == q0:
                    continue
                c2 = gamma / (f @ RAYV[q2])
                B = A0 - c2 * X.tensor_qubit0(RAYV[q2], w2v)
                Bp = X.factor_qubit0(B, q0, tol)
                if Bp is None:
                    continue
                for e in R.all_expansions_2(Bp, tol):
                    for w, c in e:
                        if w == t0tail:
                            res = test(c)
                            if res is not None:
                                return res
    return None


def case_iii(T: tuple[str, ...], p: str, max_mult: int = 3, verbose: bool = True) -> list[tuple[str, ...]]:
    """9-word solutions: V lifted once except t0 lifted twice, plus two p-words."""
    k1 = len(T[0])
    k = k1 + 1
    r = len(T)
    tv = [H.word_vector(t) for t in T]
    c, res = H.exact_coefs(T, H.u_power(k1))
    assert res < 1e-8
    tgt = H.u_power(k)
    f = X.kill_functional(p)
    others = [l for l in LET if l != p]
    g = np.array([0.0, 1.0]) if p == "1" else np.array([1.0, 0.0])
    lift = [[(c[i] / (f @ RAYV[l])) * X.tensor_qubit0(RAYV[l], tv[i]) for l in others] for i in range(r)]
    sols = []
    tested = 0
    for i0 in range(r):
        base = tgt - c[i0] * X.tensor_qubit0(H.U, tv[i0])
        rest = [i for i in range(r) if i != i0]
        for assign in itertools.product(range(5), repeat=r - 1):
            if max(assign.count(a) for a in range(5)) > max_mult:
                continue
            D = base.copy()
            for i, a in zip(rest, assign):
                D -= lift[i][a]
            A0 = X.apply_qubit0(g, D)
            if np.max(np.abs(D - X.tensor_qubit0(RAYV[p], A0))) > 1e-7:
                raise AssertionError("remainder not of the form d_p (x) A")
            tested += 1
            out = pencil_rank_le2(A0, T[i0])
            if out is None:
                continue
            lam, e = out
            # e-vector c_{t0} u + lam d_p split over two distinct letters != p
            ev = c[i0] * H.U + lam * RAYV[p]
            pair = None
            for l1, l2 in itertools.combinations(others, 2):
                Mx = np.stack([RAYV[l1], RAYV[l2]], 1)
                cc = np.linalg.solve(Mx, ev)
                if min(abs(cc)) > 1e-9:
                    pair = (l1, l2)
                    break
            words = [others[a] + T[i] for i, a in zip(rest, assign)] + [p + w for w, _ in e]
            if pair is None:
                # e is proportional to a single ray: fewer than 9 words
                lw = X.ray_letter(ev)
                words.append(lw + T[i0])
            else:
                words += [pair[0] + T[i0], pair[1] + T[i0]]
            S = tuple(sorted(words))
            cc2, res2 = H.exact_coefs(S, tgt)
            assert res2 < 1e-6, (S, res2)
            sols.append(S)
    if verbose:
        print(f"  case_iii(p={p}): tested {tested} pencils, found {len(sols)}", flush=True)
    return sols


if __name__ == "__main__":
    t0 = time.time()
    sols = []
    for p in "0+-":
        sols += case_iii(VAND5, p)
    can = L.dedup(sols)
    print(f"case (iii): {len(sols)} solutions, {len(can)} up to symmetry, {time.time()-t0:.0f}s", flush=True)
    for s in can:
        cc, res = H.exact_coefs(s, H.u_power(6))
        print("  ", s, f"res={res:.1e} maxc={max(abs(cc)):.2f}", H.multiplicity_profile(s))
    os.makedirs(RES, exist_ok=True)
    json.dump([list(s) for s in can], open(os.path.join(RES, "w6_case_iii.json"), "w"), indent=1)
