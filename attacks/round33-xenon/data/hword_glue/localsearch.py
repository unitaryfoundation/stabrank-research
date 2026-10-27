"""Local improvement of a spanning support.

* try_remove: drop one word if the rest still spans.
* remove2_add1: for every pair of removed words, find a single candidate word
  v with u^{(x)k} in span(rest + v); decided by projecting u and v off the span
  of the rest: the residuals must be parallel.
* anneal: simulated annealing over supports of fixed size n with swap moves
  (remove one word, add a candidate), objective = distance from u^{(x)k} to
  the span.  A zero objective is a decomposition with n words.
"""

from __future__ import annotations

import itertools
import math
import random
from typing import Sequence

import numpy as np

import core


def neighbors(words: Sequence[str], dist: int = 1) -> list[str]:
    """All words within Hamming distance `dist` of a word in the set."""
    out: set[str] = set()
    for w in words:
        k = len(w)
        for pos in itertools.combinations(range(k), dist):
            for letters in itertools.product(core.LETTERS, repeat=dist):
                if any(w[p] == l for p, l in zip(pos, letters)):
                    continue
                lst = list(w)
                for p, l in zip(pos, letters):
                    lst[p] = l
                out.add("".join(lst))
    out -= set(words)
    return sorted(out)


def try_remove(words: Sequence[str], k: int, tol: float = 1e-8) -> list[str] | None:
    tgt = core.u_power(k)
    ws = list(words)
    for n in range(len(ws)):
        rest = ws[:n] + ws[n + 1 :]
        if core.spans(rest, tgt, tol):
            return rest
    return None


def _proj_residuals(B: np.ndarray, vecs: np.ndarray) -> np.ndarray:
    if B.shape[1] == 0:
        return vecs
    q, _ = np.linalg.qr(B)
    return vecs - q @ (q.conj().T @ vecs)


def remove2_add1(
    words: Sequence[str],
    k: int,
    candidates: Sequence[str],
    tol: float = 1e-7,
    max_hits: int = 50,
) -> list[list[str]]:
    """Supports of size n-1 of the form words - {w1, w2} + {v}."""
    tgt = core.u_power(k)
    ws = list(words)
    n = len(ws)
    A = core.words_matrix(ws)
    cand = [v for v in dict.fromkeys(candidates) if v not in set(ws)]
    V = core.words_matrix(cand)
    hits: list[list[str]] = []
    for i, j in itertools.combinations(range(n), 2):
        keep = [m for m in range(n) if m not in (i, j)]
        B = A[:, keep]
        ru = _proj_residuals(B, tgt.reshape(-1, 1))[:, 0]
        nu = np.linalg.norm(ru)
        if nu < tol:
            hits.append([ws[m] for m in keep])
            continue
        RV = _proj_residuals(B, V)
        nv = np.linalg.norm(RV, axis=0)
        ip = np.abs(ru.conj() @ RV)
        ok = (nv > tol) & (np.abs(ip - nu * nv) < tol * nu * np.maximum(nv, 1e-30))
        for m in np.where(ok)[0]:
            cand_support = [ws[q] for q in keep] + [cand[m]]
            if core.spans(cand_support, tgt, 1e-8):
                hits.append(sorted(cand_support))
                if len(hits) >= max_hits:
                    return hits
    return hits


def column_counts(words: Sequence[str], k: int) -> list[list[int]]:
    cnt = [[0] * 6 for _ in range(k)]
    for w in words:
        for j, ch in enumerate(w):
            cnt[j][core.LIDX[ch]] += 1
    return cnt


def anneal(
    words: Sequence[str],
    k: int,
    n: int,
    candidates: Sequence[str],
    iters: int = 20000,
    seed: int = 0,
    T0: float = 0.05,
    T1: float = 0.0005,
    tol: float = 1e-8,
    max_mult: int | None = None,
    p_neighbor: float = 0.5,
) -> tuple[float, list[str]]:
    """Fixed-size swap annealing; returns (best objective, best support).

    Moves: replace one word by a candidate from the static pool (prob
    1 - p_neighbor) or by a Hamming-1 neighbour of a current word.  With
    `max_mult`, every (position, letter) multiplicity is kept <= max_mult
    (the balanced ansatz suggested by the restriction lemma).
    """
    rng = random.Random(seed)
    tgt = core.u_power(k)
    # temperatures are relative to the size of the target
    scale = float(np.linalg.norm(tgt))
    T0, T1 = T0 * scale, T1 * scale
    cand = [v for v in dict.fromkeys(candidates)]
    vec_cache: dict[str, np.ndarray] = {}

    def vec(w: str) -> np.ndarray:
        v = vec_cache.get(w)
        if v is None:
            v = core.word_vector(w)
            vec_cache[w] = v
        return v

    cur = list(dict.fromkeys(words))
    while len(cur) > n:
        cur.pop(rng.randrange(len(cur)))
    while len(cur) < n:
        v = rng.choice(cand) if cand else "".join(rng.choice(core.LETTERS) for _ in range(k))
        if v not in cur:
            cur.append(v)
    cur_set = set(cur)
    cnt = column_counts(cur, k)

    def objective(ws: Sequence[str]) -> float:
        A = np.stack([vec(w) for w in ws], axis=1)
        return core.residual_norm(A, tgt)

    def mult_ok(old: str, new: str) -> bool:
        if max_mult is None:
            return True
        for j in range(k):
            if new[j] != old[j] and cnt[j][core.LIDX[new[j]]] + 1 > max_mult:
                return False
        return True

    f = objective(cur)
    best_f, best = f, list(cur)
    for it in range(iters):
        if best_f < tol:
            break
        T = T0 * (T1 / T0) ** (it / max(1, iters - 1))
        i = rng.randrange(n)
        old = cur[i]
        if cand and rng.random() >= p_neighbor:
            v = rng.choice(cand)
        else:
            src = cur[rng.randrange(n)]
            pos = rng.randrange(k)
            l = rng.choice(core.LETTERS)
            if l == src[pos]:
                continue
            v = src[:pos] + l + src[pos + 1 :]
        if v in cur_set or not mult_ok(old, v):
            continue
        cur[i] = v
        g = objective(cur)
        if g <= f or rng.random() < math.exp(-(g - f) / T):
            f = g
            cur_set.discard(old)
            cur_set.add(v)
            for j in range(k):
                cnt[j][core.LIDX[old[j]]] -= 1
                cnt[j][core.LIDX[v[j]]] += 1
            if f < best_f:
                best_f, best = f, list(cur)
        else:
            cur[i] = old
    return best_f, sorted(best)
