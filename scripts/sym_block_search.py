"""R6: upper bounds on S(m) via block-symmetric stabilizer states.

By Theorem C (route R6), S(m) = chi(phi_z^{tensor m}) for generic z, where
phi_z = |0> + z|1>.  We look for decompositions of the single vector
z^{|x|} using stabilizer states that are invariant under S_{B_1} x ... x S_{B_t}
for a fixed ordered partition of [m] into blocks of sizes b_1..b_t.

Such a state is  prod_j i^{a_j n_j} (-1)^{c_j binom(n_j,2)} prod_{j<l} (-1)^{e_jl n_j n_l}
                 restricted to an invariant affine support,
with n_j = |x_{B_j}|.  All of these are genuine stabilizer states (Z_4-linear
phase + F_2-quadratic phase on an affine subspace).  Everything is computed on
the grid  prod_j {0..b_j}, which is a faithful encoding of the function on
F_2^m, so linear identities on the grid are exact identities of states.
"""
import itertools, sys
import numpy as np

def grid(bs):
    return list(itertools.product(*[range(b + 1) for b in bs]))

def supports(bs):
    """Yield (name, boolean mask over grid) for invariant affine supports."""
    G = grid(bs)
    t = len(bs)
    # per-block mode: free / zero / full
    for modes in itertools.product(['f', '0', 'b'], repeat=t):
        free = [j for j in range(t) if modes[j] == 'f']
        base = np.ones(len(G), dtype=bool)
        for idx, n in enumerate(G):
            for j in range(t):
                if modes[j] == '0' and n[j] != 0:
                    base[idx] = False
                if modes[j] == 'b' and n[j] != bs[j]:
                    base[idx] = False
        if not base.any():
            continue
        # affine parity conditions on the free blocks: subspace of functionals
        f = len(free)
        vecs = [v for v in itertools.product([0, 1], repeat=f) if any(v)]
        for k in range(0, min(f, 2) + 1):
            for combo in itertools.combinations(vecs, k):
                for eps in itertools.product([0, 1], repeat=k):
                    mask = base.copy()
                    for idx, n in enumerate(G):
                        if not mask[idx]:
                            continue
                        for v, e in zip(combo, eps):
                            if sum(v[i] * n[free[i]] for i in range(f)) % 2 != e:
                                mask[idx] = False
                                break
                    if mask.any():
                        yield (modes, combo, eps), mask

