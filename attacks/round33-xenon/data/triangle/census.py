"""Census: the two-qubit stabilizer states inside V_3 = span(|00>, |10>, |11>).

Enumerates all states C|00> for C in the two-qubit Clifford group (BFS over the
generators H_1, H_2, S_1, S_2, CNOT_12, CNOT_21), deduplicates up to global phase,
and keeps those with vanishing |01> component.  Prints the census and checks
that it coincides with the 15 letters of triangle.py up to phase.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from triangle import LETTER_NAMES, LETTERS  # noqa: E402

H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
S = np.array([[1, 0], [0, 1j]], dtype=complex)
I2 = np.eye(2, dtype=complex)
CNOT12 = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], dtype=complex)
CNOT21 = np.array([[1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0], [0, 1, 0, 0]], dtype=complex)
GENERATORS = [np.kron(H, I2), np.kron(I2, H), np.kron(S, I2), np.kron(I2, S), CNOT12, CNOT21]


def canonical(v: np.ndarray) -> tuple[int, ...]:
    """Phase-free, scale-free key: normalise so the first nonzero entry is 1, round."""
    j = int(np.flatnonzero(np.abs(v) > 1e-9)[0])
    w = v / v[j]
    return tuple(int(round(x * 1e6)) for x in np.concatenate([w.real, w.imag]))


def enumerate_stabilizer_states() -> list[np.ndarray]:
    start = np.array([1, 0, 0, 0], dtype=complex)
    seen = {canonical(start): start}
    frontier = [start]
    while frontier:
        nxt = []
        for v in frontier:
            for g in GENERATORS:
                u = g @ v
                key = canonical(u)
                if key not in seen:
                    seen[key] = u
                    nxt.append(u)
        frontier = nxt
    return list(seen.values())


def main() -> None:
    states = enumerate_stabilizer_states()
    print(f"two-qubit stabilizer states up to phase: {len(states)}")
    assert len(states) == 60, len(states)
    inside = [v for v in states if abs(v[1]) < 1e-9]  # |01> component (index 1) vanishes
    print(f"states inside V_3 = span(|00>,|10>,|11>): {len(inside)}")
    assert len(inside) == 15, len(inside)
    # Map to (x, y, z) coordinates and match to the letters of triangle.py.
    keys = {canonical(LETTERS[:, j]): LETTER_NAMES[j] for j in range(LETTERS.shape[1])}
    matched: list[str] = []
    rows = []
    for v in inside:
        xyz = v[[0, 2, 3]]
        xyz = xyz / xyz[np.flatnonzero(np.abs(xyz) > 1e-9)[0]]
        name = keys.get(canonical(xyz))
        assert name is not None, xyz
        matched.append(name)
        rows.append({"letter": name, "xyz": [[float(z.real), float(z.imag)] for z in xyz]})
    assert sorted(matched) == sorted(LETTER_NAMES)
    print("census matches the 15 letters exactly (up to phase):")
    for r in sorted(rows, key=lambda r: LETTER_NAMES.index(r["letter"])):
        xyz = ", ".join(f"{re:+.0f}{im:+.0f}i" for re, im in r["xyz"])
        print(f"  {r['letter']:>5s}  ({xyz})")
    # Also record supports: no stabilizer state in V_3 has support of size 3.
    sizes = sorted(int(np.sum(np.abs(v) > 1e-9)) for v in inside)
    print("support sizes:", sizes)
    out = Path(__file__).resolve().parent / "results" / "census.json"
    out.parent.mkdir(exist_ok=True)
    with open(out, "w") as f:
        json.dump({"n_stabilizer_states": len(states), "n_in_V3": len(inside), "letters": rows}, f, indent=1)
    print("wrote", out)


if __name__ == "__main__":
    main()
