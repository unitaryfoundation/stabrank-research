"""Compare the sector bound of note 02 (Lemma 4) with the true capture of T^n.

For a stabilizer span W on n qubits: true = cap_W(T^n)/F^n and
bound = 1/E_U[1/g_U]. Random spans and a local search that maximizes the bound,
or the ratio bound/true. Usage: sector_test.py n d_max starts steps seed
"""
import itertools
import sys

import numpy as np

RHO = 2 ** -0.5
F = (1 + RHO) / 2


def stabilizer_states(n):
    dim = 2 ** n
    h = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    s = np.diag([1, 1j])

    def one(g, j):
        return np.kron(np.kron(np.eye(2 ** j), g), np.eye(2 ** (n - j - 1)))

    gates = [one(h, j) for j in range(n)] + [one(s, j) for j in range(n)]
    for j, k in itertools.combinations(range(n), 2):
        diag = np.ones(dim)
        for x in range(dim):
            if (x >> (n - 1 - j)) & 1 and (x >> (n - 1 - k)) & 1:
                diag[x] = -1
        gates.append(np.diag(diag))

    def key(v):
        i = np.flatnonzero(np.abs(v) > 1e-9)[0]
        w = v * np.exp(-1j * np.angle(v[i]))
        return tuple(np.round(np.concatenate([w.real, w.imag]), 6))

    start = np.zeros(dim, complex)
    start[0] = 1
    seen = {key(start): start}
    frontier = [start]
    while frontier:
        nxt = []
        for v in frontier:
            for g in gates:
                w = g @ v
                k = key(w)
                if k not in seen:
                    seen[k] = w
                    nxt.append(w)
        frontier = nxt
    return np.array(list(seen.values())).T


def setup(n):
    up = [np.array([1, 1]) / np.sqrt(2), np.exp(-1j * np.pi / 4) * np.array([1, 1j]) / np.sqrt(2)]
    cols = []
    for a in itertools.product([0, 1], repeat=n):
        v = np.array([1.0 + 0j])
        for b in a:
            v = np.kron(v, up[b])
        cols.append(v)
    synth = np.array(cols).T
    tvec = np.array([1.0 + 0j])
    for _ in range(n):
        tvec = np.kron(tvec, np.array([1, np.exp(1j * np.pi / 4)]) / np.sqrt(2))
    subsets = []
    for mask in range(2 ** n):
        u = [j for j in range(n) if (mask >> j) & 1]
        p = (1 - RHO) ** len(u) * RHO ** (n - len(u))
        subsets.append((u, p))
    return np.linalg.inv(synth), tvec, subsets


def evaluate(states, n, inv_synth, tvec, subsets):
    u_, sv, _ = np.linalg.svd(states, full_matrices=False)
    basis = u_[:, sv > 1e-9]
    rank = basis.shape[1]
    true = float(np.sum(np.abs(basis.conj().T @ tvec) ** 2)) / F ** n
    coords = inv_synth @ basis
    total = 0.0
    for u, p in subsets:
        t = coords.reshape([2] * n + [basis.shape[1]])
        other = tuple(j for j in range(n) if j not in u)
        y = t.sum(axis=other).reshape(2 ** len(u), basis.shape[1])
        uy, sy, _ = np.linalg.svd(y, full_matrices=False)
        yb = uy[:, sy > 1e-9 * max(1.0, sy.max(initial=0.0))]
        g = float(np.sum(np.abs(yb.conj().T @ np.ones(2 ** len(u))) ** 2))
        if g < 1e-12:
            return true, 0.0, rank
        total += p / g
    return true, 1.0 / total, rank


def main():
    n, d_max, starts, steps, seed = (int(a) for a in sys.argv[1:6])
    rng = np.random.default_rng(seed)
    stab = stabilizer_states(n)
    print(f"n={n} stabilizer states {stab.shape[1]}", flush=True)
    inv_synth, tvec, subsets = setup(n)
    for d in range(1, d_max + 1):
        best = {"bound": (0, 0, 0), "true": (0, 0, 0), "ratio": (0, 0, 0)}
        for _ in range(starts):
            idx = list(rng.choice(stab.shape[1], d, replace=False))
            for target in ("bound", "true", "ratio"):
                cur = list(idx)
                tr, bd, rk = evaluate(stab[:, cur], n, inv_synth, tvec, subsets)

                def score(t, b):
                    return {"bound": b, "true": t, "ratio": b / t if t > 1e-12 else 0}[target]

                sc = score(tr, bd)
                for _ in range(steps):
                    cand = list(cur)
                    cand[rng.integers(d)] = int(rng.integers(stab.shape[1]))
                    t2, b2, r2 = evaluate(stab[:, cand], n, inv_synth, tvec, subsets)
                    if r2 == d and score(t2, b2) >= sc:
                        cur, tr, bd, sc = cand, t2, b2, score(t2, b2)
                if sc > score(*best[target][:2]):
                    best[target] = (tr, bd, sc)
        for target, (tr, bd, sc) in best.items():
            print(f"d={d} max {target}: true={tr:.4f} bound={bd:.4f} ratio={bd / tr if tr else 0:.4f}", flush=True)


if __name__ == "__main__":
    main()
