"""Exact decision of chi(psi) <= 3 for an n-qubit vector psi (n <= 5) by one exhaustive
pass of projection separation followed by an exhaustive lift.

Soundness (see the accompanying note, Section 4):
  psi = c1 t1 + c2 t2 + c3 t3 (independent, nonzero coefficients), not all basis
  vectors (|supp psi| > 3).  Some term, say t1, has a Lagrangian point q with nonzero
  X-part; with the sign eps killing t1, v = Pi^eps_q psi = c2 Pi t2 + c3 Pi t3 != 0.
  Let K be the set of terms killed by Pi (|K| in {1, 2}).
  (i)   |K| = 2: v = c3 Pi t3 is a stabilizer ray, c3 t3 in T(v), and psi - c3 t3 has
        rank <= 2.
  (ii)  |K| = 1, Pi t2 and Pi t3 independent: (c2 Pi t2, c3 Pi t3) is a two-term
        decomposition of v (found by enumerate_rank2, which is exhaustive because some
        term t_j of any two-term decomposition has a Lagrangian point q' outside the
        symmetry group G_v of v, of any X-part; the sign killing t_j leaves
        c_{j'} Pi' t_{j'} = Pi' v != 0, a stabilizer ray), c2 t2 in T(c2 Pi t2),
        c3 t3 in T(c3 Pi t3), and psi - c2 t2 - c3 t3 = c1 t1 is a stabilizer ray.
  (iii) |K| = 1, Pi t2 = kappa Pi t3: v is a stabilizer ray, c2 t2 = alpha a',
        c3 t3 = (1 - alpha) b' with a', b' in T(v), and (psi - b') - alpha (a' - b') is a
        stabilizer ray for some alpha; the finitely many candidate alphas are exhaustive.
Here T(w, q, eps) = {t : Pi^eps_q t = w, t a stabilizer state}
                  = {w} u {w + lam sigma_P w : P anticommutes with sigma_q, lam = +-1}.
Everything is checked against the complete dictionary of n-qubit stabilizer states.
"""
import sys, time, itertools
import numpy as np
from stabdict import StabDict, bits, encode_codes, TOL

ROOTS = np.array([1, 1j, -1, -1j])


class Paulis:
    def __init__(self, n):
        self.n = n
        N = 1 << n
        self.N = N
        self.B = bits(n)
        self.x = np.arange(N)
        # sign table (-1)^{b.x}
        self.H = 1 - 2 * ((self.B @ self.B.T) & 1)       # H[b, x]
        self.pc = np.array([bin(k).count("1") for k in range(N)])

    def sigma(self, a, b, v):
        """(sigma_(a,b) v)(x) = i^{a.b} (-1)^{b.x} v(x + a)."""
        return (1j) ** (self.pc[a & b] % 4) * self.H[b] * v[self.x ^ a]

    def sigma_all_anticommuting(self, a, b, w):
        """All sigma_P w for Hermitian Paulis P = (a', b') with <(a,b),(a',b')> = 1.
        Returns array (M, N)."""
        N = self.N
        out = []
        for ap in range(N):
            wa = w[self.x ^ ap]
            ph = (1j) ** (self.pc[ap & np.arange(N)] % 4)     # over b'
            # anticommute: parity(a & b') + parity(ap & b) == 1
            par = (self.pc[a & np.arange(N)] + self.pc[ap & b]) & 1
            bps = np.flatnonzero(par == 1)
            out.append(ph[bps, None] * self.H[bps] * wa[None, :])
        return np.concatenate(out, axis=0)

    def proj(self, a, b, eps, v):
        return (v + eps * self.sigma(a, b, v)) / 2


def support_size(v):
    return int(np.count_nonzero(np.abs(v) > TOL))


def keys_of(D, V):
    codes, ok, zero = D.normalize_codes(V)
    hi, lo = encode_codes(codes)
    return hi, lo


