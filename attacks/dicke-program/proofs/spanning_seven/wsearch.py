"""Exhaustive block-identity search in a block-symmetric family, organized by
the span W of a solution (REPORT.md, Section 4).

Every solution's coefficient vectors span W with Sym_n <= W and dim W = n + 1
+ e; for the cases here e in {1, 2} (e = 0 is impossible for n >= 6, Lemma A),
and W = Sym_n + W_c for a non-symmetric term c of the solution, or W =
Sym_n + W_c + W_c' for two of its terms.  So: enumerate W over these
candidates (c over orbit representatives under the symmetry group), collect
the terms inside W, and search the small subsets inside each W.

usage: wsearch.py B1 B2 ... --r=5 --cases=codes,codes_single,triples [--workers=N] [--rt=3]
"""
import itertools, sys, time, json, hashlib
import numpy as np
from codesearch import CodeSearch, pmap
import codesearch


def _pencils_of(i):
    return i, codesearch._CS.S.pencils([i], allowed_all=True)


def _triples_of(i):
    CS = codesearch._CS
    return CS.S.triples([i], CS.pencils, allowed_all=True)


def _rep_items_triples(a):
    """Subsets of r triples inside the candidate spaces W built on the triple a
    (W = Sym (+) nu(a) (+) possibly the nu-ray of one more triple)."""
    CS = codesearch._CS
    r = CS._r
    T, bases, tnu, flat, extra = CS._T, CS.tbases, CS._tnu, CS._tflat, CS._textra
    items = set()
    Ba = CS.orthonormal([tnu[a]])
    if Ba.shape[1] == 0 or Ba.shape[1] > extra:
        return items
    keys = CS.classify_mod(flat, Ba)
    base = [b for b in range(len(T)) if all(keys[3 * b + q] is None for q in range(3))]
    Ks = [tuple(base)]
    if Ba.shape[1] < extra:
        groups = {}
        for b in range(len(T)):
            kk = [keys[3 * b + q] for q in range(3) if keys[3 * b + q] is not None]
            if not kk or len(set(kk)) > 1:
                continue
            groups.setdefault(kk[0], []).append(b)
        for grp in groups.values():
            Ks.append(tuple(sorted(base + grp)))
    for K in Ks:
        if len(K) < r:
            continue
        for sub in CS.subsets_in_W(K, bases, [3] * len(T), r):
            items.add(tuple(sorted(sub)))
    return items


def _rep_items_codes(c):
    """Subsets of r codes inside the candidate spaces W built on the code c."""
    CS = codesearch._CS
    r = CS._r
    items = set()
    for K, Bc in CS.candidate_Ws_from(c, 2 * r - CS.dim_sym):
        if len(K) < r:
            continue
        for sub in CS.subsets_in_W(K, CS.code_basis, [2] * len(CS.codes), r):
            items.add(tuple(sorted(sub)))
    return items


def _rep_items_codes_single(c):
    CS = codesearch._CS
    r = CS._r
    items = set()
    for K, Bc in CS.candidate_Ws_from(c, 1):
        if len(K) < r - 1:
            continue
        skeys = CS.classify_mod(CS.nuR, Bc)
        singles = [s for s in range(len(CS.F.V)) if skeys[s] is None]
        for sub in CS.subsets_in_W(K, CS.code_basis, [2] * len(CS.codes), r - 1, extra_dim=1):
            rows = [CS.code_basis[t] for t in sub]
            for s in singles:
                if CS.sym_meet(rows + [CS.R[s]]) >= CS.dim_sym:
                    items.add((tuple(sorted(sub)), s))
    return items


