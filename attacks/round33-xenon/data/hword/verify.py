"""Reload the JSON decompositions in results/decompositions/ and check every
identity to 1e-10.

Each file has: k, words (strings over 0 1 + - i j), coefs ([re, im] per
word) for u^{(x)k}, and coefs_E / coefs_O for the Galois components, plus
optional substitution records (x, y, images).

Usage: uv run python verify.py [dir]
"""

from __future__ import annotations

import glob
import json
import os
import sys

import numpy as np

import hword as H

TOL = 1e-10


def cvec(pairs: list[list[float]]) -> np.ndarray:
    return np.array([complex(a, b) for a, b in pairs])


def check_decomposition(rec: dict) -> list[str]:
    k = rec["k"]
    words = rec["words"]
    msgs = []
    assert all(len(w) == k and set(w) <= set(H.LETTERS) for w in words), "bad words"
    M = np.stack([H.word_vector(w) for w in words], axis=1)
    for key, target in (("coefs", H.u_power(k)), ("coefs_E", H.galois_targets(k)[0]), ("coefs_O", H.galois_targets(k)[1])):
        if key in rec:
            r = float(np.max(np.abs(M @ cvec(rec[key]) - target)))
            msgs.append(f"{key}: residual {r:.1e} {'OK' if r < TOL else 'FAIL'}")
            assert r < TOL, (key, r)
    msgs.append(f"{len(words)} words, max |coef| {np.max(np.abs(cvec(rec['coefs']))):.3f}")
    return msgs


def check_substitution(rec: dict) -> list[str]:
    j = rec["j"]
    x = cvec(rec["x"])
    y = cvec(rec["y"])
    msgs = []
    r = float(np.max(np.abs(x + H.W8 * y - H.u_power(j))))
    msgs.append(f"Phi(u) = u^(x){j}: residual {r:.1e}")
    assert r < TOL
    cost = 0
    for s, (al, be) in zip(H.LETTERS, [(1, 0), (0, 1), (1, 1), (1, -1), (1, 1j), (1, -1j)]):
        im = rec["images"][s]
        v = al * x + be * y
        if im["words"]:
            M = np.stack([H.word_vector(w) for w in im["words"]], axis=1)
            r = float(np.max(np.abs(M @ cvec(im["coefs"]) - v)))
        else:
            r = float(np.max(np.abs(v)))
        assert r < TOL, (s, r)
        cost = max(cost, len(im["words"]))
        msgs.append(f"  image {s}: {len(im['words'])} words, residual {r:.1e}")
    msgs.append(f"cost {cost} (claimed {rec['cost']})")
    assert cost == rec["cost"]
    return msgs


def main() -> None:
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "decompositions")
    files = sorted(glob.glob(os.path.join(d, "*.json")))
    assert files, f"no JSON files in {d}"
    for f in files:
        rec = json.load(open(f))
        msgs = check_substitution(rec) if "images" in rec else check_decomposition(rec)
        print(os.path.basename(f) + ":")
        for m in msgs:
            print("   ", m)
    print(f"all {len(files)} files verified to {TOL:g}")


if __name__ == "__main__":
    main()
