"""Checks for S42043/S42044 (omega-frame letters c_a, kappa = 3 - 2 sqrt 2, xi = 1 + kappa).

(i)  For each pair {a,b} of the six one-qubit stabilizer letters: is there q in [0, xi] with
     K1 - q J - (xi - q) I >= 0, K1(a,b) = 1 + conj(c_a) c_b ?  (grid over q only; borderline
     cases print -0.0000, the exact q is in the proof file)
(ii) Two-word span {u^m, u'^m} with c_u = sqrt(k), c_u' = i sqrt(k) (both fidelity F):
     ratio cap / (2 F^m) for m = 1..30, closed form and direct Gram solve.
"""
import itertools
import numpy as np

k = 3 - 2 * np.sqrt(2)
xi = 1 + k
F = 1 / xi
# omega-frame letters; original-frame names in brackets (T = (|0> + e^{i pi/4}|1>)/sqrt 2)
L = {"top+ [+]": np.sqrt(k), "top- [+i]": -np.sqrt(k), "mid+ [1]": 1j, "mid- [0]": -1j,
     "bot+ [-i]": 1 / np.sqrt(k), "bot- [-]": -1 / np.sqrt(k)}


def ok(ca, cb):
    K1 = np.array([[1 + abs(ca) ** 2, 1 + np.conj(ca) * cb], [1 + np.conj(cb) * ca, 1 + abs(cb) ** 2]])
    best = -np.inf
    for q in np.linspace(0, xi, 20001):
        best = max(best, np.linalg.eigvalsh(K1 - q * np.ones((2, 2)) - (xi - q) * np.eye(2))[0])
    return best


for (na, ca), (nb, cb) in itertools.combinations(L.items(), 2):
    v = ok(ca, cb)
    print(f"{na:10s} {nb:10s} max min-eig = {v:+.4f}  {'OK' if v > -1e-9 else 'fails'}")

print("\n(ii) m, ratio closed form, ratio Gram")
g1 = (1 + 1j * k) / xi
for m in range(1, 31):
    g = g1 ** m
    closed = (1 - g.real) / (1 - abs(g) ** 2)
    D = xi ** m
    K = np.array([[D, (1 + 1j * k) ** m], [(1 - 1j * k) ** m, D]])
    capv = np.real(np.ones(2) @ np.linalg.solve(K, np.ones(2)))
    print(m, f"{closed:.6f}", f"{capv / (2 * F ** m):.6f}")
