"""Route 48: own stabilizer list (n <= 4), rays of a span, exact pi-depth of t_n over all bases."""
import itertools
import numpy as np
from r29_48_la import *


def pc(x):
    return bin(x).count("1")


def t_vec(n):
    # w^|x| = i^{|x|//2} w^{|x| mod 2}
    return [mul(IPOW[(pc(x) // 2) % 4], W) if pc(x) % 2 else IPOW[(pc(x) // 2) % 4] for x in range(1 << n)]


def subspaces(n):
    out = {frozenset([0])}
    for k in range(1, n + 1):
        for gens in itertools.combinations(range(1, 1 << n), k):
            sp = {0}
            for g in gens:
                sp |= {s ^ g for s in sp}
            if len(sp) == 1 << k:
                out.add(frozenset(sp))
    return out


def gen_stab(n):
    res = []
    for L in subspaces(n):
        basis = []; sp = {0}
        for v in sorted(L):
            if v not in sp:
                basis.append(v); sp |= {s ^ v for s in sp}
        k = len(basis); cosets = {min(x ^ l for l in L) for x in range(1 << n)}
        pairs = list(itertools.combinations(range(k), 2))
        for x0 in cosets:
            for lin in itertools.product(range(4), repeat=k):
                for qd in itertools.product((0, 2), repeat=len(pairs)):
                    code = [-1] * (1 << n)
                    for y in range(1 << k):
                        x = x0; ph = 0
                        for j in range(k):
                            if y >> j & 1:
                                x ^= basis[j]; ph += lin[j]
                        ph += sum(q for (a, b), q in zip(pairs, qd) if y >> a & 1 and y >> b & 1)
                        code[x] = ph % 4
                    res.append(tuple(code))
    return res


def cplx(code):
    return np.array([0 if c < 0 else 1j ** c for c in code], dtype=complex)


def rays_of(basis_codes, allst, Sn):
    """all stabilizer rays of span(basis): float prefilter on the full list, then exact solve."""
    Q, _ = np.linalg.qr(np.stack([cplx(c) for c in basis_codes], 1))
    pr = np.linalg.norm(Sn @ Q.conj(), axis=1) ** 2
    cand = np.flatnonzero(pr > 1 - 1e-7)
    cols = [kvec(c) for c in basis_codes]
    out = [allst[j] for j in cand if solve(cols, kvec(allst[j])) not in (None, "dependent")]
    return out


def split(c):
    """c = a + w b with a, b in Q(i) (as K elements)."""
    return (c[0], Fr(0), c[2], Fr(0)), (c[1], Fr(0), c[3], Fr(0))


def depth(basis_codes, n):
    """d_pi by direct norm valuations, varpi-depths of the cat parts, parity-formula check."""
    c = solve([kvec(s) for s in basis_codes], t_vec(n))
    if c in (None, "dependent"):
        return None
    vp = [vpi(z) for z in c]
    d = max(0, -min(vp)); va, vb = [], []
    for z, v in zip(c, vp):
        a, b = split(z); x, y = vpi(a) // 2 if vpi(a) < INF else INF, vpi(b) // 2 if vpi(b) < INF else INF
        f = 2 * min(x, y) + (1 if x == y else 0)
        assert v == f, ("parity formula fails", z)
        va.append(x); vb.append(y)
    ep, em = max(0, -min(va)), max(0, -min(vb))
    delta = 2 * max(ep, em) - d
    return dict(d=d, ep=ep, em=em, delta=delta, vp=vp)


def analyze(basis_codes, n, allst, Sn):
    rays = rays_of(basis_codes, allst, Sn); M = len(basis_codes)
    ex = [v for v in smith_vpi([kvec(r) for r in rays]) if v < INF]
    ds = []
    for B in itertools.combinations(rays, M):
        r = depth(list(B), n)
        if r is not None:
            ds.append((r["d"], r["ep"], r["em"], r["delta"]))
    return dict(nrays=len(rays), exps_pi=ex, nbases=len(ds), emin=min(d[0] for d in ds),
                dist=sorted(set(ds))), rays
