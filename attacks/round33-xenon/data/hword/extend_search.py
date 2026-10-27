"""Exact "+2 extension" search for minimal word decompositions.

Setting: a minimal solution T (W_{k-1} words of length k-1, unique
coefficients c_t) and a letter p.  We look for k-solutions S with
|S| = W_{k-1} + 2 in which p is doubled in column 1 and killing p gives T.

Writing f_p for the functional on qubit 1 with f_p(d_p) = 0, f_p(u) = 1:
the lifted word l_t (x) t must carry coefficient C_t = c_t / f_p(d_{l_t}),
so the remainder D = u^{(x)k} - sum_t C_t (l_t (x) t) is forced, lies in
d_p (x) C^{2^(k-1)}, and S exists iff A (D = d_p (x) A) has word rank <= 2.

Word rank <= 2 is decided exactly by the restriction lemma: if A = c' w' +
c'' w'' then either both first letters agree (A = d_q (x) A', recurse) or,
with q the first letter of w', f_q(A) is proportional to the tail of w''.

The same machinery (rank <= 1 and <= 2 tests) is reused for the substitution
experiments.
"""

from __future__ import annotations

import itertools
from typing import Iterable

import numpy as np

import hword as H

LET = H.LETTERS
RAYV = {c: H.RAY[c] for c in LET}


def kill_functional(p: str) -> np.ndarray:
    """f with f(d_p) = 0 and f(u) = 1 (row vector of length 2)."""
    if p == "1":
        f = np.array([1.0, 0.0], dtype=complex)
    else:
        m = H.SLOPE[p]
        f = np.array([-m, 1.0], dtype=complex)
    return f / (f @ H.U)


def apply_qubit0(f: np.ndarray, v: np.ndarray) -> np.ndarray:
    half = v.shape[0] // 2
    return f[0] * v[:half] + f[1] * v[half:]


def tensor_qubit0(d: np.ndarray, A: np.ndarray) -> np.ndarray:
    return np.concatenate([d[0] * A, d[1] * A])


def ray_letter(two: np.ndarray, tol: float = 1e-9) -> str | None:
    """Letter of the stabilizer ray proportional to `two`, else None."""
    a, b = two
    if abs(a) < tol and abs(b) < tol:
        return None
    if abs(a) < tol:
        return "1"
    r = b / a
    for c, m in H.SLOPE.items():
        if m is not None and abs(r - m) < 1e-7:
            return c
    return None


def rank1_word(v: np.ndarray, tol: float = 1e-8) -> tuple[str, complex] | None:
    """If v = c * word, return (word, c); else None.  Zero vector -> ("", 0) with word ''? No: None."""
    n = v.shape[0]
    m = int(round(np.log2(n)))
    x0 = int(np.argmax(np.abs(v)))
    if abs(v[x0]) < tol:
        return None
    letters = []
    for t in range(m):
        bit = 1 << (m - 1 - t)
        i0 = x0 & ~bit
        i1 = x0 | bit
        c = ray_letter(np.array([v[i0], v[i1]]))
        if c is None:
            return None
        letters.append(c)
    word = "".join(letters)
    wv = H.word_vector(word)
    coef = v[x0] / wv[x0]
    if np.max(np.abs(v - coef * wv)) < tol * max(1.0, float(np.max(np.abs(v)))):
        return (word, complex(coef))
    return None


def factor_qubit0(v: np.ndarray, q: str, tol: float = 1e-8) -> np.ndarray | None:
    """If v = d_q (x) A return A, else None."""
    half = v.shape[0] // 2
    va, vb = v[:half], v[half:]
    scale = max(1.0, float(np.max(np.abs(v))))
    if q == "0":
        return va if np.max(np.abs(vb)) < tol * scale else None
    if q == "1":
        return vb if np.max(np.abs(va)) < tol * scale else None
    m = H.SLOPE[q]
    return va if np.max(np.abs(vb - m * va)) < tol * scale else None


