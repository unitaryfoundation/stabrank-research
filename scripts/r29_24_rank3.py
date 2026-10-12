"""Round 29 route 24 (referee of S0183/S0184): a_max(V) <= 2 on random 3-dim stabilizer spans.
States are sampled with a bias towards the deep-web shapes of S0184: same flat, nested
(subflat of a common flat), split halves, triangles of cosets, and phase ratios
(-1)^l, i^l, (-1)^q, tau / conj(tau).  Exact via r26_04_amax.sigma_and_amax.
Usage: uv run --with numpy python scripts/r29_24_rank3.py N_SAMPLES SEED"""
import random
import sys
import numpy as np
from r26_04_amax import sigma_and_amax, is_stabilizer


def rand_flat(n, rng, base=None, dim=None):
    """returns (x0, dirs) of an affine flat; inside base flat if given."""
    if base is None:
        x0, pool = rng.randrange(1 << n), [1 << i for i in range(n)]
    else:
        bx0, bdirs = base
        x0 = bx0
        for d in bdirs:
            if rng.random() < 0.5:
                x0 ^= d
        pool = bdirs
    k = len(pool) if dim is None else dim
    # random k-dim subspace of span(pool) via random combinations, kept if independent
    dirs, lead = [], {}
    tries = 0
    while len(dirs) < k and tries < 200:
        tries += 1
        d = 0
        for p in pool:
            if rng.random() < 0.5:
                d ^= p
        r = d
        while r:
            hb = r.bit_length() - 1
            if hb in lead:
                r ^= lead[hb]
            else:
                lead[hb] = r
                dirs.append(d)
                break
    return x0, dirs


def coords(x, x0, dirs):
    """solve x = x0 + sum y_j dirs_j over F2; None if x not in the flat."""
    r, y = x ^ x0, 0
    basis = []  # (lead bit, vector, mask of dirs)
    for j, d in enumerate(dirs):
        v, m = d, 1 << j
        for hb, bv, bm in basis:
            if (v >> hb) & 1:
                v, m = v ^ bv, m ^ bm
        if v:
            basis.append((v.bit_length() - 1, v, m))
    for hb, bv, bm in basis:
        if (r >> hb) & 1:
            r, y = r ^ bv, y ^ bm
    return None if r else y


def rand_phase(k, rng):
    a = [rng.randrange(4) for _ in range(k)]
    b = {(j, l): rng.randrange(2) for j in range(k) for l in range(j + 1, k)}
    c = rng.randrange(4)

    def f(y):
        bits = [j for j in range(k) if (y >> j) & 1]
        return (c + sum(a[j] for j in bits)
                + 2 * sum(b[(j, l)] for j in bits for l in bits if j < l)) % 4
    return f


def state(n, fl, ph):
    x0, dirs = fl
    out = np.full(1 << n, -1, dtype=np.int64)
    for x in range(1 << n):
        y = coords(x, x0, dirs)
        if y is not None:
            out[x] = ph(x, y) % 4
    return out


def amb_phase(n, rng, lin=True, quad=True):
    """ambient Clifford phase x -> c + sum a_i x_i + 2 sum b_ij x_i x_j (mod 4)."""
    a = [rng.randrange(4) if lin else 2 * rng.randrange(2) for _ in range(n)]
    b = [(i, j) for i in range(n) for j in range(i + 1, n) if quad and rng.random() < 0.4]
    c = rng.randrange(4)
    return lambda x, y=None: (c + sum(a[i] for i in range(n) if (x >> i) & 1)
                              + 2 * sum(((x >> i) & (x >> j)) & 1 for i, j in b)) % 4


def coord_phase(k, rng):
    f = rand_phase(k, rng)
    return lambda x, y: f(y)


def affine_bit(n, rng):
    m, c = rng.randrange(1, 1 << n), rng.randrange(2)
    return lambda x: (bin(x & m).count("1") + c) % 2


