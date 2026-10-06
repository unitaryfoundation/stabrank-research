"""Exhaustive block-identity search in a block-symmetric family by code
enumeration with span pruning (REPORT.md, Section 4).

Terms:
  d = 1: a pencil u + x c w, c w = (phase) P u, P Pauli; the six stabilizer
         states of the code span(u, w) are u, w, u + i^a c w; a code has 24
         frames (ordered antipodal pair (u, w) and the phase of c).
  d = 2: a triple u + x v + x^2 w with v = (P1 + P2) u, w = P1 P2 u (frames
         enumerated directly, see Solver.triples).

Pruning: a solution with k_j terms of image dimension m_j has states spanning
W with Sym_n <= W and dim W <= sum m_j, so for every sub-collection T,
dim(Sym_n  ∩ span T) >= (n + 1) - (sum of m_j over the terms outside T).
"""
import itertools, sys, time, json, hashlib
import numpy as np
from blockfam import Family
from search7 import Solver, batch_keys
from stab import phi_pow


_CS = None


def _leaf_codes(sub):
    return _CS.solve_frames(list(sub))


def _leaf_codes_single(args):
    sub, s = args
    return _CS.solve_frames(list(sub), singles=(s,))


def _leaf_triples(args):
    sub, bases_idx = args
    CS = _CS
    ok = True
    for x in CS.S.xs:
        cols = [CS.tbases[a][0] + x * CS.tbases[a][1] + x * x * CS.tbases[a][2] for a in sub]
        M = np.vstack(cols)
        tgt = sum(x ** jj * CS.sym[jj] for jj in range(CS.n + 1))
        if np.linalg.matrix_rank(np.vstack([M, tgt]), 1e-8) > np.linalg.matrix_rank(M, 1e-8):
            ok = False
            break
    return ok