def expand_rank_le2(A: np.ndarray, tol: float = 1e-8) -> list[tuple[str, complex]] | None:
    """Return a word expansion of A with <= 2 words, or None if rank(A) > 2."""
    scale = float(np.max(np.abs(A))) if A.size else 0.0
    if scale < tol:
        return []
    r1 = rank1_word(A, tol)
    if r1 is not None:
        return [r1]
    n = A.shape[0]
    if n == 1:
        return None  # nonzero scalar would have been rank 1
    # same first letter
    for q in LET:
        Ap = factor_qubit0(A, q, tol)
        if Ap is not None:
            sub = expand_rank_le2(Ap, tol)
            if sub is not None:
                return [(q + w, c) for (w, c) in sub]
    # different first letters: q kills the first word, leaving the second
    for q in LET:
        f = kill_functional(q)
        fA = apply_qubit0(f, A)
        r = rank1_word(fA, tol)
        if r is None:
            continue
        w2, coef = r
        for q2 in LET:
            if q2 == q:
                continue
            fq2 = f @ RAYV[q2]
            c2 = coef / fq2
            B = A - c2 * tensor_qubit0(RAYV[q2], H.word_vector(w2))
            Bp = factor_qubit0(B, q, tol)
            if Bp is None:
                continue
            r1b = rank1_word(Bp, tol)
            if r1b is not None:
                return [(q + r1b[0], r1b[1]), (q2 + w2, c2)]
    return None


def word_rank_le2(A: np.ndarray) -> int | None:
    e = expand_rank_le2(A)
    return None if e is None else len(e)


# ----------------------------------------------------------------------------
# +2 extension
# ----------------------------------------------------------------------------


def extend_by_two(
    T: tuple[str, ...],
    p: str,
    max_mult: int = 2,
    all_solutions: bool = True,
) -> list[tuple[str, ...]]:
    """All (|T|+2)-word solutions for k = len(T[0]) + 1 whose kill(p) is T."""
    k1 = len(T[0])
    k = k1 + 1
    r = len(T)
    tgt_small = H.u_power(k1)
    c, res = H.exact_coefs(T, tgt_small)
    assert res < 1e-8, "T is not a solution"
    tgt = H.u_power(k)
    f = kill_functional(p)
    others = [l for l in LET if l != p]
    dp = RAYV[p]
    g = np.array([0.0, 1.0]) if p == "1" else np.array([1.0, 0.0])  # g(d_p) = 1
    # lifted vectors: lift[t][l] = C_t * (d_l (x) t) with C_t = c_t / f(d_l)
    tv = [H.word_vector(t) for t in T]
    lift = [[(c[i] / (f @ RAYV[l])) * tensor_qubit0(RAYV[l], tv[i]) for l in others] for i in range(r)]
    sols: list[tuple[str, ...]] = []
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
        A = apply_qubit0(g, D)
        # sanity: D must equal d_p (x) A
        if np.max(np.abs(D - tensor_qubit0(dp, A))) > 1e-7:
            raise AssertionError("remainder not of the form d_p (x) A")
        e = expand_rank_le2(A)
        if e is None or len(e) != 2:
            if e is not None and len(e) < 2:
                # would be a solution with fewer than |T|+2 words
                S = tuple(sorted([others[a] + T[i] for i, a in enumerate(assign)] + [p + w for w, _ in e]))
                sols.append(S)
                if not all_solutions:
                    return sols
            continue
        S = tuple(sorted([others[a] + T[i] for i, a in enumerate(assign)] + [p + w for w, _ in e]))
        sols.append(S)
        if not all_solutions:
            return sols
    return sols


def extend_all(reps: Iterable[tuple[str, ...]], letters: Iterable[str] = ("0", "+", "-"), **kw) -> list[tuple[str, ...]]:
    out: list[tuple[str, ...]] = []
    for T in reps:
        for p in letters:
            out.extend(extend_by_two(T, p, **kw))
    return out
