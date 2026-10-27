"""Laptop checks for symilp.py: composition law, phases, and the k=5 control."""

from __future__ import annotations

import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402
import symilp  # noqa: E402


def vec_action(h: symilp.Elem, v: np.ndarray, k: int) -> np.ndarray:
    """Apply h to a vector: permute tensor axes then K on flipped qubits."""
    perm, flips = h
    t = v.reshape([2] * k)
    t = np.transpose(t, axes=perm)  # new axis j = old axis perm[j]
    K = np.array([[0, 1], [1j, 0]])
    for j in flips:
        t = np.moveaxis(np.tensordot(K, t, axes=([1], [j])), 0, j)
    return t.reshape(-1)


def main() -> None:
    rng = random.Random(3)
    k = 4
    for _ in range(200):
        h1 = (tuple(rng.sample(range(k), k)), frozenset(j for j in range(k) if rng.random() < 0.5))
        h2 = (tuple(rng.sample(range(k), k)), frozenset(j for j in range(k) if rng.random() < 0.5))
        w = "".join(rng.choice(core.LETTERS) for _ in range(k))
        # word-level action matches the vector-level action, with phase
        v2, p2 = symilp.act_word(h2, w)
        assert np.allclose(vec_action(h2, core.word_vector(w), k), p2 * core.word_vector(v2))
        # composition law
        v12, p12 = symilp.act_word(symilp.compose(h1, h2), w)
        v1, p1 = symilp.act_word(h1, v2)
        # K^2 = i I: the XOR representative drops a factor i per doubly flipped qubit
        moved = {j for j in range(k) if h1[0][j] in h2[1]}
        extra = 1j ** len(moved & h1[1])
        assert v12 == v1 and abs(p12 * extra - p1 * p2) < 1e-12, (h1, h2, w)
    # phase on the target: h(u^k) = w8^{|flips|} u^k
    for _ in range(20):
        h = (tuple(rng.sample(range(k), k)), frozenset(j for j in range(k) if rng.random() < 0.5))
        assert np.allclose(vec_action(h, core.u_power(k), k), core.W8 ** len(h[1]) * core.u_power(k))
    print("composition and phases ok")
    k = 5
    H = symilp.closure([symilp.parse_gen("shift", k), symilp.parse_gen("Kall", k)], k)
    assert len(H) == 10
    sums, reps = symilp.orbit_sums(H, core.all_words(k), k)
    print("k=5 shift+Kall: |H|=10, orbit sums", len(sums))
    r = symilp.solve_orbits(sums, k, 8.0, 120.0, 4, False, 6)
    print(r["status"], len(r["words"]), r["words"])
    assert core.spans(r["words"], core.u_power(5)) and len(r["words"]) == 6
    print("k=5 control ok")


if __name__ == "__main__":
    main()
