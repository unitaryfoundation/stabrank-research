"""Search for t=2 coset-family decompositions of e(P), P=|x|/8, on n=2m qubits:
   e(P) = G_1 + G_2,  G_i  L_i-cosetwise stabilizer,  L_1 cap L_2 = M = pairing subspace {(u,u)},
   L_i = M + {(0,w): w in W_i},  W_1 (+) W_2 = F_2^m.
Terms: 2^{dim W_2} (cosets of L_1) + 2^{dim W_1} (cosets of L_2).
Coordinates x = (u, u+w).  Coset of L_1 indexed by w_2 in W_2: points (u, u+w_1+w_2), w_1 in W_1.
Method: enumerate quadratic phases on each L_1-coset (parametrised by (u,y), w_1 = Y y) whose restriction to
every M-coset has normalised overlap >= 1/2 with F|_{M-coset}; same for L_2; then solve the linear system
over all candidate tuples.  Run: uv run --with numpy python -u scripts/search_t2_cosets.py
"""
import itertools, sys
import numpy as np


def vecs(d):
    return np.array(list(itertools.product([0, 1], repeat=d)), dtype=np.int64)


def quad_phases(d):
    """all i^{a.z}(-1)^{q(z)}, a in Z_4^d, q quadratic (no linear/const, absorbed in a). returns (N, 2^d)."""
    Z = vecs(d)
    pairs = list(itertools.combinations(range(d), 2))
    A = np.array(list(itertools.product(range(4), repeat=d)), dtype=np.int64)  # (4^d, d)
    lin = 1j ** ((A @ Z.T) % 4)  # (4^d, 2^d)
    Q = np.array(list(itertools.product([0, 1], repeat=len(pairs))), dtype=np.int64)  # (2^C, C)
    if len(pairs):
        M = np.array([Z[:, i] * Z[:, j] for (i, j) in pairs]).T  # (2^d, C)
        quad = (-1.0) ** ((Q @ M.T) % 2)  # (2^C, 2^d)
    else:
        quad = np.ones((1, 2 ** d))
    return (lin[:, None, :] * quad[None, :, :]).reshape(-1, 2 ** d)


def F_of(x):  # x: (..., n) bits
    return np.exp(2j * np.pi * x.sum(axis=-1) / 8)


def candidates(m, Wbasis_this, Wbasis_other, w_other_list, thresh=None):
    """For each coset (indexed by w_other in the other W), list quadratic phases on the coset
    {(u, u + Y y + w_other)} (parametrised by z=(u,y) in F_2^{m+d}) passing the M-coset overlap filter."""
    d = len(Wbasis_this)
    U = vecs(m)
    Y = vecs(d) if d else np.zeros((1, 0), dtype=np.int64)
    Ph = quad_phases(m + d)  # (N, 2^{m+d}); index of z=(u,y) is u-major? vecs order: itertools.product over m+d bits: (u bits, y bits)
    out = {}
    for w_other in w_other_list:
        # points of the coset, in z order
        pts = []
        Fvals = np.zeros(2 ** (m + d), dtype=complex)
        Fres = []  # F restricted per M-coset (per y)
        for zi, z in enumerate(vecs(m + d)):
            u, y = z[:m], z[m:]
            w1 = (y @ np.array(Wbasis_this)) % 2 if d else np.zeros(m, dtype=np.int64)
            w = (w1 + w_other) % 2
            x = np.concatenate([u, (u + w) % 2])
            Fvals[zi] = F_of(x)
        # M-coset blocks: z with fixed y -> contiguous? z order is (u,y) with y least significant -> not contiguous; build index sets
        Zall = vecs(m + d)
        ok = np.ones(len(Ph), dtype=bool)
        for y in (Y if d else [np.zeros(0, dtype=np.int64)]):
            idx = np.nonzero((Zall[:, m:] == y).all(axis=1))[0]
            ov = np.abs(Ph[:, idx] @ np.conj(Fvals[idx])) / len(idx)
            ok &= (np.abs(ov - 2 ** -0.5) < 1e-6) | (np.abs(ov - 1) < 1e-6)  # full-support dependent triples: overlap 2^{-1/2} or 1
        out[tuple(w_other)] = (Ph[ok], Fvals, np.nonzero(ok)[0])
    return out


