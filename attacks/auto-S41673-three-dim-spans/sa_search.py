"""Annealing search for stabilizer spans W with large ratio cap_W(T^n) / (dim W F^n).

States are dense 2^n vectors moved by random Clifford gates, so they stay stabilizer
states. cap_W = b^* G^{-1} b with b_i = <s_i|T^n>, G the Gram matrix.
Usage: sa_search.py n k steps restarts seed maxtop [out.npy]
maxtop = largest number of states of fidelity F^n allowed in the triple.
"""
import sys
import numpy as np

n, k, steps, restarts, seed, maxtop = (int(a) for a in sys.argv[1:7])
rng = np.random.default_rng(seed)
F = np.cos(np.pi / 8) ** 2
z = np.exp(1j * np.pi / 4)
t1 = np.array([1, z]) / np.sqrt(2)
T = t1
for _ in range(n - 1):
    T = np.kron(T, t1)
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
S = np.diag([1, 1j])
C1 = [H, S, np.array([[0, 1], [1, 0]]), np.diag([1, -1])]
print(f"n={n} k={k} vec={2**n} F^n={F**n:.6f} k F^n={k*F**n:.6f}", flush=True)


def gate1(v, g, q):
    v = v.reshape([2] * n)
    v = np.moveaxis(np.tensordot(g, v, axes=([1], [q])), 0, q)
    return v.reshape(-1)


def gate2(v, q, r, kind):
    v = v.reshape([2] * n).copy()
    idx = [slice(None)] * n
    idx[q] = 1
    if kind == 0:  # CZ
        idx[r] = 1
        v[tuple(idx)] *= -1
    else:  # CNOT q -> r
        sub = v[tuple(idx)]
        rr = r - (1 if r > q else 0)
        v[tuple(idx)] = np.flip(sub, axis=rr)
    return v.reshape(-1)


def move(v):
    if rng.random() < 0.5:
        return gate1(v, C1[rng.integers(4)], rng.integers(n))
    q, r = rng.choice(n, 2, replace=False)
    return gate2(v, q, r, rng.integers(2))


def top_state():
    v = np.array([1.0 + 0j])
    for _ in range(n):
        v = np.kron(v, np.array([1, 1]) / np.sqrt(2) if rng.random() < 0.5 else np.array([1, 1j]) / np.sqrt(2))
    return v


def cap(vs):
    M = np.array(vs)
    G = M.conj() @ M.T
    w = np.linalg.eigvalsh(G)
    if w[0] < 1e-9:
        return -1.0, w[0]
    b = M.conj() @ T
    if np.sum(np.abs(b) ** 2 > F**n * (1 - 1e-9)) > maxtop:
        return -1.0, w[0]
    return float(np.real(b.conj() @ np.linalg.solve(G, b))), w[0]


best_all = (0, None)
for rs in range(restarts):
    c = -1.0
    while c <= 0:
        vs = [top_state() for _ in range(k)]
        for _ in range(rng.integers(1, 3 * n)):
            i = rng.integers(k)
            vs[i] = move(vs[i])
        c, _ = cap(vs)
    best = (c, [v.copy() for v in vs])
    temp0 = 0.05
    for st in range(steps):
        temp = temp0 * (1 - st / steps) + 1e-4
        i = rng.integers(k)
        old = vs[i]
        vs[i] = move(old) if rng.random() > 0.02 else top_state()
        c2, _ = cap(vs)
        if c2 >= c or (c2 > 0 and rng.random() < np.exp((np.log(c2) - np.log(max(c, 1e-12))) / temp)):
            c = c2
            if c > best[0]:
                best = (c, [v.copy() for v in vs])
        else:
            vs[i] = old
    if best[0] > best_all[0]:
        best_all = best
    print(f"restart {rs}: best ratio {best[0]/(k*F**n):.6f} (overall {best_all[0]/(k*F**n):.6f})", flush=True)

c, vs = best_all
M = np.array(vs)
G = M.conj() @ M.T
f = np.abs(M.conj() @ T) ** 2 / F**n
print("BEST ratio", c / (k * F**n), "cap", c)
print("fidelity ratios", np.round(f, 6))
print("|Gram|^2", np.round(np.abs(G) ** 2, 6).tolist())
print("Gram eigenvalues", np.round(np.linalg.eigvalsh(G), 6))
for i, v in enumerate(vs):
    supp = np.flatnonzero(np.abs(v) > 1e-9)
    print(f"state {i}: support size {len(supp)}")
if len(sys.argv) > 7:
    np.save(sys.argv[7], M)
print("DONE")
