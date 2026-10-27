"""Exact word-rank <= 3 decision and generic +n extension (n = 2, 3).

Notation as in extend_search.py.  A = sum_{i=1}^3 c_i w_i with distinct
words; q_i = first letters, t_i = tails.

  all same first letter q:   A = d_q (x) A', rank(A') <= 3  (recurse)
  letters {q, q, q'}:        kill q': A_q = f_{q'}(A) / f_{q'}(d_q) is a
                             forced vector of rank <= 2 and the remainder
                             A - d_q (x) A_q must be d_{q'} (x) word
  three distinct letters:    some word can be killed so that the other two
                             have distinct tails (else A = e (x) t has rank
                             <= 2); f_{q1}(A) then has a genuine 2-word
                             expansion, all of which we enumerate, and the
                             remainder must be d_{q1} (x) word.

all_expansions_2 enumerates every way to write a vector as c1 w1 + c2 w2 with
w1 != w2 and c1, c2 != 0 (finite: three distinct words are dependent only if
they differ in exactly one position).
"""

from __future__ import annotations

import itertools

import numpy as np

import extend_search as X
import hword as H

LET = H.LETTERS
RAYV = X.RAYV


def all_expansions_2(A: np.ndarray, tol: float = 1e-8) -> list[list[tuple[str, complex]]]:
    out: dict[frozenset[str], list[tuple[str, complex]]] = {}
    if float(np.max(np.abs(A))) < tol:
        return []
    if A.shape[0] == 1:
        return []
    for q in LET:
        Ap = X.factor_qubit0(A, q, tol)
        if Ap is not None:
            for e in all_expansions_2(Ap, tol):
                ee = [(q + w, c) for (w, c) in e]
                out[frozenset(w for w, _ in ee)] = ee
    for q in LET:
        f = X.kill_functional(q)
        fA = X.apply_qubit0(f, A)
        r = X.rank1_word(fA, tol)
        if r is None:
            continue
        t2, gamma = r
        for q2 in LET:
            if q2 == q:
                continue
            c2 = gamma / (f @ RAYV[q2])
            B = A - c2 * X.tensor_qubit0(RAYV[q2], H.word_vector(t2))
            Bp = X.factor_qubit0(B, q, tol)
            if Bp is None:
                continue
            r1 = X.rank1_word(Bp, tol)
            if r1 is None:
                continue
            ee = [(q + r1[0], r1[1]), (q2 + t2, c2)]
            if ee[0][0] != ee[1][0]:
                out[frozenset(w for w, _ in ee)] = ee
    return list(out.values())


def expand_rank_le3(A: np.ndarray, tol: float = 1e-8) -> list[tuple[str, complex]] | None:
    e = X.expand_rank_le2(A, tol)
    if e is not None:
        return e
    n = A.shape[0]
    if n <= 2:
        return None  # any vector in C^2 has rank <= 2
    # case 1: common first letter
    for q in LET:
        Ap = X.factor_qubit0(A, q, tol)
        if Ap is not None:
            sub = expand_rank_le3(Ap, tol)
            if sub is not None:
                return [(q + w, c) for (w, c) in sub]
    # case 2: letters {q, q, q'}
    for qp in LET:
        f = X.kill_functional(qp)
        fA = X.apply_qubit0(f, A)
        for q in LET:
            if q == qp:
                continue
            Aq = fA / (f @ RAYV[q])
            e2 = X.expand_rank_le2(Aq, tol)
            if e2 is None or len(e2) != 2:
                continue
            R = A - X.tensor_qubit0(RAYV[q], Aq)
            Rp = X.factor_qubit0(R, qp, tol)
            if Rp is None:
                continue
            r1 = X.rank1_word(Rp, tol)
            if r1 is not None:
                return [(q + w, c) for (w, c) in e2] + [(qp + r1[0], r1[1])]
    # case 3: three distinct first letters, kill q1, remaining tails distinct
    for q1 in LET:
        f = X.kill_functional(q1)
        fA = X.apply_qubit0(f, A)
        for e2 in all_expansions_2(fA, tol):
            (t2, g2), (t3, g3) = e2
            for q2, q3 in itertools.permutations([q for q in LET if q != q1], 2):
                c2 = g2 / (f @ RAYV[q2])
                c3 = g3 / (f @ RAYV[q3])
                R = A - c2 * X.tensor_qubit0(RAYV[q2], H.word_vector(t2)) - c3 * X.tensor_qubit0(
                    RAYV[q3], H.word_vector(t3)
                )
                Rp = X.factor_qubit0(R, q1, tol)
                if Rp is None:
                    continue
                r1 = X.rank1_word(Rp, tol)
                if r1 is not None:
                    return [(q1 + r1[0], r1[1]), (q2 + t2, c2), (q3 + t3, c3)]
    return None


def expand_rank_le(A: np.ndarray, n: int, tol: float = 1e-8) -> list[tuple[str, complex]] | None:
    if n <= 2:
        e = X.expand_rank_le2(A, tol)
        if e is not None and len(e) <= n:
            return e
        return None
    if n == 3:
        return expand_rank_le3(A, tol)
    raise ValueError("only n <= 3 supported")


# ----------------------------------------------------------------------------
# +n extension with forced coefficients (T must be linearly independent)
# ----------------------------------------------------------------------------


def extend_by_n(
    T: tuple[str, ...],
    p: str,
    n: int,
    max_mult: int,
    all_solutions: bool = True,
    verbose: bool = False,
) -> list[tuple[str, ...]]:
    """All (|T|+n)-word k-solutions whose kill(p) in column 1 is T.

    T is a set of (k-1)-words spanning u^{(x)(k-1)} with linearly independent
    columns (asserted), so its coefficients are unique and the lifted
    coefficients are forced; the remainder must have word rank <= n.
    Letters of the lifts are restricted to multiplicity <= max_mult.
    """
    k1 = len(T[0])
    k = k1 + 1
    r = len(T)
    tv = [H.word_vector(t) for t in T]
    M = np.stack(tv, axis=1)
    if np.linalg.matrix_rank(M, tol=1e-9) != r:
        raise ValueError("T is linearly dependent; coefficients not forced")
    c, res = H.exact_coefs(T, H.u_power(k1))
    assert res < 1e-8
    tgt = H.u_power(k)
    f = X.kill_functional(p)
    others = [l for l in LET if l != p]
    dp = RAYV[p]
    g = np.array([0.0, 1.0]) if p == "1" else np.array([1.0, 0.0])
    lift = [[(c[i] / (f @ RAYV[l])) * X.tensor_qubit0(RAYV[l], tv[i]) for l in others] for i in range(r)]
    sols: list[tuple[str, ...]] = []
    tested = 0
    for assign in itertools.product(range(5), repeat=r):
        counts = [0] * 5
        ok = True
        for a in assign:
            counts[a] += 1
            if counts[a] > max_mult:
                ok = False
                break
        if not ok:
            continue
        D = tgt.copy()
        for i, a in enumerate(assign):
            D -= lift[i][a]
        A = X.apply_qubit0(g, D)
        if np.max(np.abs(D - X.tensor_qubit0(dp, A))) > 1e-7:
            raise AssertionError("remainder not of the form d_p (x) A")
        tested += 1
        e = expand_rank_le(A, n)
        if e is None:
            continue
        S = tuple(sorted([others[a] + T[i] for i, a in enumerate(assign)] + [p + w for w, _ in e]))
        sols.append(S)
        if not all_solutions:
            break
    if verbose:
        print(f"  extend_by_n(|T|={r}, p={p}, n={n}): tested {tested}, found {len(sols)}", flush=True)
    return sols
