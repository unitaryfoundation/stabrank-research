"""r30_04_par.py -- route 04: fast exact parity tuple sets {(o_l): sum_l x_l o_l = c mod 2}.
(1) The common twists g = mu X^a Z^b with g c = c mod 2 form a group G_c acting on parity tuples
(sum x_l g o_l = g b = g c = c mod 2), so it suffices to find the tuples with o_0 in a set of
G_c-orbit representatives and expand.  (2) With d_l = o_l - r_l the condition is
sum_{l<3} X_l d_l + sum_{l>=3} X_l d_l = 0 mod 2Dn, so the group-B table depends only on
(X_3, X_4, X_5) mod 2Dn and is cached.  Exact: hash matches are re-checked on the residues.
"""
import numpy as np
import r30_04_lib as Lb


def twist_perms(S, opts):
    """perm[g, l, j] = index of g.(option j of piece l); g = (u, a, b) -> 128 a + 4 b + u (n = 5)."""
    NP, M = S["NP"], S["M"]
    xs = np.arange(NP)
    index = [{(opts[l][0][j].tobytes(), opts[l][1][j].tobytes()): j for j in range(len(opts[l][0]))} for l in range(M)]
    G = 4 * NP * NP
    perm = np.zeros((G, M, len(opts[0][0])), dtype=np.int16)
    for a in range(NP):
        for b in range(NP):
            sg = np.array([1 - 2 * Lb.pc(b & (x ^ a)) for x in range(NP)], dtype=np.int8)
            for u, (ur, ui) in enumerate(Lb.MU):
                g = (a * NP + b) * 4 + u
                for l in range(M):
                    br, bi = opts[l][0][:, xs ^ a] * sg, opts[l][1][:, xs ^ a] * sg
                    vr, vi = (ur * br - ui * bi).astype(np.int8), (ur * bi + ui * br).astype(np.int8)
                    perm[g, l] = [index[l][(vr[j].tobytes(), vi[j].tobytes())] for j in range(len(vr))]
    return perm


def twist_apply(NP, g, re, im):
    a, b, u = g // (4 * NP), (g // 4) % NP, g % 4
    xs = np.arange(NP)
    sg = np.array([1 - 2 * Lb.pc(b & (x ^ a)) for x in range(NP)])
    br, bi = sg * re[xs ^ a], sg * im[xs ^ a]
    ur, ui = Lb.MU[u]
    return ur * br - ui * bi, ur * bi + ui * br


_SG = {}
_GC = {}


def stab_group(S, cr, ci):
    """G_c = twists g with g c = c mod 2 (componentwise in Z[i]); vectorised over (a, b, u)."""
    NP = S["NP"]
    if NP not in _SG:
        xs = np.arange(NP)
        sg = np.array([[[1 - 2 * Lb.pc(b & (x ^ a)) for x in range(NP)] for b in range(NP)] for a in range(NP)])
        _SG[NP] = (sg, xs[None, :] ^ xs[:, None])          # sg[a, b, x], perm[a, x] = x ^ a
    sg, px = _SG[NP]
    br, bi = sg * cr[px][:, None, :], sg * ci[px][:, None, :]
    out = []
    for u, (ur, ui) in enumerate(Lb.MU):
        gr, gi = ur * br - ui * bi, ur * bi + ui * br
        ok = np.all((gr - cr) % 2 == 0, axis=2) & np.all((gi - ci) % 2 == 0, axis=2)
        for a, b in zip(*np.nonzero(ok)):
            out.append((int(a) * NP + int(b)) * 4 + u)
    return sorted(out)


def residues(X, Dn, opts, S, ls, idx):
    """rows sum_{l in ls} X_l (o_l - r_l) mod 2Dn for the index array idx (rows x len(ls))."""
    mod = 2 * Dn
    re = np.zeros((idx.shape[0], S["NP"]), dtype=np.int64)
    im = np.zeros_like(re)
    for c, l in enumerate(ls):
        dr = opts[l][0][idx[:, c]].astype(np.int64) - S["R"][l][None, :]
        di = opts[l][1][idx[:, c]].astype(np.int64) - S["I"][l][None, :]
        re += X[l][0] * dr - X[l][1] * di
        im += X[l][0] * di + X[l][1] * dr
    return re % mod, im % mod


def rowhash(re, im, mod, wts):
    return ((re * mod + im).astype(np.uint64) * wts[None, :]).sum(axis=1)


def parity_fast(S, opts, perm, X, Dn, cl, cache):
    NP, M = S["NP"], S["M"]
    mod = 2 * Dn
    no = len(opts[0][0])
    wts = np.random.default_rng(7).integers(1, 2 ** 62, size=NP, dtype=np.int64).astype(np.uint64)
    cr, ci = np.array([z[0] for z in cl]), np.array([z[1] for z in cl])
    gkey = (cr % 2).tobytes() + (ci % 2).tobytes()        # G_c depends only on c mod 2
    if gkey not in _GC:
        _GC[gkey] = stab_group(S, cr, ci)
    Gc = _GC[gkey]
    seen, reps = set(), []
    for j in range(no):
        if j not in seen:
            reps.append(j)
            seen |= {int(perm[g, 0, j]) for g in Gc}
    keyB = (Dn,) + tuple((X[l][0] % mod, X[l][1] % mod) for l in (3, 4, 5))
    if keyB not in cache:
        cache.clear()
        idxB = np.array(np.meshgrid(np.arange(no), np.arange(no), np.arange(no), indexing="ij")).reshape(3, -1).T
        hb = np.empty(idxB.shape[0], dtype=np.uint64)
        for s in range(0, idxB.shape[0], 200000):
            r, i = residues(X, Dn, opts, S, (3, 4, 5), idxB[s:s + 200000])
            hb[s:s + 200000] = rowhash((-r) % mod, (-i) % mod, mod, wts)
        order = np.argsort(hb, kind="stable")
        cache[keyB] = (hb[order], idxB[order])
    hbs, idxBs = cache[keyB]
    idxA = np.array([(j0, j1, j2) for j0 in reps for j1 in range(no) for j2 in range(no)])
    ra, ia = residues(X, Dn, opts, S, (0, 1, 2), idxA)
    ha = rowhash(ra, ia, mod, wts)
    lo, hi = np.searchsorted(hbs, ha, "left"), np.searchsorted(hbs, ha, "right")
    base = set()
    for j in np.nonzero(hi > lo)[0]:
        cand = idxBs[lo[j]:hi[j]]
        rb, ib = residues(X, Dn, opts, S, (3, 4, 5), cand)
        ok = np.all((ra[j][None, :] + rb) % mod == 0, axis=1) & np.all((ia[j][None, :] + ib) % mod == 0, axis=1)
        for row in cand[ok]:
            base.add(tuple(int(v) for v in idxA[j]) + tuple(int(v) for v in row))
    full = set()
    for t in base:
        for g in Gc:
            full.add(tuple(int(perm[g, l, t[l]]) for l in range(M)))
    return np.array(sorted(full), dtype=np.int64).reshape(-1, M), len(Gc)
