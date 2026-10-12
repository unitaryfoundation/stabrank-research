"""Route 05 (round 30): check Lemma 1.2, the stabilizer fidelity of psi_3^{(x)n}, psi_3 = |0> + zeta|1>.

Usage: uv run --with numpy python scripts/r30_05_fid.py NMAX
For n <= NMAX (<= 4) enumerates all n-qubit stabilizer states (route 45's independent
enumerator r29_45_lib.all_states, counts 6, 60, 1080, 36720) and prints
max_s |<psi^n, s>|^2 / (||psi^n||^2 ||s||^2) next to F^n, F = (2 + sqrt 3)/4.
Also prints the coefficient-mass bound of Proposition 1.3 for t_{3,j}, n <= 40.
"""
import sys
import numpy as np
from r29_45_lib import all_states

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 4
zeta = np.exp(2j * np.pi / 3)
F = (2 + np.sqrt(3)) / 4
for n in range(1, NMAX + 1):
    wt = np.array([bin(p).count("1") for p in range(2 ** n)])
    psi = zeta ** wt
    best, arg = 0.0, None
    states = all_states(n)
    for e in states:
        sup = e >= 0
        amp = np.where(sup, 1j ** np.where(sup, e, 0), 0)
        ip = np.vdot(psi, amp)
        r = abs(ip) ** 2 / (2 ** n * sup.sum())
        if r > best + 1e-12:
            best, arg = r, int(sup.sum())
    print(f"n={n}: {len(states)} states, max fidelity {best:.6f}, F^n {F ** n:.6f}, "
          f"ratio {best / F ** n:.6f}, attained on support size {arg}", flush=True)
for n in (5, 10, 20, 40):
    for j in range(3):
        S = sum(1 for p in range(2 ** n) if bin(p).count("1") % 3 == j) if n <= 20 else None
        dens = S / 2 ** n if S is not None else 1 / 3
        print(f"n={n} j={j}: L_mu(t_3j) >= {dens * (np.sqrt(6) - np.sqrt(2)) ** n:.4f}", flush=True)
