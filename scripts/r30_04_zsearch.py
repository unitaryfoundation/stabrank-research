"""r30_04_zsearch.py -- per-z step of the route 04 search (Lemma 0.1/0.2 of the route file).
For fixed c and z != 0, find ALL tuples (o_l)_l, o_l in options(r_l), with
sum_l x_l(c) o_l(x) in B_z(c(x)) for every x.  Meet in the middle over two groups of pieces,
keyed by the vector mod 2 (B_z(c0) is contained in c0 + 2Z[i]); every hash match is checked exactly.
"""
import numpy as np

OFF = 255
WID = 2 * OFF + 1


def scaled_products(X, opts):
    """X: list of scaled Gaussian ints (xr, xi); opts[l] = (re, im) int8 arrays.  int32 products."""
    out = []
    for (xr, xi), (orr, oi) in zip(X, opts):
        a, b = orr.astype(np.int32), oi.astype(np.int32)
        pr, pi = xr * a - xi * b, xr * b + xi * a
        assert np.abs(pr).max() < 2000 and np.abs(pi).max() < 2000
        out.append((pr.astype(np.int16), pi.astype(np.int16)))
    return out


def group_sums(prods, idx):
    re, im = prods[idx[0]]
    for l in idx[1:]:
        r2, i2 = prods[l]
        re = (re[:, None, :] + r2[None, :, :]).reshape(-1, re.shape[1])
        im = (im[:, None, :] + i2[None, :, :]).reshape(-1, im.shape[1])
    return re, im


def row_hash(kr, ki, mod, wts, chunk=200000):
    out = np.empty(kr.shape[0], dtype=np.uint64)
    for s in range(0, kr.shape[0], chunk):
        a = kr[s:s + chunk].astype(np.int64) % mod
        b = ki[s:s + chunk].astype(np.int64) % mod
        out[s:s + chunk] = ((a * mod + b).astype(np.uint64) * wts[None, :]).sum(axis=1)
    return out


def search_z(X, Dn, opts, cvec, allowed, gA, gB, chunk=20000, mod=None):
    """cvec: (re, im) int arrays of c (unscaled); allowed[x]: set of scaled (re, im) values.
    Returns list of tuples of option indices (one per piece).  mod = key modulus: 2 Dn (default,
    sum = c mod 2) or Dn (sum integral only; allowed must then contain only multiples of Dn)."""
    prods = scaled_products(X, opts)
    NP = len(cvec[0])
    mod = 2 * Dn if mod is None else mod
    rng = np.random.default_rng(12345)
    wts = rng.integers(1, 2 ** 62, size=NP, dtype=np.int64).astype(np.uint64)
    table = np.zeros((NP, WID * WID), dtype=bool)
    for x in range(NP):
        for (a, b) in allowed[x]:
            table[x, (a + OFF) * WID + (b + OFF)] = True
    Ar, Ai = group_sums(prods, gA)
    Br, Bi = group_sums(prods, gB)
    hB = row_hash(-Br, -Bi, mod, wts)
    order = np.argsort(hB, kind="stable")
    hBs = hB[order]
    cr, ci = Dn * cvec[0], Dn * cvec[1]
    nA = [len(opts[l][0]) for l in gA]
    nB = [len(opts[l][0]) for l in gB]
    sols = []
    xs = np.arange(NP)
    for s in range(0, Ar.shape[0], chunk):
        ar, ai = Ar[s:s + chunk], Ai[s:s + chunk]
        hA = row_hash(ar - cr[None, :], ai - ci[None, :], mod, wts)
        lo = np.searchsorted(hBs, hA, "left")
        hi = np.searchsorted(hBs, hA, "right")
        for j in np.nonzero(hi > lo)[0]:
            for q in range(lo[j], hi[j], 20000):
                bidx = order[q:min(hi[j], q + 20000)]
                tr = ar[j][None, :].astype(np.int64) + Br[bidx]
                ti = ai[j][None, :].astype(np.int64) + Bi[bidx]
                if np.abs(tr).max() > OFF or np.abs(ti).max() > OFF:
                    raise ValueError("value range")
                ok = table[xs[None, :], (tr + OFF) * WID + (ti + OFF)].all(axis=1)
                for b in bidx[ok]:
                    sols.append(tuple(np.unravel_index(s + j, nA)) + tuple(np.unravel_index(b, nB)))
                if len(sols) > 2000000:
                    raise ValueError("more than 2e6 solutions")
    return sols