class WSearch(CodeSearch):
    def build_pencils(self):
        t0 = time.time()
        codesearch._CS = self
        pend = {}
        n_states = len(self.F.V)
        for i, pd in pmap(_pencils_of, range(n_states), self.workers):
            pend.update(pd)
        self.pencils = pend
        self.log(f"pencils: {len(self.pencils)} in {time.time()-t0:.0f}s")
        codes = {}
        for (i, j, c), code in self.pencils.items():
            u, w = self.F.V[i], c * self.F.V[j]
            members = [i, j]
            for a in range(4):
                k = self.F.lookup(u + (1j) ** a * w)
                assert k is not None, "code state missing from the family"
                members.append(k)
            key = frozenset(members)
            assert len(key) == 6
            codes.setdefault(key, []).append((i, j, c))
        self.codes = list(codes.keys())
        self.code_index = {k: t for t, k in enumerate(self.codes)}
        self.frames = [codes[k] for k in self.codes]
        for fr in self.frames:
            assert len(fr) == 24, len(fr)
        self.code_basis = []
        for t, k in enumerate(self.codes):
            fr = self.frames[t][0]
            self.code_basis.append(self.R[[fr[0], fr[1]]])
        self.code_rows = np.vstack(self.code_basis)            # 2*codes x dim
        self.log(f"codes: {len(self.codes)} ({time.time()-t0:.0f}s)")
        # symmetric codes (inside Sym)
        self.code_sym = np.array([self.sym_meet([b]) == 2 for b in self.code_basis])
        self.log(f"symmetric codes: {int(self.code_sym.sum())}")

    def orthonormal(self, rows):
        Q, Rm = np.linalg.qr(np.vstack(rows).T)
        d = np.abs(np.diag(Rm))
        keep = d > 1e-8 * max(1.0, d.max())
        return Q[:, keep]                                      # dim x k, columns orthonormal

    def setup_nu(self):
        """Non-symmetric parts in reduced coordinates: nu = (1 - Pi) v."""
        Qs = self.orthonormal([self.sym])                      # dim x (n+1)
        self.Qs = Qs
        self.nuR = self.R - (self.R @ Qs.conj()) @ Qs.T
        self.nu_norm = np.linalg.norm(self.nuR, axis=1)
        self.code_nu = np.stack([self.nuR[[fr[0][0], fr[0][1]]] for fr in self.frames])   # codes x 2 x dim

    @staticmethod
    def ray_key(v, tol=1e-7):
        nz = np.flatnonzero(np.abs(v) > tol)
        if len(nz) == 0:
            return None
        c = v / v[nz[0]]
        return tuple(np.round(c, 5).tolist())

    def classify_mod(self, vecs, Bc):
        """vecs: m x dim.  Residuals modulo the column space of Bc (dim x k,
        orthonormal); returns list of ray keys (None for zero residual)."""
        if Bc.shape[1]:
            res = vecs - (vecs @ Bc.conj()) @ Bc.T
        else:
            res = vecs
        return [self.ray_key(r) for r in res]

    def code_orbit_reps(self):
        perms = self.F.clifford_perms()
        seen = set()
        reps = []
        for t, k in enumerate(self.codes):
            if self.code_sym[t] or t in seen:
                continue
            reps.append(t)
            orbit = {t}
            frontier = [t]
            while frontier:
                a = frontier.pop()
                for p in perms:
                    img = frozenset(int(p[s]) for s in self.codes[a])
                    b = self.code_index[img]
                    if b not in orbit:
                        orbit.add(b)
                        frontier.append(b)
            seen |= orbit
        return reps

    def candidate_Ws_from(self, c, extra_dims):
        """Candidate spaces built on the non-symmetric code c: W = Sym (+) nu(W_c)
        and, if the excess allows, W = Sym (+) nu(W_c) (+) nu(W_c') for the codes
        c' not inside, grouped by the ray of their residual.  Yields (K, B)."""
        ncodes = len(self.codes)
        flat = self.code_nu.reshape(2 * ncodes, -1)
        Bc = self.orthonormal([self.code_nu[c]])
        e1 = Bc.shape[1]
        if e1 > extra_dims:
            return
        keys = self.classify_mod(flat, Bc)
        base = [t for t in range(ncodes) if keys[2 * t] is None and keys[2 * t + 1] is None]
        yield tuple(base), Bc
        if e1 < extra_dims:
            groups = {}
            for t in range(ncodes):
                ku, kw = keys[2 * t], keys[2 * t + 1]
                if ku is None and kw is None:
                    continue
                if ku is not None and kw is not None and ku != kw:
                    continue
                groups.setdefault(ku if ku is not None else kw, []).append(t)
            for key, grp in groups.items():
                K2 = tuple(sorted(base + grp))
                B2 = self.orthonormal([Bc.T, self.code_nu[grp[0]]])
                yield K2, B2

    def candidate_Ws(self, extra_dims):
        """All candidate W: W = Sym (symmetric codes only) and the spaces built on
        each orbit representative of the non-symmetric codes (serial version)."""
        self.setup_nu()
        reps = self.code_orbit_reps()
        self.log(f"  non-symmetric code orbit representatives: {len(reps)}")
        ncodes = len(self.codes)
        K0 = tuple(t for t in range(ncodes) if self.code_sym[t])
        seen = {K0}
        yield K0, np.zeros((self.R.shape[1], 0), dtype=complex)
        for c in reps:
            for K, B in self.candidate_Ws_from(c, extra_dims):
                if K not in seen:
                    seen.add(K)
                    yield K, B

    def subsets_in_W(self, K, bases, dims, r, extra_dim=0):
        """r-subsets of K (indices into bases) whose span, with extra_dim more
        dimensions, can contain Sym: DFS with the intersection pruning."""
        n1 = self.dim_sym
        Kl = list(K)
        maxd = sorted((dims[t] for t in Kl), reverse=True)
        def rec(start, chosen):
            k = len(chosen)
            if k == r:
                yield tuple(chosen)
                return
            left = r - k - 1
            outside = sum(maxd[:left]) + extra_dim
            for a in range(start, len(Kl)):
                rows = [bases[b] for b in chosen] + [bases[Kl[a]]]
                if self.sym_meet(rows) >= n1 - outside:
                    yield from rec(a + 1, chosen + [Kl[a]])
        yield from rec(0, [])

    def case_codes(self, r):
        t0 = time.time()
        self.setup_nu()
        reps = self.code_orbit_reps()
        self.log(f"  non-symmetric code orbit representatives: {len(reps)} ({time.time()-t0:.0f}s)")
        self._r = r
        codesearch._CS = self
        items = set()
        K0 = tuple(t for t in range(len(self.codes)) if self.code_sym[t])
        if len(K0) >= r:
            for sub in self.subsets_in_W(K0, self.code_basis, [2] * len(self.codes), r):
                items.add(tuple(sorted(sub)))
        for part in pmap(_rep_items_codes, reps, self.workers):
            items |= part
        items = sorted(items)
        self.log(f"  {r} codes: {len(reps)} representatives, {len(items)} code subsets with Sym inside their span ({time.time()-t0:.0f}s)")
        nsurv = 0; hits = []
        for h, ns in pmap(codesearch._leaf_codes, items, self.workers):
            nsurv += ns; hits += h
        self.log(f"  {r} codes: {nsurv} frame tuples tested, {len(hits)} identities ({time.time()-t0:.0f}s)")
        return {"representatives": len(reps), "code_subsets": len(items), "frame_tuples": nsurv, "hits": hits}

    def case_codes_single(self, r):
        t0 = time.time()
        self.setup_nu()
        reps = self.code_orbit_reps()
        self._r = r
        codesearch._CS = self
        items = set()
        for part in pmap(_rep_items_codes_single, reps, self.workers):
            items |= part
        items = sorted(items)
        self.log(f"  {r-1} codes + 1 single: {len(reps)} representatives, {len(items)} (codes, single) combinations ({time.time()-t0:.0f}s)")
        nsurv = 0; hits = []
        for h, ns in pmap(codesearch._leaf_codes_single, items, self.workers):
            nsurv += ns; hits += h
        self.log(f"  {r-1} codes + 1 single: {nsurv} frame tuples tested, {len(hits)} identities ({time.time()-t0:.0f}s)")
        return {"representatives": len(reps), "combinations": len(items), "frame_tuples": nsurv, "hits": hits}

    def case_triples(self, r):
        t0 = time.time()
        codesearch._CS = self
        T = []
        for part in pmap(_triples_of, range(len(self.F.V)), self.workers):
            T += part
        T = sorted(set(T), key=str)
        self.log(f"  triples: {len(T)} ({time.time()-t0:.0f}s)")
        if not T:
            return {"triples": 0, "subsets": 0, "hits": []}
        bases = [np.vstack([self.R[i], c1 * self.R[j], c2 * self.R[k]]) for (i, c1, j, c2, k) in T]
        self.tbases = bases
        self.setup_nu()
        extra = 3 * r - self.dim_sym
        tnu = np.stack([self.nuR[[i, j, k]] for (i, c1, j, c2, k) in T])      # T x 3 x dim
        flat = tnu.reshape(3 * len(T), -1)
        self._T, self._tnu, self._tflat, self._textra, self._r = T, tnu, flat, extra, r
        items = set()
        K0 = tuple(b for b in range(len(T)) if np.linalg.norm(tnu[b]) < 1e-7)
        if len(K0) >= r:
            for sub in self.subsets_in_W(K0, bases, [3] * len(T), r):
                items.add(tuple(sorted(sub)))
        # anchors: triples whose nu-span has dimension in [1, extra]; the candidate
        # W depends only on the state set {i, j, k}, so one anchor per state set
        anchors = {}
        for a, (i, c1, j, c2, k) in enumerate(T):
            key = frozenset((i, j, k))
            if key in anchors:
                continue
            d = np.linalg.matrix_rank(tnu[a], 1e-7)
            if 1 <= d <= extra:
                anchors[key] = a
        anchors = sorted(anchors.values())
        nW = len(anchors)
        self.log(f"  {r} triples: {nW} anchor state sets with nu-span dimension in [1, {extra}] ({time.time()-t0:.0f}s)")
        codesearch._CS = self
        for part in pmap(_rep_items_triples, anchors, self.workers):
            items |= part
        items = sorted(items)
        self.log(f"  {r} triples: {nW} candidate W, {len(items)} subsets with Sym inside their span ({time.time()-t0:.0f}s)")
        codesearch._CS = self
        hits = []
        for sub, ok in zip(items, pmap(codesearch._leaf_triples, [(s, None) for s in items], self.workers)):
            if ok:
                hits.append([T[a] for a in sub])
        self.log(f"  {r} triples: {len(hits)} identities ({time.time()-t0:.0f}s)")
        return {"triples": len(T), "candidate_W": nW, "subsets": len(items), "hits": hits}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    profile = [int(a) for a in args]
    opts = {a.split("=")[0][2:]: a.split("=")[1] for a in sys.argv[1:] if a.startswith("--") and "=" in a}
    r = int(opts.get("r", 5))
    cases = opts.get("cases", "codes,codes_single,triples").split(",")
    tag = "_".join(map(str, profile))
    logf = open(f"logs/wsearch_{tag}.log", "a")
    def log(msg):
        print(msg, flush=True)
        logf.write(msg + "\n"); logf.flush()
    log(f"== wsearch profile {profile}, r = {r}, cases {cases}, {time.strftime('%Y-%m-%d %H:%M:%S')}")
    CS = WSearch(profile, log, workers=int(opts.get("workers", 1)))
    CS.build_pencils()
    res = {"profile": profile, "states": len(CS.F.V), "pencils": len(CS.pencils), "codes": len(CS.codes),
           "symmetric_codes": int(CS.code_sym.sum()), "r": r, "cases": {}}
    if "codes" in cases:
        res["cases"][f"{r}_codes"] = CS.case_codes(r)
    if "codes_single" in cases:
        res["cases"][f"{r-1}_codes_1_single"] = CS.case_codes_single(r)
    if "triples" in cases:
        rt = int(opts.get("rt", 3))
        res["cases"][f"{rt}_triples"] = CS.case_triples(rt)
    out = f"results_wsearch_{tag}.json"
    with open(out, "w") as f:
        json.dump(res, f, indent=1, default=str)
    log(f"wrote {out} sha256 {hashlib.sha256(open(out,'rb').read()).hexdigest()[:16]}")


if __name__ == "__main__":
    main()