def dedupe_rows(D, V):
    """Remove duplicate rows (exact vector equality via normalized code + pivot value)."""
    if len(V) == 0:
        return V
    hi, lo = keys_of(D, V)
    # include the pivot value to distinguish scalar multiples
    nz = np.abs(V) > TOL
    first = np.argmax(nz, axis=1)
    piv = V[np.arange(len(V)), first]
    pr = np.round(piv.real * 4096).astype(np.int64)
    pi = np.round(piv.imag * 4096).astype(np.int64)
    key = np.stack([hi.astype(np.int64), lo.astype(np.int64), pr, pi], axis=1)
    _, idx = np.unique(key, axis=0, return_index=True)
    return V[np.sort(idx)]


class Rank3:
    def __init__(self, n, D=None):
        self.n = n
        self.N = 1 << n
        self.P = Paulis(n)
        self.D = D if D is not None else StabDict(n)
        self.stats = {"lookups": 0}

    def stab_or_zero(self, V):
        V = np.atleast_2d(V)
        self.stats["lookups"] += len(V)
        return self.D.is_stab_or_zero(V)

    def is_stab(self, v):
        return bool(self.D.is_stab(v[None, :])[0])

    def T(self, w, a, b, eps):
        """All stabilizer states t with Pi^eps_(a,b) t = w, w a stabilizer state in the
        eps eigenspace of sigma_(a,b)."""
        S = self.P.sigma_all_anticommuting(a, b, w)
        cand = np.concatenate([w[None, :], w[None, :] + S, w[None, :] - S], axis=0)
        cand = dedupe_rows(self.D, cand)
        ok = self.stab_or_zero(cand)
        assert ok.all(), "T(w) contains a non-stabilizer vector: theory error"
        # sanity: projections equal w
        pr = (cand + eps * np.stack([self.P.sigma(a, b, c) for c in cand])) / 2
        assert np.max(np.abs(pr - w[None, :])) < 1e-7
        return cand

    def all_hermitian_paulis_with_x(self):
        N = self.N
        for a in range(1, N):
            for b in range(N):
                yield a, b

    def enumerate_rank2(self, v):
        """All unordered pairs {r, t} of stabilizer rays with r + t = v, r, t nonzero,
        r not proportional to t.  Returns list of (r, t)."""
        found = []
        seen = set()
        N = self.N
        supp = np.flatnonzero(np.abs(v) > TOL)
        if len(supp) == 2:
            r = np.zeros(N, complex); r[supp[0]] = v[supp[0]]
            t = np.zeros(N, complex); t[supp[1]] = v[supp[1]]
            found.append((r, t)); seen.add(self._pairkey(r, t))
        # batch all projections w = Pi^eps_(a,b) v over ALL Hermitian Paulis except the
        # identity (Z-type ones are needed when v is itself a stabilizer state and one
        # term is a basis vector: then the other term's Lagrangian may equal G_v)
        A, Bq, E, W = [], [], [], []
        for a in range(N):
            for b in range(N):
                if a == 0 and b == 0:
                    continue
                self._append_proj(a, b, v, A, Bq, E, W)
        W = np.array(W)
        isz = ~(np.abs(W) > TOL).any(axis=1)
        isv = np.max(np.abs(W - v[None, :]), axis=1) < 1e-7
        ok = self.stab_or_zero(W) & ~isz & ~isv
        for k in np.flatnonzero(ok):
            a, b, eps, w = A[k], Bq[k], E[k], W[k]
            cand = self.T(w, a, b, eps)
            res = v[None, :] - cand
            good = self.stab_or_zero(res)
            nzres = (np.abs(res) > TOL).any(axis=1)
            for j in np.flatnonzero(good & nzres):
                r, t = res[j], cand[j]
                key = self._pairkey(r, t)
                if key in seen:
                    continue
                # independence: r not proportional to t
                if self._proportional(r, t):
                    continue
                seen.add(key)
                found.append((r, t))
        return found

    def _append_proj(self, a, b, v, A, Bq, E, W):
        sv = self.P.sigma(a, b, v)
        for eps in (1, -1):
            W.append((v + eps * sv) / 2); A.append(a); Bq.append(b); E.append(eps)

    def _vkey(self, v):
        hi, lo = keys_of(self.D, v[None, :])
        nz = np.abs(v) > TOL
        f = int(np.argmax(nz))
        return (int(hi[0]), int(lo[0]), round(v[f].real, 6), round(v[f].imag, 6))

    def _pairkey(self, r, t):
        k1, k2 = self._vkey(r), self._vkey(t)
        return (k1, k2) if k1 <= k2 else (k2, k1)

    @staticmethod
    def _proportional(r, t):
        nz = np.abs(r) > TOL
        f = int(np.argmax(nz))
        if abs(t[f]) < TOL:
            return False
        return np.max(np.abs(r - (r[f] / t[f]) * t)) < 1e-7

    def rank_le_2(self, v):
        if support_size(v) <= 2 or self.is_stab(v):
            return True
        return len(self.enumerate_rank2(v)) > 0

    def one_parameter(self, u, d):
        """All alpha with u - alpha d a stabilizer ray or zero; returns the list of alphas
        found (checked), using the exhaustive candidate set."""
        S = np.flatnonzero((np.abs(u) > TOL) | (np.abs(d) > TOL))
        cands = [0.37 + 0.61j]  # generic
        dn = np.flatnonzero(np.abs(d) > TOL)
        cands += list(u[dn] / d[dn])
        if len(S) >= 2:
            x0 = S[0]
            for y in S[1:]:
                for th in ROOTS:
                    den = d[x0] - th * d[y]
                    if abs(den) > TOL:
                        cands.append((u[x0] - th * u[y]) / den)
        cands = np.array(cands)
        V = u[None, :] - cands[:, None] * d[None, :]
        ok = self.stab_or_zero(V)
        return [c for c, o in zip(cands, ok) if o]

    def check_decomposition(self, psi, terms):
        """Verify psi is in the span of the given stabilizer vectors (exactly, by least
        squares with residual check) and they are stabilizer rays."""
        Tm = np.array(terms).T
        assert self.stab_or_zero(np.array(terms)).all()
        c, *_ = np.linalg.lstsq(Tm, psi, rcond=None)
        return np.max(np.abs(Tm @ c - psi)) < 1e-7, c

    def search(self, psi, verbose=True, stop_at_first=True):
        """Return list of decompositions of psi into <= 3 stabilizer rays (possibly empty)."""
        N = self.N
        results = []
        if self.is_stab(psi):
            return [[psi]]
        if support_size(psi) <= 3:
            supp = np.flatnonzero(np.abs(psi) > TOL)
            return [[np.eye(N)[x] * psi[x] for x in supp]]
        if self.rank_le_2(psi):
            decs = self.enumerate_rank2(psi)
            return [[r, t] for r, t in decs]
        t0 = time.time()
        pairs = list(self.all_hermitian_paulis_with_x())
        for k, (a, b) in enumerate(pairs):
            sv = self.P.sigma(a, b, psi)
            for eps in (1, -1):
                v = (psi + eps * sv) / 2
                if not (np.abs(v) > TOL).any():
                    continue  # sigma in the symmetry group
                if np.max(np.abs(v - psi)) < 1e-7:
                    continue
                vstab = self.is_stab(v)
                if vstab:
                    Tv = self.T(v, a, b, eps)
                    # case (i): psi - b' has rank <= 2
                    for bp in Tv:
                        res = psi - bp
                        if self.rank_le_2(res):
                            decs = self.enumerate_rank2(res) if not self.is_stab(res) else [(res,)]
                            results.append(("i", (a, b, eps), [bp] + list(decs[0])))
                            if verbose:
                                print(f"  FOUND (i) at a={a:0{self.n}b} b={b:0{self.n}b} eps={eps}")
                            if stop_at_first:
                                return results
                    # case (iii): one-parameter lift
                    for ia in range(len(Tv)):
                        for ib in range(len(Tv)):
                            if ia == ib:
                                continue
                            ap, bp = Tv[ia], Tv[ib]
                            u, d = psi - bp, ap - bp
                            for al in self.one_parameter(u, d):
                                if abs(al) < TOL or abs(al - 1) < TOL:
                                    continue
                                t1 = u - al * d
                                results.append(("iii", (a, b, eps), [al * ap, (1 - al) * bp, t1]))
                                if verbose:
                                    print(f"  FOUND (iii) at a={a:0{self.n}b} b={b:0{self.n}b} eps={eps}")
                                if stop_at_first:
                                    return results
                # case (ii): two-term decompositions of v, lifted
                decs = self.enumerate_rank2(v)
                for r, t in decs:
                    Tr = self.T(r, a, b, eps)
                    Tt = self.T(t, a, b, eps)
                    res = psi[None, None, :] - Tr[:, None, :] - Tt[None, :, :]
                    res = res.reshape(-1, N)
                    good = self.stab_or_zero(res)
                    for j in np.flatnonzero(good):
                        ir, it = divmod(j, len(Tt))
                        results.append(("ii", (a, b, eps), [Tr[ir], Tt[it], res[j]]))
                        if verbose:
                            print(f"  FOUND (ii) at a={a:0{self.n}b} b={b:0{self.n}b} eps={eps}")
                        if stop_at_first:
                            return results
            if verbose and (k + 1) % 128 == 0:
                print(f"  {k + 1}/{len(pairs)} X-parts done, {time.time() - t0:.0f}s, "
                      f"{self.stats['lookups']} lookups, {len(results)} found", flush=True)
        return results


