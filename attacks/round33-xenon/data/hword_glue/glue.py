"""Append-and-merge gluing of two decompositions of u^{(x)k} into one of
u^{(x)(k+1)} (Bevins' trick 1, generalized to all ray pairs).

Given D1 = sum c1(w) w and D2 = sum c2(w) w (both equal to u^{(x)k}) and two
distinct rays d1, d2 with u = p d1 + q d2,

    u^{(x)(k+1)} = sum_w p c1(w) (w (x) d1) + sum_w q c2(w) (w (x) d2).

A word w in both supports contributes w (x) (p c1(w) d1 + q c2(w) d2), which
collapses to a single word w (x) d3 iff p c1(w) d1 + q c2(w) d2 is a ray,
i.e. iff c1(w)/c2(w) = alpha q / (beta p) where d3 = alpha d1 + beta d2.
So only the ratio c1/c2 on the shared support matters, and for each ordered
ray pair there are exactly four "merging ratios" (one per other ray d3).
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass
from typing import Sequence

import numpy as np

import core

# merge table: for ordered pair (d1, d2) -> list of (d3, merging ratio c1/c2)
MERGE_RATIOS: dict[tuple[str, str], list[tuple[str, complex]]] = {}
PQ: dict[tuple[str, str], tuple[complex, complex]] = {}
for _d1, _d2, _d3, _al, _be in core.three_term_relations():
    _p, _q = core.u_in_rays(_d1, _d2)
    PQ[(_d1, _d2)] = (_p, _q)
    MERGE_RATIOS.setdefault((_d1, _d2), []).append((_d3, _al * _q / (_be * _p)))


@dataclass
class Decomp:
    k: int
    words: list[str]
    coefs: np.ndarray  # complex, aligned with words, for target u^{(x)k}

    @staticmethod
    def from_words(k: int, words: Sequence[str]) -> "Decomp":
        ws = sorted(set(words))
        c, res = core.fit(ws, core.u_power(k))
        if res > 1e-8:
            raise ValueError(f"support does not span u^{k}: residual {res}")
        return Decomp(k, ws, c)

    def coef_dict(self) -> dict[str, complex]:
        return {w: complex(c) for w, c in zip(self.words, self.coefs)}


def glue_pair(D1: Decomp, D2: Decomp, d1: str, d2: str, tol: float = 1e-8) -> tuple[list[str], int]:
    """Glued support for u^{(x)(k+1)} and the number of merged words."""
    c1 = D1.coef_dict()
    c2 = D2.coef_dict()
    p, q = PQ[(d1, d2)]
    out: list[str] = []
    merged = 0
    for w, a in c1.items():
        if w not in c2:
            if abs(a) > tol:
                out.append(w + d1)
            continue
        b = c2[w]
        v = p * a * core.RAY[d1] + q * b * core.RAY[d2]
        r = core.ray_of_vector(v, tol)
        if r == "zero":
            merged += 2
        elif r is None:
            out.append(w + d1)
            out.append(w + d2)
        else:
            out.append(w + r)
            merged += 1
    for w, b in c2.items():
        if w not in c1 and abs(b) > tol:
            out.append(w + d2)
    return sorted(set(out)), merged


def best_glue_counts(D1: Decomp, D2: Decomp, tol: float = 1e-7) -> list[tuple[int, str, str]]:
    """For every ordered ray pair, the glued word count (fast, ratio-based)."""
    c1 = D1.coef_dict()
    c2 = D2.coef_dict()
    shared = [w for w in c1 if w in c2]
    n1 = sum(1 for w in c1 if w not in c2)
    n2 = sum(1 for w in c2 if w not in c1)
    if shared:
        ratios = np.array([c1[w] / c2[w] for w in shared])
    else:
        ratios = np.zeros(0, dtype=complex)
    out = []
    for (d1, d2), lst in MERGE_RATIOS.items():
        merges = 0
        for _d3, r in lst:
            merges += int(np.sum(np.abs(ratios - r) < tol * (1 + np.abs(r))))
        out.append((n1 + n2 + 2 * len(shared) - merges, d1, d2))
    out.sort()
    return out


def glue_search(pool: Sequence[Decomp], max_results: int = 200, slack: int = 1) -> list[tuple[int, list[str], str]]:
    """All pairs in the pool (including a decomposition with itself), all ray
    pairs; returns the best glued supports (count, words, note), deduplicated."""
    best: dict[tuple[str, ...], tuple[int, list[str], str]] = {}
    cutoff = 10**9
    for i, j in itertools.product(range(len(pool)), repeat=2):
        D1, D2 = pool[i], pool[j]
        counts = best_glue_counts(D1, D2)
        for cnt, d1, d2 in counts:
            if cnt > cutoff + slack:
                break
            ws, merged = glue_pair(D1, D2, d1, d2)
            assert len(ws) == cnt, (len(ws), cnt)
            key = tuple(ws)
            if key not in best:
                best[key] = (cnt, ws, f"glue pool[{i}] (x) {d1} + pool[{j}] (x) {d2}, merged {merged}")
                cutoff = min(cutoff, cnt)
    res = sorted(best.values(), key=lambda t: t[0])
    return res[:max_results]
