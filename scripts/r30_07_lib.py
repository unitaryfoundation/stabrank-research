"""Round 30 route 07: shared routines for chi(D^7_2) on the even hyperplane E = F_2^6.

y in F_2^6 (int 0..63) <-> x = (y, parity(y)) in E subset F_2^7.  A functional is w in F_2^7
(7-bit int); its value at y is parity(w & x(y)).  A side (w, eps) is the 5-flat {w = eps} of E,
given affine coordinates z in F_2^5 (z bit k <-> basis vector k).  The target is
g(y) = 1 iff |x(y)| = 2.
"""
import itertools
import numpy as np


def pc(v):
    return bin(v).count("1")


def xof(y):
    return y | ((pc(y) & 1) << 6)


G6 = np.array([1 if pc(xof(y)) == 2 else 0 for y in range(64)], dtype=np.int64)


def wval(w, y):
    return pc(w & xof(y)) & 1


def side_points(w, eps):
    """Points of the side and an affine chart: list pts with pts[z] = point of chart z."""
    P = [y for y in range(64) if wval(w, y) == eps]
    p0, basis, span = P[0], [], {0}
    for p in P[1:]:
        v = p ^ p0
        if v not in span:
            basis.append(v)
            span |= {s ^ v for s in span}
        if len(basis) == 5:
            break
    pts = []
    for z in range(32):
        y = p0
        for k in range(5):
            if (z >> k) & 1:
                y ^= basis[k]
        pts.append(y)
    assert sorted(pts) == sorted(P)
    return pts


def perm7_on_y(perm):
    """perm: x-coordinate i -> perm[i] (0-based); returns the induced map on y (list)."""
    out = []
    for y in range(64):
        x, x2 = xof(y), 0
        for i in range(7):
            if (x >> i) & 1:
                x2 |= 1 << perm[i]
        out.append(x2 & 63)
    return out


def side_group(w):
    """All permutations of S_7 fixing the class of w (w or its complement), as maps on y."""
    comp = w ^ 127
    out = []
    for perm in itertools.permutations(range(7)):
        w2 = sum(1 << perm[i] for i in range(7) if (w >> i) & 1)
        if w2 in (w, comp):
            out.append(perm7_on_y(perm))
    return out


def side_gens(w):
    """Transpositions of S_7 inside the blocks of w (they generate the class stabilizer)."""
    blocks = [[i for i in range(7) if (w >> i) & 1], [i for i in range(7) if not (w >> i) & 1]]
    if len(blocks[0]) * 2 == 7:
        raise ValueError
    out = []
    for bl in blocks:
        for a, b in zip(bl, bl[1:]):
            perm = list(range(7))
            perm[a], perm[b] = b, a
            out.append(perm7_on_y(perm))
    return out


PR = 1000000009                                          # prime, = 1 mod 4
IM = next(c for c in (pow(g, (PR - 1) // 4, PR) for g in range(2, 100)) if c * c % PR == PR - 1)


def to_mod(Z):
    re = np.rint(Z.real).astype(np.int64) % PR
    im = np.rint(Z.imag).astype(np.int64) % PR
    return (re + IM * im) % PR


def inv_mod(a):
    res, base, e = np.ones_like(a), a.copy(), PR - 2
    while e:
        if e & 1:
            res = res * base % PR
        base = base * base % PR
        e >>= 1
    return res


def proj_classes(T):
    """Rows of T (entries mod PR) -> (normalised rows, nonzero mask, 64-bit hashes)."""
    nzm = T != 0
    has = nzm.any(axis=1)
    f = T[np.arange(len(T)), np.argmax(nzm, axis=1)]
    f[~has] = 1
    Tn = T * inv_mod(f)[:, None] % PR
    hv = np.random.default_rng(7).integers(1, 2**62, size=T.shape[1], dtype=np.int64)
    h = (Tn.astype(np.uint64) * hv.astype(np.uint64)[None, :]).sum(axis=1)
    return Tn, has, h


def dup_groups(order, hs):
    """Groups of equal consecutive hash values of size >= 2 (order sorted by hs)."""
    dup = np.nonzero(hs[1:] == hs[:-1])[0]
    out, k = [], 0
    for st in dup:
        st = int(st)
        if st < k:
            continue
        en = st + 1
        while en < len(hs) and hs[en] == hs[st]:
            en += 1
        out.append(order[st:en])
        k = en
    return out


def side_target(pts):
    return np.array([G6[y] for y in pts], dtype=np.complex128)


def side_perms(w, pts):
    """The side group as permutations of chart indices z -> z'."""
    inv = {y: z for z, y in enumerate(pts)}
    return [[inv[m[pts[z]]] for z in range(32)] for m in side_group(w)]
