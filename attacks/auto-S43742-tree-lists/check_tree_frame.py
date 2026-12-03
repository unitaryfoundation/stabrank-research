"""Numerical check of Lemma A (laminar Gram floor) and Theorem C (tree frames).

Run: uv run python attacks/auto-S43742-tree-lists/check_tree_frame.py
Exact arithmetic is not used; eigenvalues are floating point (numpy).
"""
import itertools
import random

import numpy as np


def random_tree(n, rng, p_stop=0.25, max_depth=None):
    """All nodes of a random decision tree on n bits, as tuples of (var, val)."""
    max_depth = n if max_depth is None else max_depth
    nodes = []

    def grow(path):
        nodes.append(path)
        used = {v for v, _ in path}
        if len(used) == n or len(path) >= max_depth:
            return
        if path and rng.random() < p_stop:
            return
        v = rng.choice([j for j in range(n) if j not in used])
        grow(path + ((v, 0),))
        grow(path + ((v, 1),))

    grow(())
    return nodes


def cube_vector(path, n, char):
    """Unit vector: indicator of the subcube of `path`, times the character."""
    pts = np.array(list(itertools.product([0, 1], repeat=n)))
    ind = np.ones(len(pts), dtype=bool)
    for v, b in path:
        ind &= pts[:, v] == b
    phase = (1j) ** (pts @ char)
    vec = ind * phase
    return vec / np.linalg.norm(vec)


def lca(x, y):
    i = 0
    while i < len(x) and i < len(y) and x[i] == y[i]:
        i += 1
    return x[:i]


def tree_frame(U):
    """The frame N of Theorem C for a set U of tree nodes."""
    M = set(U)
    changed = True
    while changed:
        changed = False
        for x, y in itertools.combinations(list(M), 2):
            z = lca(x, y)
            if z not in M:
                M.add(z)
                changed = True
    parent = {}
    for x in M:
        anc = [y for y in M if len(y) < len(x) and x[: len(y)] == y]
        parent[x] = max(anc, key=len) if anc else None
    nchild = {x: 0 for x in M}
    for x in M:
        if parent[x] is not None:
            nchild[parent[x]] += 1
    assert max(nchild.values()) <= 2
    M2 = {x for x in M if nchild[x] == 2}
    N = {x for x in M if nchild[x] <= 1}
    for x in M:
        if parent[x] is not None:
            top = x[: len(parent[x]) + 1]
            if top not in M2:
                N.add(top)
    return M, N


def check_trees(trials=400, seed=1):
    rng = random.Random(seed)
    worst_frame, worst_list, worst_ratio, worst_size = 1.0, 1.0, 0.0, 0.0
    for _ in range(trials):
        n = rng.randint(3, 9)
        nodes = random_tree(n, rng, p_stop=rng.choice([0.1, 0.25, 0.5]))
        k = rng.randint(1, min(len(nodes), 14))
        U = rng.sample(nodes, k)
        char = np.array([rng.randint(0, 3) for _ in range(n)])
        _, N = tree_frame(U)
        N = sorted(N)
        assert len(N) <= max(1, 4 * k - 2)
        A = np.array([cube_vector(x, n, char) for x in N]).T
        B = np.array([cube_vector(x, n, char) for x in U]).T
        G = A.conj().T @ A
        lam = np.linalg.eigvalsh(G)[0]
        assert lam >= 1 / 6 - 1e-9, lam
        coef, *_ = np.linalg.lstsq(A, B, rcond=None)
        assert np.allclose(A @ coef, B, atol=1e-8)
        # extent of random vectors of the span, through the frame
        c = rng_normal(rng, k)
        v = B @ c
        a, *_ = np.linalg.lstsq(A, v, rcond=None)
        ratio = np.abs(a).sum() ** 2 / (np.linalg.norm(v) ** 2 * 6 * len(N))
        assert ratio <= 1 + 1e-9
        worst_frame = min(worst_frame, lam)
        worst_ratio = max(worst_ratio, ratio)
        worst_size = max(worst_size, len(N) / k)
        if np.linalg.matrix_rank(B) == k:
            worst_list = min(worst_list, np.linalg.eigvalsh(B.conj().T @ B)[0])
    print("trees: least frame eigenvalue", round(worst_frame, 4), "(bound 1/6)")
    print("trees: least eigenvalue of an independent list itself", worst_list)
    print("trees: largest l1^2 / (6 |N| ||v||^2)", round(worst_ratio, 4))
    print("trees: largest |N| / k", round(worst_size, 3), "(bound 4)")


def rng_normal(rng, k):
    return np.array([rng.gauss(0, 1) + 1j * rng.gauss(0, 1) for _ in range(k)])


def check_laminar(trials=400, seed=2):
    """Lemma A on random laminar families of subsets of a weighted ground set."""
    rng = random.Random(seed)
    worst = 10.0
    for _ in range(trials):
        m = rng.randint(4, 40)
        w = np.array([rng.random() + 0.01 for _ in range(m)])
        fam = []

        def grow(lo, hi):
            fam.append((lo, hi))
            if hi - lo < 2 or rng.random() < 0.2:
                return
            cuts = sorted(rng.sample(range(lo + 1, hi), min(hi - lo - 1, rng.randint(1, 3))))
            pieces = list(zip([lo] + cuts, cuts + [hi]))
            for a, b in pieces:
                if rng.random() < 0.7:
                    grow(a, b)

        grow(0, m)
        fam = sorted(set(fam))
        theta = 1.0
        for (lo, hi) in fam:
            inside = [(a, b) for (a, b) in fam if (a, b) != (lo, hi) and lo <= a and b <= hi]
            kids = [c for c in inside if not any(d != c and d[0] <= c[0] and c[1] <= d[1] for d in inside)]
            tot = w[lo:hi].sum()
            theta = min(theta, 1 - sum(w[a:b].sum() for a, b in kids) / tot)
        if theta <= 1e-6:
            continue
        V = np.zeros((m, len(fam)))
        for i, (lo, hi) in enumerate(fam):
            V[lo:hi, i] = np.sqrt(w[lo:hi]) / np.sqrt(w[lo:hi].sum())
        lam = np.linalg.eigvalsh(V.T @ V)[0]
        bound = theta / (4 - 2 * theta)
        assert lam >= bound - 1e-9, (lam, bound)
        worst = min(worst, lam / bound)
    print("laminar: least ratio lambda_min / (theta / (4 - 2 theta))", round(worst, 4))


if __name__ == "__main__":
    check_trees()
    check_laminar()
