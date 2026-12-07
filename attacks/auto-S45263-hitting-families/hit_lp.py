"""Subcube extent of zero sets of hitting families, and a search for the worst families.

xi_sub(Z) = min (sum_k |alpha_k| sqrt|Q_k|)^2 / |Z| over 1_Z = sum_k alpha_k 1_{Q_k}, Q_k subcubes.
It is an upper bound on the stabilizer extent of |Z|^(-1/2) 1_Z. LP via scipy HiGHS.
A subcube is (mask, val): fixed coordinates = bits of mask, values val (val & ~mask = 0).
Usage: script <n> <cmax> <seed> <restarts> <steps>. Run from the repository root.
"""
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csc_matrix

n, CMAX, SEED, RESTARTS, STEPS = (int(a) for a in sys.argv[1:6])
MODE = int(sys.argv[6]) if len(sys.argv) > 6 else 0   # 0 random tiles, 1 packed near-tilings
N = 1 << n
rng = np.random.default_rng(SEED)
X = np.arange(N)


def cube_set(mask, val):
    return X[(X & mask) == val]


CUBES = [(m, v) for m in range(N) for v in range(N) if v & ~m == 0]
rows, cols = [], []
for k, (m, v) in enumerate(CUBES):
    pts = cube_set(m, v)
    rows += list(pts)
    cols += [k] * len(pts)
M = csc_matrix((np.ones(len(rows)), (rows, cols)), shape=(N, len(CUBES)))
W = np.array([np.sqrt(N >> bin(m).count("1")) for m, _ in CUBES])
A_EQ = csc_matrix(np.hstack([M.toarray(), -M.toarray()]))
COST = np.concatenate([W, W])


def xi_sub(z):
    """z: 0/1 vector of length N. Returns (xi_sub, dual witness y)."""
    r = linprog(COST, A_eq=A_EQ, b_eq=z.astype(float), bounds=(0, None), method="highs")
    if r.status != 0:
        return None, None
    return r.fun ** 2 / z.sum(), r.eqlin.marginals


def disjoint(t, s):
    (m1, v1), (m2, v2) = t, s
    c = m1 & m2
    return (v1 & c) != (v2 & c)


def random_tile():
    m = int(rng.integers(1, N))
    return m, int(rng.integers(0, N)) & m


def zero_set(tiles):
    z = np.ones(N, int)
    for m, v in tiles:
        z[cube_set(m, v)] = 0
    return z


def grow(tiles, k):
    """Free fixed coordinates of tile k while it stays disjoint from the others."""
    m, v = tiles[k]
    for j in rng.permutation(n):
        b = 1 << j
        if m & b and bin(m).count("1") > 1:
            t = (m & ~b, v & ~b)
            if all(disjoint(t, s) for i, s in enumerate(tiles) if i != k):
                m, v = t
    tiles[k] = (m, v)
    return tiles


def packed_family(c):
    """Greedy near-tiling: add the largest of many random disjoint tiles, then grow all tiles."""
    tiles = []
    for _ in range(c):
        cands = [random_tile() for _ in range(300)]
        cands = [t for t in cands if all(disjoint(t, s) for s in tiles)]
        if not cands:
            break
        tiles.append(min(cands, key=lambda t: bin(t[0]).count("1")))
        for k in range(len(tiles)):
            tiles = grow(tiles, k)
    if len(tiles) == c and zero_set(tiles).sum() == 0:
        tiles[-1] = (N - 1, int(rng.integers(N)))
        if any(not disjoint(tiles[-1], s) for s in tiles[:-1]):
            return []
    return tiles


def random_family(c):
    if MODE == 1:
        return packed_family(c)
    tiles = []
    for _ in range(400):
        if len(tiles) == c:
            break
        t = random_tile()
        if all(disjoint(t, s) for s in tiles):
            tiles.append(t)
    return tiles


def score(tiles):
    z = zero_set(tiles)
    if z.sum() == 0:
        return -1.0
    x, _ = xi_sub(z)
    return -1.0 if x is None else x


def climb(c):
    best, bs = None, -1.0
    for _ in range(RESTARTS):
        t = random_family(c)
        if len(t) < c:
            continue
        s = score(t)
        for _ in range(STEPS):
            u = list(t)
            k = int(rng.integers(c))
            u[k] = random_tile()
            if MODE == 1 and all(disjoint(u[k], s) for i, s in enumerate(u) if i != k):
                u = grow(u, k)
            if any(not disjoint(u[i], u[j]) for i in range(c) for j in range(i)):
                continue
            su = score(u)
            if su >= s:
                t, s = u, su
        if s > bs:
            best, bs = t, s
    return best, bs


def fmt(tiles):
    out = []
    for m, v in tiles:
        out.append("".join("*" if not (m >> (n - 1 - i)) & 1 else str((v >> (n - 1 - i)) & 1)
                           for i in range(n)))
    return " ".join(out)


if __name__ == "__main__":
    for c in range(1, CMAX + 1):
        t, s = climb(c)
        if t is None:
            print(f"c={c}: no family", flush=True)
            continue
        print(f"c={c}: xi_sub={s:.4f} |Z|={zero_set(t).sum()} tiles {fmt(t)}", flush=True)
    print("done", flush=True)
