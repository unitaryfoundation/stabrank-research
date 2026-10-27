"""Block ansatz suggested by the balanced 12-word solution at k = 6.

That solution is, after a qubit permutation, the set of words

    (x1 x1' x1' | x2 x2' x2')_c        x in {0,1}^2, c one of the three K-classes,

where (x x' x') means (bit, complement, complement) and the class c maps the
bits to letters: c0: 0->'0', 1->'1'; c1: 0->'+', 1->'i'; c2: 0->'-', 1->'j'.
This script tests generalisations: a block template over the alphabet
{x, x'} (e.g. "xx'x'"), m blocks, all words with one class for the whole word
(3 * 2^m words) or one class per block (6^m words), and reports whether
u^{(x)k} lies in the span and the minimal spanning subset found greedily.
Only tiny linear algebra (k <= 12), fine on the laptop.
"""

from __future__ import annotations

import itertools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402

CLASSES = ["01", "+i", "-j"]


def block_words(template: str, m: int, same_class: bool) -> list[str]:
    """template over {x, X} (X = complement), e.g. 'xXX'."""
    words = []
    if same_class:
        for c in CLASSES:
            for bits in itertools.product([0, 1], repeat=m):
                w = ""
                for b in bits:
                    for t in template:
                        bit = b if t == "x" else 1 - b
                        w += c[bit]
                words.append(w)
    else:
        for cls in itertools.product(CLASSES, repeat=m):
            for bits in itertools.product([0, 1], repeat=m):
                w = ""
                for c, b in zip(cls, bits):
                    for t in template:
                        bit = b if t == "x" else 1 - b
                        w += c[bit]
                words.append(w)
    return sorted(set(words))


def greedy_min(words: list[str], tgt: np.ndarray) -> list[str]:
    cur = list(words)
    changed = True
    while changed:
        changed = False
        for w in list(cur):
            rest = [v for v in cur if v != w]
            if core.spans(rest, tgt):
                cur = rest
                changed = True
    return cur


def main() -> None:
    templates = ["xXX", "xX", "xXXX", "xxX", "xXXXX", "xxXX", "xXxX"]
    for template in templates:
        for m in range(1, 5):
            k = len(template) * m
            if k > 12:
                continue
            tgt = core.u_power(k)
            for same in (True, False):
                words = block_words(template, m, same)
                if len(words) > 1500:
                    continue
                ok = core.spans(words, tgt)
                msg = f"template {template} m={m} k={k} same_class={same}: {len(words)} words, spans={ok}"
                if ok and len(words) <= 60:
                    mn = greedy_min(words, tgt)
                    msg += f", greedy minimal subset {len(mn)}"
                print(msg, flush=True)


if __name__ == "__main__":
    main()
