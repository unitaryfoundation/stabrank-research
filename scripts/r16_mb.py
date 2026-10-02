"""R16: multi-block ($t\\ge3$) stabilizer atoms for Sym_m, on a sampled set of partitions,
plus a wrapper that combines them with the full 2-block dictionary of r16_common.

Atom for an ordered partition [m] = B_1 u ... u B_t with n_j = |x & B_j|:

    a(x) = prod_j f_j(n_j) * (-1)^{e * sum_{j<l} n_j n_l} * 1[sum_j n_j = eps mod 2]

with f_j a symmetric stabilizer state on B_j, e in {0,1}, parity optional.  This is a
stabilizer state for the same reason as in r16_common: the support is affine and the phase
is i^{linear} (-1)^{quadratic}.  Note sum_{j<l} n_j n_l = (|x|^2 - sum n_j^2)/2 =
C(|x|,2) - sum_j C(n_j,2) over the integers, so the "all cross terms on" state is
(-1)^{C(|x|,2)} prod_j (-1)^{C(n_j,2)} f_j(n_j) -- the global mod-4 sieve times block sieves.

The same interface as r16_common.Dict2: corr(v) -> {group: (nk, nP) array}, atom(group, ki, pi).

usage (self-test): uv run --with numpy python scripts/r16_mb.py m
"""
import itertools
import math
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from r16_common import Dict2, weights
from r16_symstab import sym_states, ray_key


def mb_kernels(profile, fidx=None, cross="uniform", cap=None, seed=0):
    """Kernels for one size profile, flattened over the grid prod(b_j+1).

    cross='uniform': e_{jl} all 0 or all 1 (2 options).
    cross='all'    : every symmetric pattern e in F_2^{C(t,2)} (2^{C(t,2)} options) -- these
                     are the genuinely high-product-rank ones (a matching of blocks).
    cap            : if set, keep at most this many kernels (uniform random subsample).
    """
    t = len(profile)
    Fs = []
    for b in profile:
        F = sym_states(b)[0]
        Fs.append(F if fidx is None else F[[i for i in fidx if i < len(F)]])
    shape = tuple(b + 1 for b in profile)
    grids = np.meshgrid(*[np.arange(b + 1) for b in profile], indexing="ij")
    pairs = [(j, l) for j in range(t) for l in range(j + 1, t)]
    if cross == "uniform":
        pats = [np.zeros(shape, dtype=np.int64),
                sum(grids[j] * grids[l] for (j, l) in pairs)]
    else:
        pats = []
        for bits in range(1 << len(pairs)):
            c = np.zeros(shape, dtype=np.int64)
            for q, (j, l) in enumerate(pairs):
                if (bits >> q) & 1:
                    c = c + grids[j] * grids[l]
            pats.append(c)
    tot = sum(grids)
    masks = [np.ones(shape), (tot % 2 == 0) * 1.0, (tot % 2 == 1) * 1.0]
    ncombo = int(np.prod([len(F) for F in Fs]))
    total = ncombo * len(pats) * 3
    if cap is not None and total > 3 * cap:
        # too many to enumerate: draw `cap` random kernels directly
        rng = np.random.default_rng(seed)
        out, desc, seen = [], [], set()
        for _ in range(5 * cap):
            if len(out) >= cap:
                break
            combo = tuple(int(rng.integers(len(F))) for F in Fs)
            e = int(rng.integers(len(pats)))
            ip = int(rng.integers(3))
            base = np.ones(shape, dtype=np.complex128)
            for j, c in enumerate(combo):
                sh = [1] * t
                sh[j] = shape[j]
                base = base * Fs[j][c].reshape(sh)
            K = base * ((-1.0) ** pats[e]) * masks[ip]
            if np.abs(K).max() < 1e-9:
                continue
            key = ray_key(K.ravel())
            if key in seen:
                continue
            seen.add(key)
            out.append(K.ravel())
            desc.append((combo, e, ip))
        return np.array(out), desc, shape
    out, desc, seen = [], [], set()
    for combo in itertools.product(*[range(len(F)) for F in Fs]):
        base = np.ones(shape, dtype=np.complex128)
        for j, c in enumerate(combo):
            sh = [1] * t
            sh[j] = shape[j]
            base = base * Fs[j][c].reshape(sh)
        for e, cpat in enumerate(pats):
            ph = base * ((-1.0) ** cpat)
            for ip, msk in enumerate(masks):
                K = ph * msk
                if np.abs(K).max() < 1e-9:
                    continue
                key = ray_key(K.ravel())
                if key in seen:
                    continue
                seen.add(key)
                out.append(K.ravel())
                desc.append((combo, e, ip))
    out = np.array(out)
    if cap is not None and len(out) > cap:
        rng = np.random.default_rng(seed)
        sel = rng.choice(len(out), size=cap, replace=False)
        out = out[sel]
        desc = [desc[i] for i in sel]
    return out, desc, shape


