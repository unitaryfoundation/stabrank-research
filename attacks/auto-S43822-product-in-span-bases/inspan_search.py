"""Product IN-SPAN search.

For a list of k product stabilizer states on n qubits, find every product
stabilizer state in its span V, choose an in-span basis greedily (maximising
the least Gram eigenvalue at each step), and anneal over lists to make the
best in-span basis as ill-conditioned as possible.

Usage: inspan_search.py n kmin kmax restarts steps seed
Prints, per k: log2(1/lambda) of the list and of the greedy in-span basis.
"""
import sys
import numpy as np

S = 2 ** -0.5
RAYS = np.array([[1, 0], [0, 1], [S, S], [S, -S], [S, 1j * S], [S, -1j * S]])


def products(n):
    P = np.ones((1, 1), dtype=complex)
    for _ in range(n):
        P = np.einsum("ia,jb->ijab", P, RAYS).reshape(P.shape[0] * 6, -1)
    return P


def lmin(M):
    return float(np.linalg.eigvalsh(M @ M.conj().T)[0]) if len(M) else 1.0


def inspan(P, idx):
    A = P[idx]
    U, sv, _ = np.linalg.svd(A.T, full_matrices=False)
    r = int((sv > 1e-9).sum())
    Q = U[:, :r]
    res = np.linalg.norm(P.T - Q @ (Q.conj().T @ P.T), axis=0)
    return np.nonzero(res < 1e-8)[0], r


def greedy(P, cand, r):
    chosen = []
    for _ in range(r):
        best, bl = None, -1.0
        for c in cand:
            if c in chosen:
                continue
            l = lmin(P[chosen + [c]])
            if l > bl + 1e-12:
                best, bl = c, l
        if best is None or bl < 1e-12:
            break
        chosen.append(best)
    return chosen, lmin(P[chosen])


CLOSED = False  # if set, only closed lists (no other state of P in the span) count


def score(P, idx):
    cand, r = inspan(P, idx)
    if r < len(idx):
        return None
    if CLOSED:
        return (lmin(P[idx]), len(cand)) if len(cand) == len(idx) else None
    _, l = greedy(P, list(cand), r)
    return max(l, lmin(P[idx])), len(cand)


def anneal(P, k, steps, rng):
    N = P.shape[0]
    while True:
        idx = list(rng.choice(N, k, replace=False))
        s = score(P, idx)
        if s:
            break
    cur, best = s[0], (s[0], list(idx), s[1])
    for t in range(steps):
        T = 0.5 * (1 - t / steps) + 1e-3
        new = list(idx)
        new[rng.integers(k)] = int(rng.integers(N))
        if len(set(new)) < k:
            continue
        s = score(P, new)
        if not s:
            continue
        d = np.log2(cur) - np.log2(s[0])
        if d > 0 or rng.random() < np.exp(d / T):
            idx, cur = new, s[0]
            if cur < best[0]:
                best = (cur, list(idx), s[1])
    return best


def main():
    n, k0, k1, R, steps, seed = map(int, sys.argv[1:7])
    rng = np.random.default_rng(seed)
    if len(sys.argv) > 7 and sys.argv[7] == "all":
        from check_closed import stabilizer_states
        P = stabilizer_states(n)  # lists and in-span bases over all stabilizer states
    else:
        P = products(n)
    global CLOSED
    CLOSED = len(sys.argv) > 8 and sys.argv[8] == "closed"
    k1 = min(k1, 2 ** n - 1)
    for k in range(k0, k1 + 1):
        b = min((anneal(P, k, steps, rng) for _ in range(R)), key=lambda x: x[0])
        ll = lmin(P[b[1]])
        print(f"n={n} k={k} inspan_best_log2={-np.log2(b[0]):.3f} "
              f"list_log2={-np.log2(ll):.3f} n_inspan={b[2]} list={b[1]}",
              flush=True)


if __name__ == "__main__":
    main()
