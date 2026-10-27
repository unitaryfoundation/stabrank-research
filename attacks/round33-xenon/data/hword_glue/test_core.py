"""Laptop sanity checks for core.py (k <= 5 only)."""

from __future__ import annotations

import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402


def main() -> None:
    # Vandermonde spans for k <= 5, fails for k = 6 with any 6 pure powers
    for k in range(1, 6):
        V = core.vandermonde(k)
        c, res = core.fit(V, core.u_power(k))
        assert res < 1e-10, (k, res)
        E, O = core.galois_targets(k)
        assert np.max(np.abs(E + core.W8 * O - core.u_power(k))) < 1e-12
        print("k", k, "Vandermonde ok, maxcoef", round(float(np.max(np.abs(c))), 4))
    V6 = [c * 6 for c in core.LETTERS]
    assert not core.spans(V6, core.u_power(6))
    print("k 6 pure powers do not span: ok")

    # symmetry group maps spanning supports to spanning supports
    rng = random.Random(1)
    k = 5
    V = core.vandermonde(5)
    tgt = core.u_power(k)
    orb = core.orbit_sample(V, k, 200, rng)
    for ws in orb:
        assert core.spans(ws, tgt), ws
    print("orbit sample of V at k=5:", len(orb), "distinct supports, all span")
    # B alone (Z on all qubits) is a genuine symmetry on a non-trivial support
    k = 3
    S = ["++0", "00-", "11j", "ii1"]
    assert core.spans(S, core.u_power(3))
    for g in ("A", "B", "AB"):
        T = core.act(S, 3, [0, 1, 2], [], g)
        assert core.spans(T, core.u_power(3)), (g, T)
    for j in range(3):
        T = core.act_K(S, [j], 3)
        assert core.spans(T, core.u_power(3)), (j, T)
    print("A, B, K symmetries verified on a k=3 non-Latin-trivial support")

    # three-term relations and u in rays
    rel = core.three_term_relations()
    assert len(rel) == 6 * 5 * 4
    for d1, d2, d3, al, be in rel:
        assert np.max(np.abs(al * core.RAY[d1] + be * core.RAY[d2] - core.RAY[d3])) < 1e-12
    for d1 in core.LETTERS:
        for d2 in core.LETTERS:
            if d1 != d2:
                p, q = core.u_in_rays(d1, d2)
                assert np.max(np.abs(p * core.RAY[d1] + q * core.RAY[d2] - core.U)) < 1e-12
    print("ray relations ok")
    assert core.ray_of_vector(np.array([2, 2j])) == "i"
    assert core.ray_of_vector(np.array([1, 0.5])) is None
    print("all core tests passed")


if __name__ == "__main__":
    main()
