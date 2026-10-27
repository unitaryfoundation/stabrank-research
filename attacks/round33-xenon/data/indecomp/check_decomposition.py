"""Check a stored word-rank decomposition.

The JSON holds the letters as (k, x0, W, Q, l) witness terms in the
repository's qubit_H frame, the words of the decomposition as index pairs
(or k-tuples) into the letter list, and the coefficients as [Re a, Im a,
Re b, Im b] per word in the Galois split: with s_w the product of the
letters (each letter moved to the T frame by C^-1 = (S H)^-1 per qubit and
scaled to entries in {0, +-1, +-i}),

    E_{mk} = sum_w a_w s_w,   O_{mk} = sum_w b_w s_w,

where 2^{mk/2} |T>^{mk} = E_{mk} + w O_{mk}, w = exp(i pi/4), so that
|T>^{mk} = 2^{-mk/2} sum_w (a_w + w b_w) s_w. Every letter is re-checked to
be a stabilizer state (the term format cannot hold anything else), the
words are rebuilt, the two identities are checked numerically to 1e-9 and,
when the coefficients are Gaussian rationals with small denominators, in
exact arithmetic with sympy.

Usage: check_decomposition.py FILE.json
"""

from __future__ import annotations

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import indecomp as ic  # noqa: E402
from common import term_vector  # noqa: E402
from stabrank_verify import stabilizer_vector  # noqa: E402


def from_repo_frame(v, m):
    C = np.linalg.inv(ic.repo_clifford())
    out = np.asarray(v, dtype=complex).reshape((2,) * m)
    for q in range(m):
        out = np.moveaxis(np.tensordot(C, out, axes=([1], [q])), 0, q)
    return out.reshape(-1)


def integerize(v):
    nz = np.flatnonzero(np.abs(v) > 1e-9)
    w = v / v[nz[0]]
    out = np.rint(w.real) + 1j * np.rint(w.imag)
    if np.abs(out - w).max() > 1e-6:
        raise ValueError("not a {0, +-1, +-i} pattern")
    return out


def main(argv):
    with open(argv[1]) as f:
        rec = json.load(f)
    m = int(rec["m"])
    terms = rec["letters"]
    letters = []
    for t in terms:
        stabilizer_vector(t, 2, m)          # exact rebuild: raises if malformed
        letters.append(integerize(from_repo_frame(term_vector(t, 2, m), m)))
    words = rec["R2"]["words"] if "R2" in rec else rec["words"]
    coeffs = rec["R2"]["coeffs"] if "R2" in rec else rec["coeffs"]
    k = len(words[0])
    E, O = ic.galois_plane(m * k)
    SE = np.zeros_like(E)
    SO = np.zeros_like(O)
    for wd, c in zip(words, coeffs):
        s = letters[wd[0]]
        for j in wd[1:]:
            s = np.kron(s, letters[j])
        SE += (c[0] + 1j * c[1]) * s
        SO += (c[2] + 1j * c[3]) * s
    rE = np.linalg.norm(SE - E)
    rO = np.linalg.norm(SO - O)
    print(f"m={m}, {len(letters)} letters, {len(words)} words of {k} letters; "
          f"residuals E {rE:.2e}, O {rO:.2e}")
    ok = rE < 1e-9 and rO < 1e-9
    # exact check when the coefficients are small-denominator Gaussian rationals
    try:
        import sympy as sp
        from fractions import Fraction
        exact = True
        SEx = [sp.Integer(0)] * len(E)
        SOx = [sp.Integer(0)] * len(E)
        for wd, c in zip(words, coeffs):
            q = [Fraction(x).limit_denominator(1 << 16) for x in c]
            if any(abs(float(qq) - x) > 1e-9 for qq, x in zip(q, c)):
                exact = False
                break
            s = letters[wd[0]]
            for j in wd[1:]:
                s = np.kron(s, letters[j])
            a = sp.Rational(q[0].numerator, q[0].denominator) + sp.I * sp.Rational(q[1].numerator, q[1].denominator)
            b = sp.Rational(q[2].numerator, q[2].denominator) + sp.I * sp.Rational(q[3].numerator, q[3].denominator)
            for i in np.flatnonzero(np.abs(s) > 0.5):
                z = int(round(s[i].real)) + sp.I * int(round(s[i].imag))
                SEx[i] += a * z
                SOx[i] += b * z
        if exact:
            for i in range(len(E)):
                e = int(round(E[i].real)) + sp.I * int(round(E[i].imag))
                o = int(round(O[i].real)) + sp.I * int(round(O[i].imag))
                if sp.simplify(SEx[i] - e) != 0 or sp.simplify(SOx[i] - o) != 0:
                    exact = False
                    break
        print("exact check:", "passed" if exact else "not available (coefficients not small Gaussian rationals)")
    except ImportError:
        print("exact check: sympy not installed")
    print("RESULT:", "ok" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
