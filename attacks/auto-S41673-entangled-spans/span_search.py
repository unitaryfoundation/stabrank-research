"""Adversary for SA_T (S41673): anneal over R-tuples of n-qubit stabilizer states.

Objective: ratio = cap_W(T^n) / (dim W * F^n), W = span of the R states.
SA_T says ratio <= 1. Moves: one Clifford gate (H, S, S^dag, X, Z on a qubit; CZ or
CNOT on a pair) applied to one member, so every member stays a stabilizer state.

usage: span_search.py n R steps restarts seed [T0] [init]
  init: top   (default) random top product states |+>,|+i> per qubit
        rand  random stabilizer states (random Clifford words from |0^n>)
Prints the best ratio per restart and the overall best span (as Gram data).
"""
import sys
import numpy as np

W8 = np.exp(1j * np.pi / 4)
F = np.cos(np.pi / 8) ** 2


def tvec(n):
    t = np.array([1.0, W8]) / np.sqrt(2)
    v = np.array([1.0 + 0j])
    for _ in range(n):
        v = np.kron(v, t)
    return v


def apply1(psi, n, q, U):
    s = psi.reshape([2] * n)
    s = np.moveaxis(s, q, 0)
    s = np.tensordot(U, s, axes=([1], [0]))
    s = np.moveaxis(s, 0, q)
    return s.reshape(-1)


def apply_cz(psi, n, a, b):
    s = psi.reshape([2] * n).copy()
    idx = [slice(None)] * n
    idx[a] = 1
    idx[b] = 1
    s[tuple(idx)] *= -1
    return s.reshape(-1)


def apply_cx(psi, n, a, b):
    s = psi.reshape([2] * n).copy()
    idx0 = [slice(None)] * n
    idx1 = [slice(None)] * n
    idx0[a] = 1
    idx1[a] = 1
    idx0[b] = 0
    idx1[b] = 1
    tmp = s[tuple(idx0)].copy()
    s[tuple(idx0)] = s[tuple(idx1)]
    s[tuple(idx1)] = tmp
    return s.reshape(-1)


H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
S = np.diag([1, 1j])
SD = np.diag([1, -1j])
X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])
ONE = [H, S, SD, X, Z]


def random_gate(psi, n, rng):
    r = rng.random()
    if r < 0.6 or n < 2:
        return apply1(psi, n, rng.integers(n), ONE[rng.integers(len(ONE))])
    a, b = rng.choice(n, 2, replace=False)
    if r < 0.8:
        return apply_cz(psi, n, a, b)
    return apply_cx(psi, n, a, b)


def ratio(states, t, n):
    M = np.array(states).T
    U, s, _ = np.linalg.svd(M, full_matrices=False)
    r = int(np.sum(s > 1e-9 * s[0]))
    Q = U[:, :r]
    cap = float(np.linalg.norm(Q.conj().T @ t) ** 2)
    return cap / (r * F ** n), cap, r


def top_state(n, rng):
    plus = np.array([1, 1]) / np.sqrt(2)
    plusi = np.array([1, 1j]) / np.sqrt(2)
    v = np.array([1.0 + 0j])
    for _ in range(n):
        v = np.kron(v, plus if rng.random() < 0.5 else plusi)
    return v


def rand_state(n, rng, depth=None):
    v = np.zeros(2 ** n, complex)
    v[0] = 1
    for _ in range(depth or 8 * n * n):
        v = random_gate(v, n, rng)
    return v


def main():
    n, R, steps, restarts, seed = (int(a) for a in sys.argv[1:6])
    T0 = float(sys.argv[6]) if len(sys.argv) > 6 else 0.05
    init = sys.argv[7] if len(sys.argv) > 7 else "top"
    rng = np.random.default_rng(seed)
    t = tvec(n)
    best_all = (0, None)
    for rs in range(restarts):
        mk = top_state if init == "top" else rand_state
        states = [mk(n, rng) for _ in range(R)]
        cur, _, _ = ratio(states, t, n)
        best = (cur, [s.copy() for s in states])
        for it in range(steps):
            T = T0 * (1 - it / steps) + 1e-4
            i = rng.integers(R)
            new = random_gate(states[i], n, rng)
            old = states[i]
            states[i] = new
            val, _, _ = ratio(states, t, n)
            if val >= cur or rng.random() < np.exp((np.log(val + 1e-300) - np.log(cur)) / T):
                cur = val
                if val > best[0]:
                    best = (val, [s.copy() for s in states])
            else:
                states[i] = old
        v, cap, r = ratio(best[1], t, n)
        print(f"restart {rs}: best ratio {v:.6f} cap {cap:.6e} dim {r}", flush=True)
        if v > best_all[0]:
            best_all = (v, best[1])
    v, cap, r = ratio(best_all[1], t, n)
    print(f"OVERALL n={n} R={R}: ratio {v:.6f} cap {cap:.6e} dim {r} F^n {F**n:.6e}")
    fids = [abs(np.vdot(s, t)) ** 2 / F ** n for s in best_all[1]]
    print("fidelities / F^n:", np.round(fids, 4))
    G = np.array([[np.vdot(a, b) for b in best_all[1]] for a in best_all[1]])
    print("|Gram|:\n", np.round(abs(G), 4))


if __name__ == "__main__":
    main()
