"""Hyperplane covers (restriction lemma) and matroid connectivity of the triangle.

Restriction lemma (sibling result): if the letters L can be covered by t
hyperplanes H_1..H_t of V none of which contains the target v, then
R_k(v) >= (t/(t-1)) R_{k-1}(v), hence rho(v) >= t/(t-1).
(Apply a functional f with f(v) = 1, ker f = H_i, in tensor position j; it kills
every word whose j-th letter lies in H_i and turns an identity for v^{(x)k} into
one for v^{(x)(k-1)}; averaging over i, some H_i kills at least R_k/t words.)

This script computes, for every target, the minimum t over covers of the
letters by hyperplanes (2-dim subspaces of V_3, i.e. lines in P^2) avoiding v.
Candidate hyperplanes: every line through two distinct letters (a hyperplane
containing at most one letter covers only that letter, so we add singleton
covers as a fallback).  Minimum set cover by brute force (t <= 6 suffices).

It also checks the monomial/direct-sum floor question: a linear map
phi: V_3 -> C^s (s >= 2) sending every letter to a coordinate ray with phi(v) of
full support would need the letters to lie on s subspaces whose sum is direct;
for s = 3 that is 3 rays (impossible, 15 distinct rays) and for s = 2 it needs the
letters covered by two lines through a common point (kernel).  We show that two
lines cover at most 12 of the 15 letters, so the matroid of the 15 vectors is
connected and no floor applies, in contrast with the six-ray line plus a
disjoint ray (whose matroid splits as (rank 2) + (rank 1), so R_k >= 2^k).
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from triangle import LETTER_NAMES, LETTERS, TARGETS, edge_letter_names  # noqa: E402


def line_through(u: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Normal vector n with n . x = 0 for x in span(u, v) (bilinear, not Hermitian)."""
    return np.cross(u, v)


def incident(n: np.ndarray, x: np.ndarray) -> bool:
    return abs(np.dot(n, x)) < 1e-9


def candidate_lines(cols: np.ndarray) -> list[tuple[np.ndarray, frozenset[int]]]:
    m = cols.shape[1]
    lines: dict[frozenset[int], np.ndarray] = {}
    for a, b in itertools.combinations(range(m), 2):
        n = line_through(cols[:, a], cols[:, b])
        members = frozenset(j for j in range(m) if incident(n, cols[:, j]))
        lines.setdefault(members, n)
    return [(n, mem) for mem, n in lines.items()]


def min_cover(cols: np.ndarray, v: np.ndarray, max_t: int = 8) -> tuple[int, list[frozenset[int]]]:
    m = cols.shape[1]
    lines = [(n, mem) for n, mem in candidate_lines(cols) if not incident(n, v)]
    # Singleton fallback: any letter not collinear with v and another letter
    # can be covered by a line through it alone (avoid v: generic line).
    sets = [mem for _, mem in lines] + [frozenset([j]) for j in range(m)]
    # Remove dominated sets.
    sets = [s for s in sets if not any(s < t for t in sets)]
    universe = frozenset(range(m))
    for t in range(1, max_t + 1):
        for combo in itertools.combinations(sets, t):
            if frozenset().union(*combo) == universe:
                return t, list(combo)
    raise RuntimeError("no cover found")


def max_two_line_coverage(cols: np.ndarray) -> tuple[int, int]:
    """Max letters on one line, and max covered by two lines through a common point."""
    lines = candidate_lines(cols)
    best1 = max(len(mem) for _, mem in lines)
    best2 = 0
    for (n1, m1), (n2, m2) in itertools.combinations(lines, 2):
        best2 = max(best2, len(m1 | m2))  # any two distinct lines meet in a point
    return best1, best2


def matroid_connected(cols: np.ndarray) -> bool:
    """Rank-3 matroid on the columns is connected iff no partition (S, T) has
    rank(S) + rank(T) = rank(all)."""
    m = cols.shape[1]
    r_all = np.linalg.matrix_rank(cols)
    for size in range(1, m // 2 + 1):
        for S in itertools.combinations(range(m), size):
            T = [j for j in range(m) if j not in S]
            if np.linalg.matrix_rank(cols[:, list(S)]) + np.linalg.matrix_rank(cols[:, T]) == r_all:
                return False
    return True


def main() -> None:
    out: dict[str, object] = {}
    print("== restriction-lemma hyperplane covers ==")
    for name, tgt in TARGETS.items():
        cols = LETTERS[:, [LETTER_NAMES.index(n) for n in tgt.letter_names]]
        t, cover = min_cover(cols, tgt.vector)
        desc = [" ".join(tgt.letter_names[j] for j in sorted(c)) for c in cover]
        print(f"{name:8s} letters={cols.shape[1]:2d}  min cover t={t}  bound rho >= t/(t-1) = {t/(t-1):.4f}")
        for d in desc:
            print(f"           {{{d}}}")
        out[name] = {"t": t, "rho_lower_bound": t / (t - 1), "cover": desc}

    print("\n== monomial / direct-sum floor check (15 letters) ==")
    best1, best2 = max_two_line_coverage(LETTERS)
    print(f"max letters on one line: {best1}; max covered by two lines: {best2} < 15")
    conn = matroid_connected(LETTERS)
    print(f"matroid of the 15 letters connected: {conn}")
    out["floor_check"] = {"max_on_one_line": best1, "max_on_two_lines": best2, "matroid_connected": conn}

    print("\n== contrast: six-ray line {1,3} plus the disjoint ray 2 ==")
    names = edge_letter_names(1, 3) + ["2"]
    cols = LETTERS[:, [LETTER_NAMES.index(n) for n in names]]
    conn2 = matroid_connected(cols)
    b1, b2 = max_two_line_coverage(cols)
    print(f"letters {names}: matroid connected: {conn2}; two lines cover {b2} of {len(names)}")
    print("  -> phi = (x+z-projection onto span(1,3), y) sends every letter to a coordinate ray;")
    print("     a target with x or z nonzero and y nonzero has full support, so R_k >= 2^k.")
    out["six_ray_plus_ray"] = {"letters": names, "matroid_connected": conn2, "max_on_two_lines": b2}

    path = Path(__file__).resolve().parent / "results" / "hyperplane_cover.json"
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print("wrote", path)


if __name__ == "__main__":
    main()