class DictMB:
    """Multi-block atoms on a sampled family of partitions."""

    def __init__(self, m, profiles, nparts, seed=0, fidx=None, cross="uniform", cap=None):
        self.m = m
        self.w = weights(m)
        self.parts = {}
        self.gidx = {}
        self.Kc = {}
        self.kdesc = {}
        self.shape = {}
        self.norms = {}
        rng = np.random.default_rng(seed)
        x = np.arange(1 << m)
        bits = np.stack([(x >> i) & 1 for i in range(m)], axis=1)   # (2^m, m)
        for prof in profiles:
            fi = fidx.get(len(prof)) if isinstance(fidx, dict) else fidx
            K, kd, shape = mb_kernels(prof, fi, cross=cross, cap=cap, seed=seed)
            g = str(prof)
            self.Kc[g] = K.conj()
            self.kdesc[g] = kd
            self.shape[g] = shape
            t = len(prof)
            strides = np.array([int(np.prod([shape[l] for l in range(j + 1, t)]))
                                for j in range(t)])
            P, G = [], []
            seen = set()
            tries = 0
            while len(P) < nparts and tries < 50 * nparts:
                tries += 1
                lab = np.concatenate([np.full(b, j) for j, b in enumerate(prof)])
                rng.shuffle(lab)
                key = tuple(lab.tolist())
                if key in seen:
                    continue
                seen.add(key)
                P.append(lab.copy())
                ns = np.stack([bits[:, lab == j].sum(axis=1) for j in range(t)], axis=1)
                G.append(ns @ strides)
            self.parts[g] = P
            self.gidx[g] = np.array(G)
            # ||a||^2 = sum over grid of |K|^2 * multiplicity
            mult = np.bincount(self.gidx[g][0], minlength=K.shape[1]).astype(float)
            self.norms[g] = np.sqrt(np.abs(K) ** 2 @ mult)
        self.groups = list(self.Kc.keys())
        self.counts = {g: (self.Kc[g].shape[0], len(self.parts[g])) for g in self.groups}
        self.total = sum(a * b for a, b in self.counts.values())

    def corr(self, v, normalise=True):
        out = {}
        v = np.asarray(v, dtype=np.complex128)
        for g in self.groups:
            gi = self.gidx[g]
            ng = self.Kc[g].shape[1]
            M = np.empty((len(gi), ng), dtype=np.complex128)
            for p in range(len(gi)):
                M[p] = (np.bincount(gi[p], weights=v.real, minlength=ng)
                        + 1j * np.bincount(gi[p], weights=v.imag, minlength=ng))
            c = self.Kc[g] @ M.T
            if normalise:
                c = c / self.norms[g][:, None]
            out[g] = c
        return out

    def atom(self, g, ki, pi):
        K = self.Kc[g][ki].conj()
        return K[self.gidx[g][pi]]


class Combined:
    """Union of several dictionaries with the Dict2 interface (disjoint group keys)."""

    def __init__(self, *dicts):
        self.dicts = dicts
        self.owner = {}
        self.counts = {}
        for d in dicts:
            for g in (d.groups if hasattr(d, "groups") else d.bsizes):
                self.owner[g] = d
                self.counts[g] = d.counts[g]
        self.total = sum(a * b for a, b in self.counts.values())

    def corr(self, v, normalise=True):
        out = {}
        for d in self.dicts:
            out.update(d.corr(v, normalise))
        return out

    def atom(self, g, ki, pi):
        return self.owner[g].atom(g, ki, pi)


def main():
    import time
    from dicke_common import is_stabilizer
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    profs = [p for p in [(3, 3, 3), (4, 3, 2), (3, 3, 2, 1), (2, 2, 2, 2, 1)]
             if sum(p) == m]
    if not profs:
        profs = [tuple([m // 3, m // 3, m - 2 * (m // 3)])]
    t0 = time.time()
    Dm = DictMB(m, profs, 20, seed=0)
    print(f"m={m} profiles {profs} counts {Dm.counts} total {Dm.total} "
          f"({time.time()-t0:.1f}s)", flush=True)
    rng = np.random.default_rng(0)
    v = rng.standard_normal(1 << m) + 1j * rng.standard_normal(1 << m)
    t0 = time.time()
    C = Dm.corr(v)
    print(f"corr {time.time()-t0:.2f}s", flush=True)
    err = 0.0
    bad = 0
    for _ in range(100):
        g = rng.choice(Dm.groups)
        nk, npt = Dm.counts[g]
        ki, pi = int(rng.integers(nk)), int(rng.integers(npt))
        a = Dm.atom(g, ki, pi)
        err = max(err, abs(np.vdot(a, v) / np.linalg.norm(a) - C[g][ki, pi]))
        if not is_stabilizer(a, m):
            bad += 1
    print(f"max |fast-brute| {err:.2e}   non-stabilizer atoms {bad}/100", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
