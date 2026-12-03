"""Search for closed stabilizer lists with a small least Gram eigenvalue (note 02).

A list of k independent stabilizer states is closed if its span V contains no other
stabilizer state (up to phase). For each k, a local search minimises lambda_min of the
Gram matrix, once over closed lists and once over all independent lists. For the best
list it reports lambda_2, the spread of the near-null vector, the best balanced-partition
loss 1/(1-c), and the number of extra stabilizer states in V.
Usage: closed_search.py n k_min k_max starts steps seed
"""
import itertools
import sys

import numpy as np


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
                kk = key(w)
                if kk not in seen:
                    seen[kk] = w
                    nxt.append(w)
        frontier = nxt
    return np.array(list(seen.values())).T


def analyse(stab, idx):
    """Return (lambda_1, lambda_2, extra, theta, best_partition_loss)."""
    m = stab[:, idx]
    g = m.conj().T @ m
    ev, evec = np.linalg.eigh(g)
    if ev[0] < 1e-10:
        return None
    q, _ = np.linalg.qr(m)
    weights = np.sum(np.abs(q.conj().T @ stab) ** 2, axis=0)
    extra = int(np.sum(weights > 1 - 1e-8)) - len(idx)
    k = len(idx)
    mass = np.sort(np.abs(evec[:, 0]) ** 2)
    theta = float(np.sum(mass[: k // 2]))
    return ev[0], ev[1], extra, theta, m


def partition_loss(m):
    """min over balanced partitions I of 1/(1-c(V_I, V_{I^c}))."""
    k = m.shape[1]
    best = np.inf
    for part in itertools.combinations(range(1, k), k // 2 - 1):
        i = (0,) + part
        j = tuple(x for x in range(k) if x not in i)
        qa, _ = np.linalg.qr(m[:, list(i)])
        qb, _ = np.linalg.qr(m[:, list(j)])
        c = np.linalg.norm(qa.conj().T @ qb, 2)
        best = min(best, 1.0 / max(1.0 - c, 1e-300))
    return best


def search(stab, k, closed, starts, steps, rng):
    nst = stab.shape[1]
    best = None
    for _ in range(starts):
        cur = None
        for _ in range(200):
            idx = list(rng.choice(nst, k, replace=False))
            r = analyse(stab, idx)
            if r is not None and (not closed or r[2] == 0):
                cur, val = idx, r
                break
        if cur is None:
            continue
        for _ in range(steps):
            cand = list(cur)
            cand[rng.integers(k)] = int(rng.integers(nst))
            if len(set(cand)) < k:
                continue
            r = analyse(stab, cand)
            if r is None or (closed and r[2] != 0):
                continue
            if r[0] <= val[0]:
                cur, val = cand, r
        if best is None or val[0] < best[1][0]:
            best = (cur, val)
    return best


def main():
    n, k_min, k_max, starts, steps, seed = (int(a) for a in sys.argv[1:7])
    rng = np.random.default_rng(seed)
    stab = stabilizer_states(n)
    print(f"n={n} stabilizer states {stab.shape[1]}", flush=True)
    for k in range(k_min, k_max + 1):
        for closed in (True, False):
            res = search(stab, k, closed, starts, steps, rng)
            if res is None:
                print(f"k={k} closed={closed}: no list found", flush=True)
                continue
            idx, (l1, l2, extra, theta, m) = res
            loss = partition_loss(m) if k % 2 == 0 else float("nan")
            print(f"k={k} closed={closed}: lambda1={l1:.3e} lambda2={l2:.3e} extra={extra} "
                  f"theta={theta:.3f} min_partition_loss={loss:.3e} 1/lambda1={1 / l1:.3e} "
                  f"idx={sorted(idx)}", flush=True)


if __name__ == "__main__":
    main()
