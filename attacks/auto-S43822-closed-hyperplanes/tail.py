"""Extend a closed base list by one level state per qubit and certify closedness.

Convention here: qubit j is bit j-1 (least significant first), so the face
F_d = {x : x_j = 0 for j > d} is the index range [0, 2^d).

Level lemma (README, section 02). Let V = span(list) inside F_{d-1}, with only
the list's stabilizer rays. Add e = (|0>_d g + |1>_d r Z^beta g)/sqrt2 with g a
unit full-support stabilizer state on qubits 1..d-1. Then the stabilizer rays
of V + Ce are the list's and e, unless g lies in V or (u Z^b - 1) g lies in V
for some u in {1,i,-1,-i}, b in F_2^{d-1}, (u,b) != (1,0).

Usage: tail.py base.npy n_base m seed
base.npy: rows = closed base list on n_base qubits in the MSB convention of
nested.py (qubit 1 most significant); the last row must be |0...0>.
"""
import sys

import numpy as np

TOL = 1e-9
IPOW = np.array([1, 1j, -1, -1j])


def bitrev_perm(n):
    i = np.arange(2 ** n)
    r = np.zeros_like(i)
    for b in range(n):
        r |= ((i >> b) & 1) << (n - 1 - b)
    return r


def zsign(b, d):
    """(-1)^{b.x} on F_2^d, b an int bitmask."""
    x = np.arange(2 ** d)
    par = np.zeros(2 ** d, dtype=np.int64)
    t = x & b
    while np.any(t):
        par ^= t & 1
        t >>= 1
    return 1 - 2 * par


def basis(L):
    U, s, _ = np.linalg.svd(L.T, full_matrices=False)
    return U[:, s > 1e-9]


def resid(U, V):
    """Distances of the columns of V to span(U)."""
    return np.linalg.norm(V - U @ (U.conj().T @ V), axis=0)


def extend_row(g, j, target, rng):
    """g: unit full-support state on qubits 1..j-1 (length 2^{j-1}).
    Return a random extension to qubit j orthogonal to target (length 2^j)."""
    n = j - 1
    opts = []
    for l in range(2):
        for qd in range(2):
            for col in range(2 ** n):
                ph = IPOW[l] * (-1) ** qd * zsign(col, n)
                h = np.concatenate([g, ph * g]) / np.sqrt(2)
                if target is None or abs(np.vdot(target, h)) < TOL:
                    opts.append(h)
    return opts[rng.integers(len(opts))] if opts else None


def main():
    path, nb, m, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = np.random.default_rng(seed)
    B = np.load(path)[:, bitrev_perm(nb)]
    E = [v for v in B[:-1]]
    s0 = B[-1]
    assert abs(s0[0] - 1) < 1e-12
    # candidates for g on the base face: full-support nb-qubit states orthogonal to all base E
    cands = []
    for _ in range(200000):
        l = rng.integers(2, size=nb)
        Q = np.triu(rng.integers(2, size=(nb, nb)))
        x = (np.arange(2 ** nb)[:, None] >> np.arange(nb)) & 1
        ex = (x @ l + 2 * np.einsum("ai,ij,aj->a", x, Q, x)) % 4
        g = IPOW[ex] / 2 ** (nb / 2)
        if all(abs(np.vdot(e, g)) < TOL for e in E):
            cands.append(g)
            if len(cands) >= 50:
                break
    print(f"base: {len(B)} states on {nb} qubits; {len(cands)} orthogonal seeds g", flush=True)
    if not cands:
        return
    tail = []  # (level d, g) with e_d = (g, r Z^beta g)/sqrt2
    for d in range(nb + 1, m + 1):
        D = 2 ** (d - 1)
        # list so far, padded to F_{d-1}
        Ls = [np.concatenate([v, np.zeros(D - len(v))]) for v in E + [s0]]
        Ls += [np.concatenate([e, np.zeros(D - len(e))]) for e in tail]
        U = basis(np.array(Ls))
        ok = False
        for attempt in range(400):
            g = cands[rng.integers(len(cands))]
            # extend g row by row through the tail levels so g stays orthogonal to them
            for j, e in enumerate(tail):
                jj = nb + 1 + j
                g = extend_row(g, jj, e, rng)
                if g is None:
                    break
            if g is None:
                continue
            # derived vectors (u Z^b - 1) g and g itself
            bad = resid(U, g[:, None])[0] < 1e-7
            for b in range(D):
                z = zsign(b, d - 1)
                Vs = np.stack([(u * z - 1) * g for u in IPOW if not (b == 0 and u == 1)], 1)
                if np.any(resid(U, Vs) < 1e-7):
                    bad = True
                    break
            if bad:
                continue
            r = IPOW[rng.integers(4)]
            beta = int(rng.integers(D))
            e = np.concatenate([g, r * zsign(beta, d - 1) * g]) / np.sqrt(2)
            tail.append(e)
            ok = True
            break
        if not ok:
            print(f"level {d}: no admissible g found", flush=True)
            return
        Lfull = [np.concatenate([v, np.zeros(2 ** d - len(v))]) for v in E + tail + [s0]]
        L = np.array(Lfull)
        G = L.conj() @ L.T
        lam = np.linalg.eigvalsh(G)[0]
        offd = np.abs(G - np.diag(np.diag(G)))[:-1, :-1].max()
        k = len(L)
        print(f"level {d}: k={k} lambda_min={lam:.6g} log2(1/lam)={-np.log2(lam):.3f} "
              f"exponent={-np.log2(lam) / np.log2(k):.3f} max|<e|e'>|={offd:.2e}", flush=True)


if __name__ == "__main__":
    main()
