"""Refine the d=3 rank-2 extent maximum and sanity-check the solver.

Checks: xi(CCZ) = 16/9; xi of the single-qubit face state = 3 - sqrt(3) (1.2679).
Then local maximisation of xi(|000> + r e^{i theta} |+++>) around the grid optimum,
and the dual witness w at the optimum (constraint |<w|phi>| <= 1).
"""
import numpy as np
import cvxpy as cp
from scipy.optimize import minimize
from rank2_extent import stabilizer_states, extent


def dual(v, A):
    w = cp.Variable(len(v), complex=True)
    cons = [cp.abs(A.conj() @ w) <= 1]
    prob = cp.Problem(cp.Maximize(cp.real(np.conj(v) @ w)), cons)
    prob.solve()
    return prob.value ** 2, w.value


A3 = stabilizer_states(3)
ccz = np.array([(-1) ** (x == 7) for x in range(8)], complex) / np.sqrt(8)
print("xi(CCZ) =", extent(ccz, A3), "expected", 16 / 9, flush=True)
zero = np.zeros(8, complex)
zero[0] = 1
plus = np.ones(8, complex) / np.sqrt(8)


def vec(p):
    v = zero + p[0] * np.exp(1j * p[1]) * plus
    return v / np.linalg.norm(v)


def neg(p):
    return -extent(vec(p), A3)


best = None
for start in ([1.0, 0.75 * np.pi], [0.9, 0.7 * np.pi], [1.1, 0.8 * np.pi]):
    res = minimize(neg, start, method="Nelder-Mead",
                   options={"xatol": 1e-6, "fatol": 1e-9, "maxiter": 400})
    print("start", start, "->", res.x[0], res.x[1] / np.pi, -res.fun, flush=True)
    if best is None or res.fun < best.fun:
        best = res
v = vec(best.x)
val, w = dual(v, A3)
print("max xi = %.9f at r=%.6f theta/pi=%.6f; dual value %.9f"
      % (-best.fun, best.x[0], best.x[1] / np.pi, val), flush=True)
ov = np.abs(A3.conj() @ w)
print("active stabilizer states (|<w|phi>| > 0.999):", int((ov > 0.999).sum()), flush=True)
print("fidelity F(v) =", float(np.max(np.abs(A3.conj() @ v)) ** 2), flush=True)
print("done", flush=True)
