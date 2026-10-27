"""Tensor product of decompositions: words of A (k1 qubits) followed by words
of B (k2 qubits) give a decomposition of u^{(x)(k1+k2)} with |A| |B| words,
used as a warm start for block-pool ILPs.

Usage: tensor_warm.py out.json A.json B.json [C.json ...]
A file may also be 'pure:<m>' for the Vandermonde set at m <= 5.
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402


def load_words(spec: str) -> list[str]:
    if spec.startswith("pure:"):
        return core.vandermonde(int(spec[5:]))
    with open(spec) as f:
        return json.load(f)["words"]


def main() -> None:
    out = sys.argv[1]
    words = [""]
    for spec in sys.argv[2:]:
        ws = load_words(spec)
        words = [a + b for a in words for b in ws]
    k = len(words[0])
    assert core.spans(words, core.u_power(k))
    core.save_json(out, core.decomposition_record(k, words, {"method": "tensor product of " + " x ".join(sys.argv[2:])}))
    print(out, k, len(words), "words")


if __name__ == "__main__":
    main()