def gvec(m):
    """g_m = indicator of {|y| <= 1} on m qubits."""
    v = np.zeros(1 << m, complex)
    v[0] = 1
    for i in range(m):
        v[1 << i] = 1
    return v


def wvec(m):
    v = np.zeros(1 << m, complex)
    for i in range(m):
        v[1 << i] = 1
    return v


def target(name):
    if name.startswith("gg_"):
        _, a, b = name.split("_")
        return np.kron(gvec(int(b)), gvec(int(a))), int(a) + int(b)
    if name.startswith("g_"):
        m = int(name[2:]); return gvec(m), m
    if name.startswith("w_"):
        m = int(name[2:]); return wvec(m), m
    if name.startswith("ww_"):
        _, a, b = name.split("_")
        return np.kron(wvec(int(b)), wvec(int(a))), int(a) + int(b)
    if name.startswith("rand_"):
        # random Gaussian-integer amplitudes on k random points of n qubits
        _, n, k, seed = name.split("_")
        n, k = int(n), int(k)
        rng = np.random.default_rng(int(seed))
        v = np.zeros(1 << n, complex)
        pts = rng.choice(1 << n, size=k, replace=False)
        v[pts] = rng.integers(1, 4, size=k) + 1j * rng.integers(0, 4, size=k)
        return v, n
    raise ValueError(name)


