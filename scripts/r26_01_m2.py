"""r26_01_m2.py -- exact chi(psi (x) psi) <= 3 test on 4 qubits for the 2-qubit
tower generators of round 26 route 01.

  t1 = varpi^{-1}(i^{x1}(-1)^{x2} - 1)   (S0105; values 00:0, 10:i, 01:i-1, 11:-1)
  u' = 1_{00,10,01}                       (restriction of the sieve vector t_2 to a
                                           4-flat of the odd hyperplane, see route file)
Usage: python3 scripts/r26_01_m2.py [t1|up|both]
Pieces: s1 ranges over all stabilizer rays whose support contains the point x0
(complete: some piece of any decomposition covers x0 since t(x0) != 0).
"""
import sys, time
import numpy as np
sys.path.insert(0, 'scripts')
from r26_01_stab import enum_stab, rank_le3


def two_qubit(vals):  # vals in order 00,10,01,11 with x = x1 + 2 x2
    v = np.zeros(4, complex)
    for k, z in enumerate(vals):
        v[k] = z
    return v


# t1 scaled: varpi * t1 = i^{x1}(-1)^{x2} - 1 ; chi is scale invariant, use t1 itself
t1 = two_qubit([0, 1j, 1j - 1, -1])
up = two_qubit([1, 1, 1, 0])
which = sys.argv[1] if len(sys.argv) > 1 else 'both'
S = enum_stab(4)
print("4-qubit stabilizer rays:", len(S), flush=True)
for name, psi in [('t1', t1), ('up', up)]:
    if which not in (name, 'both'):
        continue
    t = np.kron(psi, psi)  # qubits [psi on 0,1 | psi on 2,3]
    x0 = int(np.nonzero(np.abs(t) > 0.5)[0][0])
    cand = np.nonzero(np.abs(S[:, x0]) > 0.5)[0]
    t0 = time.time()
    print(name, "target", t, "x0", x0, "#s1", len(cand), flush=True)
    w = rank_le3(t, S, s1_indices=cand, verbose=True, stop_first=True)
    print(name, "witnesses:", w, "time %.0fs" % (time.time() - t0), flush=True)
    for wit in w:
        B = np.array([S[i] for i in wit]).T
        c = np.linalg.lstsq(B, t, rcond=None)[0]
        print("  pieces:", [S[i] for i in wit], "coeffs", c, "resid", np.abs(B @ c - t).max())
    if not w:
        print(name, ": chi(psi^{(x)2}) >= 4, hence = 4 (product decomposition)", flush=True)