def pmap(fn, items, workers, chunksize=None):
    items = list(items)
    if workers <= 1:
        for it in items:
            yield fn(it)
    else:
        import multiprocessing as mp
        if chunksize is None:
            chunksize = max(1, min(64, len(items) // (8 * workers)))
        with mp.get_context("fork").Pool(workers) as pool:
            for r in pool.imap(fn, items, chunksize=chunksize):
                yield r


class CodeSearch:
    def __init__(self, profile, log=print, workers=1):
        self.workers = workers
        self.F = F = Family(profile)
        self.S = Solver(F)
        self.n = F.n
        self.log = log
        # reduced coordinates: the family lives in the span of the weight-grid rows
        # use an orthonormal basis of span(V) (dim = number of grid rows)
        U, s, Vh = np.linalg.svd(F.V, full_matrices=False)
        k = int((s > 1e-9 * s[0]).sum())
        self.B = Vh[:k].conj()                       # k x N, rows orthonormal; coords = v @ B.T
        self.R = F.V @ self.B.T                       # states x k
        n = self.n
        self.sym = np.stack([(F.pc == j).astype(complex) for j in range(n + 1)]) @ self.B.T   # (n+1) x k
        assert np.linalg.norm(self.sym @ self.B.conj() - np.stack([(F.pc == j).astype(complex) for j in range(n + 1)])) < 1e-8
        self.dim_sym = n + 1
        self.rank_sym = np.linalg.matrix_rank(self.sym)
        assert self.rank_sym == n + 1

    # ---- codes
    def build_pencils(self):
        t0 = time.time()
        self.pencils = self.S.pencils(list(range(len(self.F.V))))
        self.log(f"pencils: {len(self.pencils)} in {time.time()-t0:.0f}s")
        # codes: key = frozenset of the six state indices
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
        self.frames = [codes[k] for k in self.codes]
        for fr in self.frames:
            assert len(fr) == 24, len(fr)
        self.log(f"codes: {len(self.codes)}")
        # per-code 2-dim basis in reduced coordinates
        self.code_basis = []
        for k in self.codes:
            i, j = sorted(k)[:2]
            fr = self.frames[self.codes.index(k)][0]
            self.code_basis.append(self.R[[fr[0], fr[1]]])

    def sym_meet(self, rows):
        """dim(Sym ∩ span rows) for rows in reduced coordinates."""
        if len(rows) == 0:
            return 0
        M = np.vstack(rows)
        r1 = np.linalg.matrix_rank(M, 1e-8)
        r2 = np.linalg.matrix_rank(np.vstack([M, self.sym]), 1e-8)
        return self.dim_sym + r1 - r2

    def enumerate_subsets(self, bases, dims, total_terms, extra_dim=0):
        """DFS over subsets of `bases` (row blocks of dimensions dims[i]) of size
        total_terms.  Two valid prunings for a sub-collection T of a solution
        whose states span W with Sym <= W, dim W <= budget = sum of all term
        dimensions + extra_dim:
          (1) rank([T; Sym]) <= budget;
          (2) dim(Sym ∩ span T) >= (n+1) - (dimension of the terms outside T),
              since adding a term of dimension m raises the intersection by at
              most m.
        Leaves additionally satisfy dim(Sym ∩ span T) >= (n+1) - extra_dim."""
        n1 = self.dim_sym
        maxd = sorted(dims, reverse=True)
        budget = sum(maxd[:total_terms]) + extra_dim
        def rec(start, chosen):
            k = len(chosen)
            if k == total_terms:
                yield tuple(chosen)
                return
            left = total_terms - k - 1
            outside = sum(maxd[:left]) + extra_dim
            for a in range(start, len(bases)):
                rows = [bases[b] for b in chosen] + [bases[a]]
                M = np.vstack(rows)
                r1 = np.linalg.matrix_rank(M, 1e-8)
                r2 = np.linalg.matrix_rank(np.vstack([M, self.sym]), 1e-8)
                if r2 > budget:
                    continue
                if n1 + r1 - r2 < n1 - outside:
                    continue
                yield from rec(a + 1, chosen + [a])
        yield from rec(0, [], )

    # ---- frame solving by the unique (or one-parameter) decomposition at the six stabilizer points
    POINTS = [("0", 0), ("inf", None), ("1", 1), ("-1", -1), ("i", 1j), ("-i", -1j)]

    def frame_vertex_map(self, pencil, code_members):
        """For the pencil (i, j, c): the vertex index (in code_members order) at each of the six points."""
        i, j, c = pencil
        F = self.F
        u, w = F.V[i], c * F.V[j]
        states = [u, w, u + w, u - w, u + 1j * w, u - 1j * w]
        out = []
        for s in states:
            k = F.lookup(s)
            out.append(code_members.index(k))
        return out

    def solve_frames(self, code_idx, singles=()):
        """All frame choices (pencils) for the codes, plus the fixed singles, with
        Phi(x) in the C(x)-span.  Returns (hits, number of frame tuples tested)."""
        F = self.F
        k = self.n
        members = [sorted(self.codes[c]) for c in code_idx]
        # basis rows: two states per code (first pencil's u, w), one per single
        rows = []
        for c in code_idx:
            i, j, cc = self.frames[c][0]
            rows.append(self.R[i]); rows.append(self.R[j])
        for s in singles:
            rows.append(self.R[s])
        M = np.vstack(rows)                      # (2k+ns) x dim
        nterm = len(code_idx)
        r = np.linalg.matrix_rank(M, 1e-8)
        if r < self.dim_sym:
            return [], 0
        if np.linalg.matrix_rank(np.vstack([M, self.sym]), 1e-8) > r:
            return [], 0
        # vertex coordinates of each code in its (u, w) basis
        vert = []
        for t, c in enumerate(code_idx):
            i, j, cc = self.frames[c][0]
            u, w = self.R[i], self.R[j]
            A = np.vstack([u, w])
            coords = []
            for mstate in members[t]:
                sol, *_ = np.linalg.lstsq(A.T, self.R[mstate], rcond=None)
                assert np.linalg.norm(sol @ A - self.R[mstate]) < 1e-7
                coords.append(sol)
            vert.append(coords)
        # kernel of M^T (one vector if r = rows - 1)
        U_, s_, Vh_ = np.linalg.svd(M.T, full_matrices=True)
        nrows = M.shape[0]
        kernel = Vh_[r:].conj() if nrows > r else np.zeros((0, nrows))
        if kernel.shape[0] > 1:
            return self.solve_frames_bruteforce(code_idx, singles)

        def classify(comp, t):
            """comp: 2-vector of code t; return 'zero', vertex index, or None."""
            nc = np.linalg.norm(comp)
            if nc < 1e-8:
                return "zero"
            for vi, om in enumerate(vert[t]):
                if abs(comp[0] * om[1] - comp[1] * om[0]) < 1e-7 * nc * np.linalg.norm(om):
                    return vi
            return None

        def patterns_at(target):
            c0, *_ = np.linalg.lstsq(M.T, target, rcond=None)
            assert np.linalg.norm(c0 @ M - target) < 1e-7
            cands = [c0]
            if kernel.shape[0] == 1:
                kap = kernel[0]
                ts = set()
                for t in range(nterm):
                    kp = kap[2 * t: 2 * t + 2]
                    cp = c0[2 * t: 2 * t + 2]
                    if np.linalg.norm(kp) < 1e-9:
                        continue
                    # t-values with cp + t kp proportional to a vertex or zero
                    for om in vert[t] + [None]:
                        if om is None:
                            # zero: cp + t kp = 0 -> cp parallel kp
                            if abs(cp[0] * kp[1] - cp[1] * kp[0]) < 1e-9:
                                idx = 0 if abs(kp[0]) > abs(kp[1]) else 1
                                ts.add(complex(np.round(-cp[idx] / kp[idx], 9)))
                            continue
                        a = kp[0] * om[1] - kp[1] * om[0]
                        b = cp[0] * om[1] - cp[1] * om[0]
                        if abs(a) > 1e-9:
                            ts.add(complex(np.round(-b / a, 9)))
                for s in singles:
                    pass
                for tv in ts:
                    cands.append(c0 + tv * kap)
                # if every code has kp = 0 or is parallel, the generic c0 is also kept (already in cands)
            pats = []
            for cvec in cands:
                pat = []
                ok = True
                for t in range(nterm):
                    cl = classify(cvec[2 * t: 2 * t + 2], t)
                    if cl is None:
                        ok = False
                        break
                    pat.append(cl)
                if ok:
                    pats.append(tuple(pat))
            return list(set(pats))

        targets = []
        for name, z in self.POINTS:
            if z is None:
                targets.append(self.sym[k])
            else:
                targets.append(sum((z ** jj) * self.sym[jj] for jj in range(k + 1)))
        pats = [patterns_at(tg) for tg in targets]
        if any(len(p) == 0 for p in pats):
            return [], 0
        # vertex maps of the 24 frames of each code
        vmaps = []
        for t, c in enumerate(code_idx):
            vmaps.append([(pen, self.frame_vertex_map(pen, members[t])) for pen in self.frames[c]])
        hits = []
        ntested = 0
        for combo in itertools.product(*pats):
            # combo[z][t] = vertex or 'zero' for code t at point z
            frame_choices = []
            for t in range(nterm):
                ok_frames = [pen for pen, vm in vmaps[t]
                             if all(combo[zi][t] == "zero" or combo[zi][t] == vm[zi] for zi in range(6))]
                if not ok_frames:
                    break
                frame_choices.append(ok_frames)
            else:
                for fr in itertools.product(*frame_choices):
                    ntested += 1
                    good = True
                    for x in self.S.xs:
                        cols = [self.R[i] + x * c * self.R[j] for (i, j, c) in fr] + [self.R[s] for s in singles]
                        Mx = np.vstack(cols)
                        tgt = sum(x ** jj * self.sym[jj] for jj in range(k + 1))
                        if np.linalg.matrix_rank(np.vstack([Mx, tgt]), 1e-8) > np.linalg.matrix_rank(Mx, 1e-8):
                            good = False
                            break
                    if good:
                        hits.append(list(fr) + list(singles))
        return hits, ntested

    def solve_frames_bruteforce(self, code_idx, singles=()):
        """Fallback for excess >= 3 (controls only): vertex assignments filtered at
        x = 0 and x = infinity, then all phases, then the generic test."""
        F = self.F
        k = self.n
        by_pair = []
        for c in code_idx:
            d = {}
            for (i, j, cc) in self.frames[c]:
                d.setdefault((i, j), []).append(cc)
            by_pair.append(d)
        single_rows = [self.R[s] for s in singles]
        e0, einf = self.sym[0], self.sym[k]
        hits, ntested = [], 0
        for choice in itertools.product(*[list(d.keys()) for d in by_pair]):
            M = np.vstack([self.R[i] for (i, j) in choice] + single_rows)
            if np.linalg.matrix_rank(np.vstack([M, e0]), 1e-8) > np.linalg.matrix_rank(M, 1e-8):
                continue
            M = np.vstack([self.R[j] for (i, j) in choice] + single_rows)
            if np.linalg.matrix_rank(np.vstack([M, einf]), 1e-8) > np.linalg.matrix_rank(M, 1e-8):
                continue
            for phases in itertools.product(*[by_pair[t][pr] for t, pr in enumerate(choice)]):
                ntested += 1
                good = True
                for x in self.S.xs:
                    cols = [self.R[i] + x * c * self.R[j] for (i, j), c in zip(choice, phases)] + single_rows
                    Mx = np.vstack(cols)
                    tgt = sum(x ** jj * self.sym[jj] for jj in range(k + 1))
                    if np.linalg.matrix_rank(np.vstack([Mx, tgt]), 1e-8) > np.linalg.matrix_rank(Mx, 1e-8):
                        good = False
                        break
                if good:
                    hits.append([(i, j, c) for (i, j), c in zip(choice, phases)] + list(singles))
        return hits, ntested

    # ---- cases
    def case_codes(self, r):
        """r pencil terms."""
        t0 = time.time()
        subsets = list(self.enumerate_subsets(self.code_basis, [2] * len(self.codes), r))
        self.log(f"  {r} codes: {len(subsets)} code subsets pass the span pruning ({time.time()-t0:.0f}s)")
        hits = []
        nsurv = 0
        global _CS
        _CS = self
        for h, ns in pmap(_leaf_codes, subsets, self.workers):
            nsurv += ns
            hits += h
        self.log(f"  {r} codes: {nsurv} frame tuples tested after the six-point decomposition filter, {len(hits)} identities ({time.time()-t0:.0f}s)")
        return {"code_subsets": len(subsets), "vertex_survivors": nsurv, "hits": hits}

    def case_codes_single(self, r):
        """r - 1 pencil terms and one single state."""
        t0 = time.time()
        subsets = list(self.enumerate_subsets(self.code_basis, [2] * len(self.codes), r - 1, extra_dim=1))
        self.log(f"  {r-1} codes + 1 single: {len(subsets)} code subsets pass the span pruning ({time.time()-t0:.0f}s)")
        hits = []
        nsurv = 0
        ncomb = 0
        items = []
        for sub in subsets:
            rows = [self.code_basis[a] for a in sub]
            # singles s with Sym <= span(codes, s)
            for s in range(len(self.F.V)):
                if self.sym_meet(rows + [self.R[s]]) >= self.dim_sym:
                    items.append((sub, s))
        ncomb = len(items)
        global _CS
        _CS = self
        for h, ns in pmap(_leaf_codes_single, items, self.workers):
            nsurv += ns
            hits += h
        self.log(f"  {r-1} codes + 1 single: {ncomb} (codes, single) combinations, {nsurv} endpoint survivors, {len(hits)} identities ({time.time()-t0:.0f}s)")
        return {"code_subsets": len(subsets), "combinations": ncomb, "vertex_survivors": nsurv, "hits": hits}

    def case_triples(self, r):
        t0 = time.time()
        T = self.S.triples(list(range(len(self.F.V))), self.pencils)
        self.log(f"  triples: {len(T)} ({time.time()-t0:.0f}s)")
        bases = [np.vstack([self.R[i], c1 * self.R[j], c2 * self.R[k]]) for (i, c1, j, c2, k) in T]
        subsets = list(self.enumerate_subsets(bases, [3] * len(T), r))
        self.log(f"  {r} triples: {len(subsets)} subsets pass the span pruning ({time.time()-t0:.0f}s)")
        hits = []
        self.tbases = bases
        global _CS
        _CS = self
        for sub, ok in zip(subsets, pmap(_leaf_triples, [(sub, None) for sub in subsets], self.workers)):
            if ok:
                hits.append([T[a] for a in sub])
        self.log(f"  {r} triples: {len(hits)} identities ({time.time()-t0:.0f}s)")
        return {"triples": len(T), "subsets": len(subsets), "hits": hits}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    profile = [int(a) for a in args]
    opts = {a.split("=")[0][2:]: a.split("=")[1] for a in sys.argv[1:] if a.startswith("--") and "=" in a}
    r = int(opts.get("r", 5))
    cases = opts.get("cases", "codes,codes_single,triples").split(",")
    tag = "_".join(map(str, profile))
    logf = open(f"logs/codesearch_{tag}.log", "a")
    def log(msg):
        print(msg, flush=True)
        logf.write(msg + "\n"); logf.flush()
    log(f"== profile {profile}, r = {r}, cases {cases}, {time.strftime('%Y-%m-%d %H:%M:%S')}")
    CS = CodeSearch(profile, log, workers=int(opts.get('workers', 1)))
    CS.build_pencils()
    res = {"profile": profile, "states": len(CS.F.V), "pencils": len(CS.pencils), "codes": len(CS.codes), "r": r, "cases": {}}
    if "codes" in cases:
        res["cases"][f"{r}_codes"] = CS.case_codes(r)
    if "codes_single" in cases:
        res["cases"][f"{r-1}_codes_1_single"] = CS.case_codes_single(r)
    if "triples" in cases:
        rt = int(opts.get("rt", 3))
        res["cases"][f"{rt}_triples"] = CS.case_triples(rt)
    out = f"results_codesearch_{tag}.json"
    with open(out, "w") as f:
        json.dump(res, f, indent=1, default=str)
    log(f"wrote {out} sha256 {hashlib.sha256(open(out,'rb').read()).hexdigest()[:16]}")


if __name__ == "__main__":
    main()