if __name__ == "__main__":
    name = sys.argv[1]
    mode = sys.argv[2] if len(sys.argv) > 2 else "rank3"
    psi, n = target(name)
    t0 = time.time()
    D = StabDict(n)
    print(f"{name}: n={n}, |supp|={support_size(psi)}, dictionary {D.size} states "
          f"({time.time() - t0:.1f}s)", flush=True)
    R = Rank3(n, D)
    if mode == "rank2":
        st = R.is_stab(psi)
        decs = [] if st else R.enumerate_rank2(psi)
        print(f"{name}: stabilizer={st}; two-term decompositions found: {len(decs)}; "
              f"chi<=2: {st or support_size(psi) <= 2 or len(decs) > 0}  "
              f"({time.time() - t0:.1f}s, {R.stats['lookups']} lookups)")
        for r, t in decs[:5]:
            print("   r supp", np.flatnonzero(np.abs(r) > TOL).tolist(),
                  " t supp", np.flatnonzero(np.abs(t) > TOL).tolist())
    else:
        stop = (len(sys.argv) <= 3) or sys.argv[3] != "all"
        res = R.search(psi, verbose=True, stop_at_first=stop)
        print(f"{name}: decompositions with <= 3 terms found: {len(res)}; "
              f"chi <= 3: {len(res) > 0}  ({time.time() - t0:.1f}s, "
              f"{R.stats['lookups']} lookups)", flush=True)
        for item in res[:3]:
            if isinstance(item, tuple):
                kind, q, terms = item
                okd, c = R.check_decomposition(psi, terms)
                print(f"   case {kind} q={q}: verified={okd}, coefficients={np.round(c, 4)}")
                for tt in terms:
                    print("     term supp", np.flatnonzero(np.abs(tt) > TOL).tolist(),
                          "values", np.round(tt[np.abs(tt) > TOL], 3).tolist()[:8])
