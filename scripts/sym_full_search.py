"""R6: search for small stabilizer spanning sets of Sym_m in the full cube.

Dictionary: for EVERY set partition of [m] into at most 2 blocks (and, optionally,
into 3 blocks), all block-symmetric stabilizer states
   prod_j i^{a_j n_j} (-1)^{c_j binom(n_j,2)} prod_{j<l} (-1)^{e_jl n_j n_l} 1_A
with A an invariant affine support.  This strictly contains round 5's dictionary
(tensor products of symmetric stabilizer states over the blocks).

Target: phi_z^{tensor m}(x) = z^{|x|} for generic z; by R6 Theorem C its exact
stabilizer rank is S(m).
"""
import itertools, sys, math
import numpy as np

def block_states(m, blocks):
    """blocks = list of bitmasks partitioning [m]. Return deduped cube vectors."""
    t = len(blocks)
    N = 1 << m
    x = np.arange(N)
    n = [np.zeros(N, dtype=np.int64) for _ in range(t)]
    for j, B in enumerate(blocks):
        for i in range(m):
            if (B >> i) & 1:
                n[j] += (x >> i) & 1
    sizes = [bin(B).count('1') for B in blocks]
    pairs = list(itertools.combinations(range(t), 2))
    # phases
    ph = []
    for a in itertools.product(range(4), repeat=t):
        for c in itertools.product(range(2), repeat=t):
            for e in itertools.product(range(2), repeat=len(pairs)):
                q = np.zeros(N, dtype=np.int64)
                for j in range(t):
                    q += a[j] * n[j] + 2 * c[j] * (n[j] * (n[j] - 1) // 2)
                for p, (i1, i2) in enumerate(pairs):
                    q += 2 * e[p] * n[i1] * n[i2]
                ph.append(np.exp(1j * np.pi / 2 * (q % 4)))
    P = np.array(ph)                                   # nph x N
    # supports
    masks = []
    for modes in itertools.product(['f', '0', 'b'], repeat=t):
        base = np.ones(N, dtype=bool)
        for j in range(t):
            if modes[j] == '0':
                base &= (n[j] == 0)
            elif modes[j] == 'b':
                base &= (n[j] == sizes[j])
        if not base.any():
            continue
        free = [j for j in range(t) if modes[j] == 'f']
        vecs = [v for v in itertools.product([0, 1], repeat=len(free)) if any(v)]
        for k in range(0, min(len(free), 2) + 1):
            for combo in itertools.combinations(vecs, k):
                for eps in itertools.product([0, 1], repeat=k):
                    msk = base.copy()
                    for v, ep in zip(combo, eps):
                        par = np.zeros(N, dtype=np.int64)
                        for i, j in enumerate(free):
                            if v[i]:
                                par += n[j]
                        msk &= (par % 2 == ep)
                    if msk.any():
                        masks.append(msk)
    out = {}
    for msk in masks:
        V = P * msk
        idx = np.argmax(np.abs(V) > 1e-12, axis=1)
        lead = V[np.arange(V.shape[0]), idx]
        V = V / lead[:, None]
        R = np.round(np.concatenate([V.real, V.imag], axis=1), 5) + 0.0
        for row, vec in zip(R, V):
            out.setdefault(row.tobytes(), vec)
    return list(out.values())


def build(m, maxblocks=2):
    D = {}
    full = (1 << m) - 1
    parts = [[full]]
    for A in range(1, 1 << (m - 1)):        # subsets containing qubit m-1 excluded -> canonical
        B = full ^ A
        if A == 0 or B == 0:
            continue
        parts.append([A, B])
    if maxblocks >= 3:
        seen = set()
        for A in range(1, 1 << (m - 1)):
            rest = full ^ A
            sub = rest
            while sub:
                C = rest ^ sub
                if sub and C:
                    key = tuple(sorted([A, sub, C]))
                    if key not in seen:
                        seen.add(key)
                        parts.append(list(key))
                sub = (sub - 1) & rest
    for blocks in parts:
        for v in block_states(m, blocks):
            idx = int(np.argmax(np.abs(v) > 1e-12))
            w = v / v[idx]
            key = np.round(np.concatenate([w.real, w.imag]), 5).tobytes()
            D.setdefault(key, w)
    return np.array(list(D.values())).T


def resid(D, cols, y):
    A = D[:, cols]
    c, *_ = np.linalg.lstsq(A, y, rcond=None)
    return np.linalg.norm(A @ c - y)


def greedy(D, y, rng, jitter=0.0, tol=1e-8):
    norms = np.linalg.norm(D, axis=0)
    cols, r = [], y.copy()
    for _ in range(D.shape[1]):
        if np.linalg.norm(r) < tol:
            break
        sc = np.abs(D.conj().T @ r) / norms
        if jitter:
            sc = sc * (1 + jitter * rng.standard_normal(len(sc)))
        for c in cols:
            sc[c] = -1
        cols.append(int(np.argmax(sc)))
        A = D[:, cols]
        coef, *_ = np.linalg.lstsq(A, y, rcond=None)
        r = y - A @ coef
    return cols if np.linalg.norm(r) < tol else None


def prune(D, cols, y, tol=1e-8):
    cols = list(cols)
    ch = True
    while ch:
        ch = False
        for c in list(cols):
            rest = [q for q in cols if q != c]
            if rest and resid(D, rest, y) < tol:
                cols, ch = rest, True
    return cols


def run(m, maxblocks=2, restarts=30, seed=1, ndrop=2):
    rng = np.random.default_rng(seed)
    D = build(m, maxblocks)
    x = np.arange(1 << m)
    wt = np.array([bin(int(i)).count('1') for i in x])
    z = 0.31415926535 + 0.2718281828j
    y = (z ** wt).astype(complex)
    print(f"m={m} dict={D.shape[1]}", flush=True)
    best = None
    for it in range(restarts):
        cols = greedy(D, y, rng, 0.0 if it == 0 else 0.4)
        if cols is None:
            continue
        cols = prune(D, cols, y)
        for _ in range(60):
            if len(cols) <= ndrop:
                break
            drop = rng.choice(len(cols), size=ndrop, replace=False)
            keep = [c for i, c in enumerate(cols) if i not in drop]
            A = D[:, keep]
            coef, *_ = np.linalg.lstsq(A, y, rcond=None)
            sub = greedy(D, y - A @ coef, rng, 0.35)
            if sub is None:
                continue
            cand = prune(D, list(dict.fromkeys(keep + sub)), y)
            if len(cand) < len(cols):
                cols = cand
        if best is None or len(cols) < len(best):
            best = cols
            print(f"  it={it} r={len(best)} log2/m={math.log2(len(best))/m:.4f}", flush=True)
    return best, D, y


if __name__ == '__main__':
    m = int(sys.argv[1])
    mb = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    rs = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    best, D, y = run(m, mb, rs)
    print(f"RESULT m={m} maxblocks={mb} S(m)<={len(best)} "
          f"log2/m={math.log2(len(best))/m:.4f} resid={resid(D,best,y):.2e}")
    np.save(f'/tmp/sym_best_m{m}_b{mb}.npy', D[:, best])