def dictionary(bs, cross=True):
    G = grid(bs)
    t = len(bs)
    pairs = list(itertools.combinations(range(t), 2))
    out, seen = [], {}
    ph = []
    for a in itertools.product(range(4), repeat=t):
        for c in itertools.product(range(2), repeat=t):
            for e in itertools.product(range(2) if cross else range(1), repeat=len(pairs)):
                v = np.empty(len(G), dtype=complex)
                for idx, n in enumerate(G):
                    q = sum(a[j] * n[j] for j in range(t))
                    q += 2 * sum(c[j] * (n[j] * (n[j] - 1) // 2) for j in range(t))
                    q += 2 * sum(e[p] * n[i] * n[k] for p, (i, k) in enumerate(pairs))
                    v[idx] = 1j ** (q % 4)
                ph.append(((a, c, e), v))
    for sname, mask in supports(bs):
        for pname, v in ph:
            w = v * mask
            nz = np.flatnonzero(np.abs(w) > 1e-12)
            if len(nz) == 0:
                continue
            wn = w / w[nz[0]]
            key = tuple(np.round(wn.real, 6)) + tuple(np.round(wn.imag, 6))
            if key in seen:
                continue
            seen[key] = 1
            out.append(wn)
    return np.array(out).T, G  # columns = dictionary vectors

def target(bs, z, G):
    return np.array([z ** sum(n) for n in G], dtype=complex)

def resid(D, cols, y):
    A = D[:, cols]
    c, *_ = np.linalg.lstsq(A, y, rcond=None)
    return np.linalg.norm(A @ c - y)

def greedy(D, y, rng, jitter=0.0, tol=1e-9):
    n = D.shape[1]
    norms = np.linalg.norm(D, axis=0)
    cols = []
    r = y.copy()
    for _ in range(n):
        if np.linalg.norm(r) < tol:
            break
        sc = np.abs(D.conj().T @ r) / norms
        if jitter:
            sc = sc * (1 + jitter * rng.standard_normal(n))
        for c in cols:
            sc[c] = -1
        j = int(np.argmax(sc))
        cols.append(j)
        A = D[:, cols]
        coef, *_ = np.linalg.lstsq(A, y, rcond=None)
        r = y - A @ coef
    return cols if np.linalg.norm(r) < tol else None

def prune(D, cols, y, tol=1e-9):
    cols = list(cols)
    changed = True
    while changed:
        changed = False
        for c in list(cols):
            rest = [x for x in cols if x != c]
            if rest and resid(D, rest, y) < tol:
                cols = rest
                changed = True
    return cols

def search(bs, z=None, restarts=40, seed=0, tol=1e-9, cross=True):
    rng = np.random.default_rng(seed)
    D, G = dictionary(bs, cross=cross)
    if z is None:
        z = 0.31415926535 + 0.2718281828j
    y = target(bs, z, G)
    best = None
    for it in range(restarts):
        cols = greedy(D, y, rng, jitter=0.0 if it == 0 else 0.35, tol=tol)
        if cols is None:
            continue
        cols = prune(D, cols, y, tol)
        # drop-2 local search
        for _ in range(30):
            if len(cols) < 3:
                break
            drop = rng.choice(len(cols), size=2, replace=False)
            keep = [c for i, c in enumerate(cols) if i not in drop]
            A = D[:, keep]
            coef, *_ = np.linalg.lstsq(A, y, rcond=None)
            r = y - A @ coef
            sub = greedy(D, r, rng, jitter=0.3, tol=tol)
            if sub is None:
                continue
            cand = prune(D, list(dict.fromkeys(keep + sub)), y, tol)
            if len(cand) < len(cols):
                cols = cand
        if best is None or len(cols) < len(best):
            best = cols
    return best, D, y, G

if __name__ == '__main__':
    bs = tuple(int(x) for x in sys.argv[1].split(','))
    rs = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    cross = (len(sys.argv) <= 3 or sys.argv[3] != 'nocross')
    best, D, y, G = search(bs, restarts=rs, cross=cross)
    m = sum(bs)
    if best is None:
        print(f"blocks={bs} m={m} dict={D.shape[1]}  NOT SPANNED")
    else:
        r = resid(D, best, y)
        import math
        print(f"blocks={bs} m={m} dict={D.shape[1]} cross={cross} "
              f"S(m)<={len(best)} resid={r:.2e} log2/m={math.log2(len(best))/m:.4f}")


def irls(D, y, rng, iters=60, eps0=1e-1, seed_w=None, tol=1e-9):
    """Sparse solve of D c = y by iteratively reweighted least norm."""
    n = D.shape[1]
    w = np.ones(n) if seed_w is None else seed_w
    eps = eps0
    c = None
    for _ in range(iters):
        Dw = D * w
        cw = np.linalg.pinv(Dw, rcond=1e-12) @ y
        c = cw * w
        a = np.abs(c)
        w = np.sqrt(a ** 2 + eps)
        eps = max(eps * 0.7, 1e-12)
    return c


def sparse_search(D, y, rng, rounds=40, tol=1e-9):
    n = D.shape[1]
    best = None
    for it in range(rounds):
        sw = None if it == 0 else np.exp(0.5 * rng.standard_normal(n))
        c = irls(D, y, rng, seed_w=sw)
        order = np.argsort(-np.abs(c))
        cols = []
        for j in order:
            cols.append(int(j))
            if resid(D, cols, y) < tol:
                break
        else:
            continue
        cols = prune(D, cols, y, tol)
        if best is None or len(cols) < len(best):
            best = cols
    return best


def dictionary_fast(bs, maxpar=None):
    """Vectorised block-symmetric stabilizer dictionary on the grid."""
    t = len(bs)
    if maxpar is None:
        maxpar = 2 if t <= 2 else 1
    G = np.array(grid(bs))
    N = len(G)
    n = [G[:, j].astype(np.int64) for j in range(t)]
    pairs = list(itertools.combinations(range(t), 2))
    rows = []
    for a in itertools.product(range(4), repeat=t):
        for c in itertools.product(range(2), repeat=t):
            for e in itertools.product(range(2), repeat=len(pairs)):
                q = np.zeros(N, dtype=np.int64)
                for j in range(t):
                    q += a[j] * n[j] + 2 * c[j] * (n[j] * (n[j] - 1) // 2)
                for p, (i1, i2) in enumerate(pairs):
                    q += 2 * e[p] * n[i1] * n[i2]
                rows.append(np.exp(1j * np.pi / 2 * (q % 4)))
    P = np.array(rows)
    masks = []
    for modes in itertools.product(['f', '0', 'b'], repeat=t):
        base = np.ones(N, dtype=bool)
        for j in range(t):
            if modes[j] == '0':
                base &= (n[j] == 0)
            elif modes[j] == 'b':
                base &= (n[j] == bs[j])
        if not base.any():
            continue
        free = [j for j in range(t) if modes[j] == 'f']
        vecs = [v for v in itertools.product([0, 1], repeat=len(free)) if any(v)]
        for k in range(0, min(len(free), maxpar) + 1):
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
        V = V / V[np.arange(V.shape[0]), idx][:, None]
        R = np.round(np.concatenate([V.real, V.imag], axis=1), 5) + 0.0
        U, ui = np.unique(R, axis=0, return_index=True)
        for r_, vv in zip(U, V[ui]):
            out.setdefault(r_.tobytes(), vv)
    return np.array(list(out.values())).T, [tuple(g) for g in G]
