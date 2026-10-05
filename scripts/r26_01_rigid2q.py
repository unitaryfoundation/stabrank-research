"""r26_01_rigid2q.py -- does the symmetric-square drop need a non-rigid span?
psi = a*1 + b*i^{x1}(-1)^{x2}, an element of the rigid 2-qubit span V_1 (S0105).
Prints all optimal 2-dim spans of psi with ray counts, then decides
chi(psi (x) psi) <= 3 exactly (4-qubit enumeration).

Usage: python3 scripts/r26_01_rigid2q.py a_re a_im b_re b_im   (Gaussian integers)
"""
import sys, time
import numpy as np
sys.path.insert(0, 'scripts')
from r26_01_stab import enum_stab, rank_le3, rank2_spans

a = int(sys.argv[1]) + 1j * int(sys.argv[2])
b = int(sys.argv[3]) + 1j * int(sys.argv[4])
g = np.array([1, 1j, -1, -1j])          # i^{x1}(-1)^{x2}, order x1 + 2 x2
psi = a * np.ones(4) + b * g
print("psi =", psi, flush=True)
S2 = enum_stab(2)
sp = rank2_spans(psi, S2)
print("optimal 2-dim spans:", len(sp), "rays per span:", sorted(len(x) for x in sp), flush=True)
S4 = enum_stab(4)
t = np.kron(psi, psi)
x0 = int(np.nonzero(np.abs(t) > 0.5)[0][0])
cand = np.nonzero(np.abs(S4[:, x0]) > 0.5)[0]
t0 = time.time()
w = rank_le3(t, S4, s1_indices=cand, verbose=True, stop_first=True)
print("witnesses:", w, "time %.0fs" % (time.time() - t0), flush=True)
for wit in w:
    B = np.array([S4[i] for i in wit]).T
    c = np.linalg.lstsq(B, t, rcond=None)[0]
    print("  pieces:", [S4[i].tolist() for i in wit], "coeffs", c.round(6))
if not w:
    print("chi(psi (x) psi) = 4")
