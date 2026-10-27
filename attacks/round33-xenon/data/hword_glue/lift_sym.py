"""Lift of the Vandermonde solution with a symmetric remainder (k=5 -> 6).

u^{(x)6} = sum_{s != p} d_s (x) Y_s + d_p (x) Y_p with Y_s built from the
Vandermonde words assigned to letters s != p (any assignment of the six pure
words d^5 to the five letters other than p, allowing a word to be split
between two letters with a free ratio is NOT covered here: only whole
assignments).  Killing letter p pins everything and the remainder is

    Y_p = sum_d c_d (f_p(u) - f_p(d_{s(d)})) / f_p(d_{s(d)}) ... (computed numerically)

a symmetric tensor in Sym^5.  Its word rank is 6 generically; it drops to 5
if Y_p is proportional to a symmetrized d^4 e (five words).  This script
enumerates all assignments (5^6) and tests Y_p against the 30 symmetrized
d^4 e directions and against the 6 pure-power 5-subspaces (rank <= 5 via
5 pure powers, which would be an 11-word solution too).  Runs in seconds.
"""

from __future__ import annotations

import itertools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402


def sym_d4e(d: str, e: str) -> np.ndarray:
    v = np.zeros(32, dtype=complex)
    for pos in range(5):
        w = [d] * 5
        w[pos] = e
        v += core.word_vector("".join(w))
    return v


def main() -> None:
    k = 5
    V = core.vandermonde(5)
    tgt6 = core.u_power(6)
    sym_dirs = {(d, e): sym_d4e(d, e) for d in core.LETTERS for e in core.LETTERS if d != e}
    hits = []
    tested = 0
    for p in core.LETTERS:
        others = [s for s in core.LETTERS if s != p]
        for assign in itertools.product(others, repeat=6):
            tested += 1
            lifted = [V[i] + assign[i] for i in range(6)]
            # solve for the lifted coefficients and the remainder in the p-slot:
            # u^6 - sum c_i lifted_i must be of the form d_p (x) Y_p; the kill
            # functional (f_p(d_p)=0, f_p(u)=1) applied to qubit 6 forces c_i.
            A = core.words_matrix(lifted)
            # f_p on qubit 6: pick f with f(d_p)=0, f(u)=1
            dp = core.RAY[p]
            f = np.array([dp[1], -dp[0]])  # f(v) = dp1 v0 - dp0 v1 vanishes on dp
            f = f / (f @ core.U)
            # apply f to the last qubit of each lifted word and of u^6
            Af = np.stack([core.word_vector(V[i]) * (f @ core.RAY[assign[i]]) for i in range(6)], axis=1)
            c, *_ = np.linalg.lstsq(Af, core.u_power(5), rcond=None)
            rem = tgt6 - A @ c
            R = rem.reshape(32, 2)
            # rem must be Y_p (x) d_p: check R has rank 1 with column direction dp
            g = np.array([dp[0].conj(), dp[1].conj()])
            Yp = R @ g / (g @ dp)
            if np.max(np.abs(np.outer(Yp, dp) - R)) > 1e-9:
                raise RuntimeError("remainder not of the form Y (x) d_p")
            # test 1: proportional to a symmetrized d^4 e
            for key, v in sym_dirs.items():
                lam = (v.conj() @ Yp) / (v.conj() @ v)
                if np.max(np.abs(Yp - lam * v)) < 1e-8:
                    hits.append((p, "".join(assign), "sym", key))
            # test 2: in the span of 5 pure powers (one Vandermonde coefficient zero)
            cv, res = core.fit(V, Yp)
            if res < 1e-9 and np.min(np.abs(cv)) < 1e-9:
                hits.append((p, "".join(assign), "pure5", None))
    print("tested", tested, "assignments; hits:", len(hits))
    for h in hits[:50]:
        print(h)


if __name__ == "__main__":
    main()
