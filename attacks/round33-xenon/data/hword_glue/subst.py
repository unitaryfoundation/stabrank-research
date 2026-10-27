"""First-letter substitution test (Bevins recursion, abstract form).

Given an identity u^{(x)(j+1)} = sum_s d_s (x) X_s (words grouped by the
letter s in one position), ask whether Phi(d_s) = lambda_s X_{pi(s)} extends
to a linear map Phi: C^2 -> (C^2)^{(x)j} with Phi(u) = u^{(x)j}, for some
permutation pi of the six letters.  Writing x = Phi(a), y = Phi(b):

    x = lambda_0 X_{pi(0)},   y = lambda_1 X_{pi(1)},
    x + m_s y = lambda_s X_{pi(s)}   (s = +,-,i,j; m_s the slope of d_s),
    x + w y = u^{(x)j}.

This is linear in the six lambdas; a hit is a residual below tolerance.  The
cost is c = max_s |T_{pi(s)}| (words in the group), giving rho <= c^{1/(j-1)}.
"""

from __future__ import annotations

import glob
import itertools
import json
import os
import sys
from typing import Any

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SLOPE = {"+": 1.0, "-": -1.0, "i": 1j, "j": -1j}


def groups(words: list[str], coefs: list[complex], pos: int) -> tuple[dict[str, np.ndarray], dict[str, int]]:
    k = len(words[0])
    X: dict[str, np.ndarray] = {s: np.zeros(2 ** (k - 1), dtype=complex) for s in core.LETTERS}
    cnt: dict[str, int] = {s: 0 for s in core.LETTERS}
    for w, c in zip(words, coefs):
        tail = w[:pos] + w[pos + 1 :]
        X[w[pos]] += c * core.word_vector(tail)
        cnt[w[pos]] += 1
    return X, cnt


def test_identity(words: list[str], coefs: list[complex], tol: float = 1e-7) -> list[dict[str, Any]]:
    k = len(words[0])
    j = k - 1
    uj = core.u_power(j)
    n = 2**j
    hits: list[dict[str, Any]] = []
    for pos in range(k):
        X, cnt = groups(words, coefs, pos)
        for pi in itertools.permutations(core.LETTERS):
            P = dict(zip(core.LETTERS, pi))
            # unknown lambda vector indexed by LETTERS order; build A lam = b
            rows = []
            rhs = []
            for s in "+-ij":
                A = np.zeros((n, 6), dtype=complex)
                A[:, 0] = X[P["0"]]
                A[:, 1] = SLOPE[s] * X[P["1"]]
                A[:, core.LIDX[s]] -= X[P[s]]
                rows.append(A)
                rhs.append(np.zeros(n, dtype=complex))
            A = np.zeros((n, 6), dtype=complex)
            A[:, 0] = X[P["0"]]
            A[:, 1] = core.W8 * X[P["1"]]
            rows.append(A)
            rhs.append(uj)
            AA = np.vstack(rows)
            bb = np.concatenate(rhs)
            lam, *_ = np.linalg.lstsq(AA, bb, rcond=None)
            res = float(np.max(np.abs(AA @ lam - bb)))
            if res < tol:
                cost = max(cnt[P[s]] for s in core.LETTERS)
                hits.append({"position": pos, "pi": "".join(pi), "cost": cost, "lambda": [[z.real, z.imag] for z in lam], "residual": res})
    return hits


def main() -> None:
    paths = sys.argv[1:] or sorted(glob.glob(os.path.join(HERE, "results", "best_k*.json")))
    out: dict[str, Any] = {}
    for p in paths:
        with open(p) as f:
            rec = json.load(f)
        words = rec["words"]
        coefs = [complex(a, b) for a, b in rec["coefs"]]
        hits = test_identity(words, coefs)
        k = rec["k"]
        best = min((h["cost"] for h in hits), default=None)
        print(f"{os.path.basename(p)}: k={k} n={len(words)} substitution hits={len(hits)} best cost={best}" + (f" -> rho <= {best ** (1 / (k - 2)):.4f}" if best else ""))
        out[os.path.basename(p)] = {"k": k, "n": len(words), "hits": hits[:20], "n_hits": len(hits)}
    with open(os.path.join(HERE, "results", "substitution_hits.json"), "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