def sample(n, rng):
    mode = rng.randrange(8)
    A = rand_flat(n, rng, dim=rng.randint(1, n))
    x0, dirs = A
    k = len(dirs)
    P = lambda: amb_phase(n, rng) if rng.random() < 0.5 else coord_phase(k, rng)
    if mode == 0:
        fl = [rand_flat(n, rng, dim=rng.randint(0, n)) for _ in range(3)]
        ph = [amb_phase(n, rng) for _ in range(3)]
    elif mode == 1:
        fl, ph = [A] * 3, [P() for _ in range(3)]
    elif mode == 2:  # T1: 1, tau, conj(tau)
        b, t = P(), P()
        fl = [A] * 3
        ph = [b, lambda x, y: b(x, y) + t(x, y), lambda x, y: b(x, y) - t(x, y)]
    elif mode == 3:  # T2: 1, (-1)^l, i^l (-1)^q'
        b, l, q = P(), affine_bit(n, rng), amb_phase(n, rng, lin=False)
        fl = [A] * 3
        ph = [b, lambda x, y: b(x, y) + 2 * l(x), lambda x, y: b(x, y) + l(x) + q(x)]
    elif mode == 4:  # b': A3 inside A, ratio constant off A3 or generic
        A3 = rand_flat(n, rng, base=A, dim=max(0, k - rng.choice([1, 2, 3])))
        S3 = {x for x in range(1 << n) if coords(x, *A3) is not None}
        b, g = P(), P()
        if rng.random() < 0.7:
            ph2 = lambda x, y: b(x, y) + (g(x, y) if x in S3 else 0)
        else:
            ph2 = lambda x, y: b(x, y) + g(x, y)
        fl, ph = [A, A, A3], [b, ph2, amb_phase(n, rng)]
    elif mode == 5 and k >= 1:  # H: split into complementary halves
        h0, h1 = (x0, dirs[1:]), (x0 ^ dirs[0], dirs[1:])
        fl, ph = [h0, A, h1], [P(), P(), P()]
    elif mode == 6 and k >= 2:  # triangle of cosets
        a, bb, D = dirs[0], dirs[1], dirs[2:]
        fl = [(x0, D + [a]), (x0, D + [bb]), (x0 ^ a, D + [a ^ bb])]
        ph = [amb_phase(n, rng) for _ in range(3)]
    else:  # three random subflats of A
        fl = [rand_flat(n, rng, base=A, dim=rng.randint(0, k)) for _ in range(3)]
        ph = [amb_phase(n, rng) for _ in range(3)]
    sts = [state(n, f, p) for f, p in zip(fl, ph)]
    for s in sts:
        sup = [x for x in range(1 << n) if s[x] >= 0]
        if not is_stabilizer(sup, {x: int(s[x]) for x in sup}):
            return mode, None
    return mode, sts


def exceptional(sts):
    """True iff the triple is, up to relabeling, (c) of type T1/T2 or (b') with the ratio
    constant off the small flat: the only shapes allowed presented depth >= 3 (S0183 proof)."""
    sup = [frozenset(x for x in range(len(s)) if s[x] >= 0) for s in sts]
    perms = [(0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (1, 0, 2), (2, 1, 0)]
    for p, q, r in perms:
        a, b, c = sts[p], sts[q], sts[r]
        if sup[p] == sup[q] == sup[r]:
            pts = sorted(sup[p])
            t = [(b[x] - a[x]) % 4 for x in pts]
            u = [(c[x] - a[x]) % 4 for x in pts]
            t = [(v - t[0]) % 4 for v in t]
            u = [(v - u[0]) % 4 for v in u]
            if all((tv + uv) % 4 == 0 for tv, uv in zip(t, u)) and len(set(t)) >= 3:
                return "T1"
            if set(t) <= {0, 2} and all((uv % 2) == (tv // 2) for tv, uv in zip(t, u)):
                return "T2"
        elif sup[p] == sup[q] and sup[r] < sup[p]:
            off = [x for x in sup[p] if x not in sup[r]]
            if len({(b[x] - a[x]) % 4 for x in off}) == 1:
                return "b'"
    return None


if __name__ == "__main__":
    N, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    stats = {}
    worst = 0
    for it in range(N):
        n = rng.choice([3, 4, 5])
        mode, sts = sample(n, rng)
        if sts is None:
            continue
        try:
            r = sigma_and_amax(sts)
        except ValueError:
            continue
        key = (n, mode)
        st = stats.setdefault(key, [0, 0, 0, {}])
        st[0] += 1
        st[1] = max(st[1], r["amax"])
        pres = max(r["exps_B"]) if r["exps_B"] else 0
        st[2] = max(st[2], pres)
        st[3][pres] = st[3].get(pres, 0) + 1
        worst = max(worst, r["amax"])
        assert r["amax"] <= 2, ("COUNTEREXAMPLE", n, mode, [list(s) for s in sts], r)
        if pres >= 3:
            ex = exceptional(sts)
            assert ex is not None, ("UNCLASSIFIED DEEP", n, mode, [list(s) for s in sts], r)
            stats.setdefault("exc", {}).setdefault(ex, 0)
            stats["exc"][ex] += 1
    exc = stats.pop("exc", {})
    print("presented depth >= 3 occurrences by exceptional shape:", exc)
    for key in sorted(stats):
        c, am, pr, h = stats[key]
        print("n=%d mode=%d spans=%d max a_max=%d max presented=%d presented hist=%s"
              % (key + (c, am, pr, dict(sorted(h.items())))))
    print("total spans:", sum(v[0] for v in stats.values()), " max a_max overall:", worst)