def search(m, W1, W2, verbose=True):
    d1, d2 = len(W1), len(W2)
    W1v = [np.array(v) for v in W1]; W2v = [np.array(v) for v in W2]
    W1list = [((np.array(y) @ np.array(W1)) % 2) if d1 else np.zeros(m, dtype=np.int64) for y in vecs(d1)]
    W2list = [((np.array(y) @ np.array(W2)) % 2) if d2 else np.zeros(m, dtype=np.int64) for y in vecs(d2)]
    C1 = candidates(m, W1, W2, W2list)  # L_1-cosets indexed by w_2
    C2 = candidates(m, W2, W1, W1list)  # L_2-cosets indexed by w_1
    counts1 = [len(C1[tuple(w)][0]) for w in W2list]; counts2 = [len(C2[tuple(w)][0]) for w in W1list]
    if verbose:
        print(f"m={m} W1={W1} W2={W2}: candidates per L1-coset {counts1}, per L2-coset {counts2}")
    total = float(np.prod([float(c) for c in counts1 + counts2]))
    if total == 0:
        print("   -> no candidates: no t=2 decomposition of this shape"); return False
    if total > 5e6:
        print(f"   -> {total:.2e} combinations, skipping exhaustive solve"); return None
    # build global vectors on F_2^n indexed by x
    n = 2 * m
    X = vecs(n); xindex = {tuple(x): i for i, x in enumerate(X)}
    Ftot = F_of(X)
    def embed(m_, Wthis, w_other, phase_vec):
        d = len(Wthis); v = np.zeros(2 ** n, dtype=complex)
        for zi, z in enumerate(vecs(m_ + d)):
            u, y = z[:m_], z[m_:]
            w1 = (y @ np.array(Wthis)) % 2 if d else np.zeros(m_, dtype=np.int64)
            x = np.concatenate([u, (u + (w1 + w_other) % 2) % 2])
            v[xindex[tuple(x)]] = phase_vec[zi]
        return v
    emb1 = {tuple(w): [embed(m, W1, w, p) for p in C1[tuple(w)][0]] for w in W2list}
    emb2 = {tuple(w): [embed(m, W2, w, p) for p in C2[tuple(w)][0]] for w in W1list}
    found = 0
    for choice1 in itertools.product(*[range(len(emb1[tuple(w)])) for w in W2list]):
        cols1 = [emb1[tuple(w)][c] for w, c in zip(W2list, choice1)]
        for choice2 in itertools.product(*[range(len(emb2[tuple(w)])) for w in W1list]):
            cols = np.stack(cols1 + [emb2[tuple(w)][c] for w, c in zip(W1list, choice2)], axis=1)
            coef, res, rk, _ = np.linalg.lstsq(cols, Ftot, rcond=None)
            if np.linalg.norm(cols @ coef - Ftot) < 1e-8:
                found += 1
                if found <= 2:
                    print("   FOUND decomposition; coefficients", np.round(coef, 4))
    print(f"   -> {found} solutions among {total} combinations")
    return found > 0


if __name__ == "__main__":
    print("== n=4 (m=2): all pairs of complementary 1-dim W1, W2")
    lines = [[1, 0], [0, 1], [1, 1]]
    for a in lines:
        for b in lines:
            if a != b:
                search(2, [a], [b])
    print("== n=6 (m=3): dim W1=1, dim W2=2, orbit representatives")
    for v in ([1, 0, 0], [1, 1, 0], [1, 1, 1]):
        for W2 in ([[0, 1, 0], [0, 0, 1]], [[1, 1, 0], [0, 0, 1]], [[0, 1, 0], [1, 0, 1]], [[1, 1, 0], [1, 0, 1]], [[1, 0, 0], [0, 1, 0]], [[1, 0, 0], [0, 0, 1]], [[0, 1, 1], [1, 0, 0]]):
            # check complementarity: v not in span(W2)
            span = {tuple(((np.array(c) @ np.array(W2)) % 2)) for c in vecs(2)}
            if tuple(v) in span:
                continue
            search(3, [v], W2)
