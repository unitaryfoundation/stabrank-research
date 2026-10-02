"""Exact verification of an annealed decomposition: canonicalize each term to Gaussian
integers, fit rational coefficients, and check sum c_k t_k == psi exactly."""
import sys
from fractions import Fraction
import numpy as np
sys.path.insert(0, "/Users/vincent.russo/Projects/genesis/stabrank/verify_challenge")
from to_witness import term_from_vector, NotStabilizer
from exclude import wvec

def gauss_round(v):
    return np.rint(v.real).astype(int) + 1j * np.rint(v.imag).astype(int)

path, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
n = a + b
z = np.load(path)
terms = [z[k] for k in sorted(z.files, key=lambda s: int(s.split("_")[1]))]
psi = np.kron(wvec(a), wvec(b))
T = []
for t in terms:
    term_from_vector(t, 2, n)              # raises NotStabilizer if not a stabilizer state
    j = np.flatnonzero(np.abs(t) > 1e-9)[0]
    tc = t / t[j]
    g = gauss_round(tc)
    assert np.max(np.abs(g - tc)) < 1e-7, "term is not a Gaussian-integer vector after canonicalization"
    T.append(g)
A = np.stack(T, axis=1)
c, *_ = np.linalg.lstsq(A, psi.astype(complex), rcond=None)
cf = [(Fraction(x.real).limit_denominator(64), Fraction(x.imag).limit_denominator(64)) for x in c]
# exact check with Fractions
ok = True
for x in range(1 << n):
    sre = sum(cr * int(A[x, k].real) - ci * int(A[x, k].imag) for k, (cr, ci) in enumerate(cf))
    sim = sum(cr * int(A[x, k].imag) + ci * int(A[x, k].real) for k, (cr, ci) in enumerate(cf))
    if sre != int(psi[x].real) or sim != 0:
        ok = False; break
print(f"{path}: {len(T)} terms, exact identity holds = {ok}; coefficients "
      + ", ".join((f"{cr}" if ci == 0 else f"{cr}+{ci}i") for cr, ci in cf))
