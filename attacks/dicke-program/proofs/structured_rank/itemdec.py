"""AllDec(phi, k) by the item method at constant excess (five qubits, k <= 5): every
decomposition of phi into k independent stabilizer rays with nonzero coefficients.

Item method (Note 6e, Proposition 8, one rank up). Let phi = sum_j c_j t_j be such a
decomposition. If some t_1 is not a basis vector, Lag(t_1) contains a Hermitian Pauli Q with
nonzero X-part outside the Pauli symmetry group G_phi; with eps the sign for which
Pi = Pi^eps_Q kills t_1, v = Pi phi = sum_{j >= 2} c_j p_j with p_j = Pi t_j zero or a ray in
the eps-eigenspace E_eps of Q, and t_j = p_j + l_j with l_j in {0} u {+- sigma_P p_j : P
anticommuting with Q} (Note 6e, Lemma 5: the fiber T(p_j, Q, eps)). The decomposition is
listed at the item (Q, eps) whatever the configuration of the survivors, so the union over
the items of a complete list of configurations is complete; and if a set B of items is such
that no stabilizer state has all its X-nonzero Lagrangian items inside B (itemdiag.py), the
items of B can be skipped. Decompositions all of whose terms are basis vectors (k = |supp
phi|) are added directly.

Configurations at one item. Exactly as in slicedec.py with the item geometry: the visible
elements are the survivors, their base rays are the p_j in the pool E_eps, the lifts of p
are L(p) = {0} u {+- sigma_P p : P anticommuting with Q} (so that T(p) = p + L(p)), and the
residual phi - sum_{surv} c_j (p_j + l_j) is the sum of the killed terms, at least one of
them (t_1), which must be j = k - m independent rays. Repeat-free configurations U = U_0 u E
u W (U_0 in AllDec(v, rho') with all terms in the pool, E new directions in the pool, W
further pool rays in the span) are enumerated with f = |W| free parameters: f = 0 with the
residual a ray (C++ scan), a two- or three-term decomposition (rank-2 / rank-3
enumerators), or a four-term one (recursion); f = 1 with Lemma 7 (j = 1) or P1 (j = 2);
f = 2 with P2 (j = 1). Proportional survivor projections (two terms in one fiber class)
reduce by the lift-difference lemma (two elements of a fiber differ by zero or a ray in
E_{-eps}, i.e. a killed ray) to configurations with one fewer survivor and one more killed
term, and are generated back by U1 and U2, so AllDec(phi, k) = U1*(Enum u U2(AllDec(phi,
k - 1))) over the items. The base lists AllDec(v, rho') for rho' <= 3 are the rank-2 and
rank-3 enumerators (filtered to pool terms); for rho' = 4 the item method recurses on v.
Symmetry: at a gg target the items are reduced to orbit representatives under the full
group S_a x S_b (fullsym.py) and the decompositions found are mapped across the orbit.

Everything is exact (Gaussian integers, exact ray test, exact linear algebra), and every
decomposition is re-verified before it is recorded.

CLI: run NAME K [--workers W] [--shard i/k] [--skip-classes 2] [--items k1,k2,...];
runtop NAME K [--workers W] [--skip-classes 2] [--skip-subclasses 1] [--items ...] [--no-subsym]
[--phase1-only] [--only-classes 3] [--parts-suffix X] (the phased, checkpointed top-level run;
skipping needs the coverage certificate of itemdiag.py, whose complement decompositions it adds
back; the sub-items of each representative are reduced by the stabilizer of its projection in
S_a x S_b unless --no-subsym); planted NAME K SEED [COUNT].
"""
import sys, os, time, json, itertools, math, hashlib
import numpy as np
import sr
import g3b
import slicedec as S
import fullsym
from slicedec import (gint, is_ray, ray_key, vec_key, normalize_ray, dec_key, states, state_vec, solve_exact,
                      common_denominator, frac_to_gint_scaled, annihilator, project_states, proportional_exact,
                      lemma7_batch, p1_batch, p2_batch, allsums, hash_join, split_inner, CZERO, Collector, log,
                      load_record, write_record, record_path, verify_all, ROOTS, independent, rank_exact)

RESULTS = S.RESULTS
_WORKERS = 1
_SHARD = None
_SKIP = set()            # top-level item classes skipped (coverage certificate)
_SUBSKIP = set()         # sub-level item classes skipped inside AllDec(v, 4) (coverage certificate)
_ITEMS = None
_COMPARE = None          # --compare=FILE: after a run, the list must equal that record's as sets of normalized term sets
_SUBSYM = True           # reduce the sub-items of each representative by the stabilizer of its projection (--no-subsym)
_PHASE1_ONLY = False     # stop runtop after phase 1 (validation of the sub-level)
_ONLY = None             # --only-classes=3: run only the representatives of these classes
_PARTS_SUFFIX = ""       # --parts-suffix=X: checkpoint directory itemdec_<label>_k<k>_parts_X
_SUBITEMS = None         # --sub-items=k1,k2: phase 1 only at these sub-item orbit representatives (smoke tests; records incomplete)
_POOL = {}
_FIB = {}
_MEMO = {}


# ----------------------------------------------------------------------------- item geometry

def sigma_all(n, a, b):
    """sigma_(a,b) applied to every dictionary state: (K, N) complex."""
    P = S.get_paulis(n)
    re, im = states(n)
    W = re.astype(float) + 1j * im.astype(float)
    return (1j) ** (P.pc[a & b] % 4) * P.H[b][None, :] * W[:, P.x ^ a]


def pool(n, a, b, eps):
    """Indices of the dictionary states in the eps-eigenspace of sigma_(a,b)."""
    key = (n, a, b, eps)
    if key not in _POOL:
        re, im = states(n)
        W = re.astype(float) + 1j * im.astype(float)
        Sv = sigma_all(n, a, b)
        _POOL[key] = np.flatnonzero((np.abs(Sv - eps * W) < 0.5).all(axis=1))
    return _POOL[key]


def anticommuting(n, a, b):
    """Pauli index pairs (a', b') anticommuting with (a, b)."""
    P = S.get_paulis(n)
    N = P.N
    out = []
    for ap in range(N):
        for bp in range(N):
            if ((P.pc[a & bp] + P.pc[ap & b]) & 1) == 1:
                out.append((ap, bp))
    return out


class ItemGeo:
    """The geometry of one item (Q = (a, b), eps) on n qubits."""

    def __init__(self, n, a, b, eps):
        self.n, self.a, self.b, self.eps = n, a, b, eps
        self.N = 1 << n
        self.P = S.get_paulis(n)
        self.anti = anticommuting(n, a, b)
        self.m1 = n
        self._lifts = {}

    def proj(self, v):
        """Pi v, kept integral by the caller's scaling (2 Pi v = v + eps sigma v)."""
        return gint(v + self.eps * self.P.sigma(self.a, self.b, v))

    def lifts(self, p):
        """{0} u {+- sigma_P p : P anticommuting with Q} for a pool ray p, deduplicated."""
        key = ray_key(p)
        if key in self._lifts:
            return self._lifts[key]
        rows = {}
        out = [np.zeros(self.N, dtype=complex)]
        rows[vec_key(out[0])] = True
        for ap, bp in self.anti:
            s = gint(self.P.sigma(ap, bp, p))
            for sg in (1, -1):
                v = gint(sg * s)
                k = vec_key(v)
                if k not in rows:
                    rows[k] = True
                    out.append(v)
        L = np.array(out)
        if len(self._lifts) < 50000:
            self._lifts[key] = L
        return L

    def term(self, u, c, lift):
        return c * (u + lift)

    def inv(self, R):
        return R

    def split(self, t):
        """(base ray or None, lift, coefficient) of a term t: p = Pi t = kappa u, t = kappa (u + l)."""
        p = self.proj(t)                       # 2 Pi t
        if not (np.abs(p) > 0.5).any():
            return None, None, None
        u = normalize_ray(p)
        f = int(np.flatnonzero(np.abs(u) > S.TOL)[0])
        kappa = p[f] / u[f] / 2                # Pi t = kappa u
        a = t / kappa
        assert np.max(np.abs(np.rint(a.real) - a.real)) < 1e-7 and np.max(np.abs(np.rint(a.imag) - a.imag)) < 1e-7
        return u, gint(gint(a) - u), kappa


_GEO = {}


def get_geo(n, a, b, eps):
    """ItemGeo per item, cached in the process (workers keep it across tasks)."""
    key = (n, a, b, eps)
    if key not in _GEO:
        if len(_GEO) > 64:
            _GEO.clear()
        _GEO[key] = ItemGeo(n, a, b, eps)
    return _GEO[key]


class SliceGeo:
    """The slice geometry of slicedec.py in the same interface (used by the controls)."""

    def __init__(self, n):
        self.n = n; self.N = 1 << n; self.m1 = n - 1

    def lifts(self, u):
        return S.lifts(u, self.m1)

    def term(self, u, c, lift):
        return c * S.unslice_top(u, lift)

    def inv(self, R):
        return S.unslice_top(np.zeros(1 << self.m1, dtype=complex), R)


# ----------------------------------------------------------------------------- handlers (item geometry)

def handle_config(G, Phi, v, k, U, add):
    m = len(U)
    j = k - m
    assert j >= 1
    sol = solve_exact(U, v)
    if sol is None:
        return
    c0, kernel = sol
    f = len(kernel)
    for i in range(m):
        if c0[i] == CZERO and all(kv[i] == CZERO for kv in kernel):
            return
    Ls = [G.lifts(u) for u in U]
    if f == 0:
        den = common_denominator(c0)
        handle_fixed(G, Phi, k, U, Ls, frac_to_gint_scaled(c0, den), den, j, add)
    else:
        handle_param(G, Phi, k, U, Ls, c0, kernel, j, add)


def handle_fixed(G, Phi, k, U, Ls, C, den, j, add):
    m = len(U)
    N = G.N
    scaled = [C[i] * (U[i][None, :] + Ls[i]) for i in range(m)]        # the full terms, scaled
    target = den * Phi
    h = split_inner(Ls) if m > 1 else 1
    SL, iL = allsums(scaled[:h], N)
    SR, iR = allsums(scaled[h:], N) if h < m else (np.zeros((1, N), dtype=complex), np.zeros((1, 0), dtype=np.int64))
    if j == 1 and S._CPP:
        for i, q in S._CPP.scan_pairs(target, SL, SR, G.n):
            R = gint(target - SL[i] - SR[q])
            pat = list(iL[i]) + list(iR[q])
            add(den, [scaled[t][pat[t]] for t in range(m)] + [R])
        return
    for q in range(len(SR)):
        R = target[None, :] - SR[q][None, :] - SL
        if j == 1:
            for i in np.flatnonzero(is_ray(R, G.n)):
                pat = list(iL[i]) + list(iR[q])
                add(den, [scaled[t][pat[t]] for t in range(m)] + [R[i]])
        else:
            cand = np.flatnonzero((np.abs(R) > 0.5).any(axis=1))
            if j == 2 and len(cand):
                cand = cand[g3b.rank2_filter(S.get_rank3(G.n), R[cand])]
            for i in cand:
                for den2, T2 in alldec_any(R[i], j, G.n):
                    pat = list(iL[i]) + list(iR[q])
                    add(den * den2, [den2 * scaled[t][pat[t]] for t in range(m)] + list(T2))


def handle_param(G, Phi, k, U, Ls, c0, kernel, j, add):
    m = len(U)
    f = len(kernel)
    N = G.N
    den = common_denominator(c0 + [x for kv in kernel for x in kv])
    C0 = frac_to_gint_scaled(c0, den)
    Kp = [frac_to_gint_scaled(kv, den) for kv in kernel]
    target = den * Phi
    full = [U[t][None, :] + Ls[t] for t in range(m)]
    h = split_inner(Ls)
    SLc, iL = allsums([C0[t] * full[t] for t in range(h)], N)
    SLk = [allsums([Kp[p][t] * full[t] for t in range(h)], N)[0] for p in range(f)]
    if h < m:
        SRc, iR = allsums([C0[t] * full[t] for t in range(h, m)], N)
        SRk = [allsums([Kp[p][t] * full[t] for t in range(h, m)], N)[0] for p in range(f)]
    else:
        SRc, iR = np.zeros((1, N), dtype=complex), np.zeros((1, 0), dtype=np.int64)
        SRk = [np.zeros((1, N), dtype=complex) for p in range(f)]
    if f == 1 and j == 0 and S._CPP:
        for i, q in S._CPP.scan_prop(-SLc, SLk[0], target[None, :] - SRc, SRk[0]):
            u = gint(target - SRc[q] - SLc[i]); d = gint(SLk[0][i] + SRk[0][q])
            good, num, dnm = proportional_exact(u[None, :], d[None, :])
            assert good[0]
            a = num[0] * np.conj(dnm[0]); den2 = int(round((dnm[0] * np.conj(dnm[0])).real))
            pat = list(iL[i]) + list(iR[q])
            coeffs = [den2 * C0[t] + a * Kp[0][t] for t in range(m)]
            if any(abs(c) < 0.5 for c in coeffs):
                continue
            add(den * den2, [coeffs[t] * full[t][pat[t]] for t in range(m)])
        return
    for q in range(len(SRc)):
        u = target[None, :] - SRc[q][None, :] - SLc
        d = [SLk[p] + SRk[p][q][None, :] for p in range(f)]
        for i, alphas, inv_terms, den2 in S.solve_params(u, d, j, G.n):
            pat = list(iL[i]) + list(iR[q])
            coeffs = [den2 * C0[t] + sum(alphas[p] * Kp[p][t] for p in range(f)) for t in range(m)]
            if any(abs(c) < 0.5 for c in coeffs):
                continue
            add(den * den2, [coeffs[t] * full[t][pat[t]] for t in range(m)] + list(inv_terms))


def alldec_any(v, k, n, label=""):
    """AllDec(v, k) for a residual: rank enumerators for k <= 3, the item method for k >= 4."""
    v = gint(v)
    if k <= 3:
        return S.alldec(v, k, n)
    return alldec_items(v, k, n, label)


# ----------------------------------------------------------------------------- configurations at one item

def extra_configs(G, U0, nE, nW, pool_idx):
    """As slicedec.extra_configs, with the candidate rays restricted to the pool."""
    n = G.n
    re, im = states(n)
    if nE == 0 and nW == 0:
        yield [], []
        return
    keys0 = set(ray_key(u) for u in U0)
    K = annihilator(U0)
    Wre = re[pool_idx].astype(float); Wim = im[pool_idx].astype(float)
    Kr, Ki = np.rint(K.real), np.rint(K.imag)
    Pr = gint((Wre @ Kr.T - Wim @ Ki.T) + 1j * (Wre @ Ki.T + Wim @ Kr.T))
    nz = np.abs(Pr) > 0.5
    inspan = ~nz.any(axis=1)
    if nE == 0:
        extras = [state_vec(n, pool_idx[i]) for i in np.flatnonzero(inspan)]
        extras = [w for w in extras if ray_key(w) not in keys0]
        for comb in itertools.combinations(range(len(extras)), nW):
            yield [], [extras[i] for i in comb]
        return
    # projective classes modulo span U0 within the pool
    classes = {}
    for i in np.flatnonzero(~inspan):
        row = Pr[i]
        f = int(np.argmax(nz[i]))
        p = row[f]
        n2 = int(round((p * p.conjugate()).real))
        q = gint(row * p.conjugate())
        ints = [(int(q[x].real), int(q[x].imag)) for x in range(len(row))]
        g = n2
        for a_, b_ in ints:
            g = math.gcd(g, abs(a_)); g = math.gcd(g, abs(b_))
        key = tuple((a_ // g, b_ // g) for a_, b_ in ints) + (n2 // g,)
        classes.setdefault(key, []).append(int(pool_idx[i]))
    if nE == 1:
        for key, members in classes.items():
            if len(members) < nW + 1:
                continue
            for comb in itertools.combinations(members, nW + 1):
                rays = [state_vec(n, i) for i in comb]
                yield [rays[0]], rays[1:]
        return
    raise NotImplementedError("nE >= 2 at the item level is not needed for k <= 5 with chi(v) >= 2")


def enum_item(G, Phi, v, k, bases, add, pool_idx):
    """Repeat-free configurations at one item: survivors U = U_0 u E u W with m <= k - 1."""
    for rho_p, blist in bases.items():
        for den0, T0 in blist:
            U0 = [S.ray_coeff(T)[0] for T in T0]
            for nE in range(0, k - 1 - rho_p + 1):
                for nW in range(0, k - 1 - rho_p - nE + 1):
                    if nE >= 1 and nW == 0:
                        continue
                    for E, Wset in extra_configs(G, U0, nE, nW, pool_idx):
                        handle_config(G, Phi, v, k, U0 + E + Wset, add)


def split_terms(G, T):
    """Per term: (u or None, lift, kappa) with t = kappa (u + lift) for survivors, None for killed."""
    out = []
    for t in T:
        u, l, kappa = G.split(t)
        if u is None or isinstance(u, str):
            out.append((None, None, None))
        else:
            out.append((u, l, kappa))
    return out


def unmerge_U2_one(G, Phi, den, T, add):
    """U2 at one item: a killed term c_d d becomes -c s_1 + c s_2 with s_i = e + l_i, e a pool ray,
    l_1 != l_2 in L(e), l_2 - l_1 = kappa d."""
    parts = split_terms(G, T)
    n = G.n
    for idx, (u, l, kappa) in enumerate(parts):
        if u is not None:
            continue
        dvec = T[idx]
        key = ray_key(dvec)
        if key not in _FIB:
            _FIB[key] = u2_candidates_item(G, normalize_ray(dvec))
        others = [T[q] for q in range(len(T)) if q != idx]
        for (e, l1, l2) in _FIB[key]:
            diff = gint(l2 - l1)
            good, num, dnm = proportional_exact(dvec[None, :], diff[None, :])
            if not good[0]:
                continue
            cnum = num[0] * np.conj(dnm[0])
            den2 = int(round((dnm[0] * np.conj(dnm[0])).real))
            add(den * den2, [den2 * t for t in others] + [-cnum * (e + l1), cnum * (e + l2)])


def u2_candidates_item(G, d0):
    """All (e, l1, l2): e a pool ray, l1 != l2 in L(e), l2 - l1 proportional to d0. The slice
    generator produces the superset over all Pauli lifts {mu sigma_P e}; keep the pairs whose
    lifts are in L(e) and whose e lies in the pool."""
    cand = S.u2_candidates(d0, G.n)
    pidx = set(int(i) for i in pool(G.n, G.a, G.b, G.eps))
    out = []
    for (e, v1, v2) in cand:
        i = S.ray_index(e[None, :], G.n)[0]
        if int(i) not in pidx:
            continue
        L = G.lifts(e)
        keys = set(vec_key(x) for x in L)
        if vec_key(v1) in keys and vec_key(v2) in keys:
            out.append((e, v1, v2))
    return out


def closure_U1(G, col, Phi):
    """U1 closure in the item geometry."""
    queue = list(col.found.values())
    while queue:
        den, T = queue.pop()
        parts = split_terms(G, T)
        killed = [q for q, (u, l, kap) in enumerate(parts) if u is None]
        surv = [q for q, (u, l, kap) in enumerate(parts) if u is not None]
        for qi in killed:
            dvec = T[qi]
            for qv in surv:
                u, l, kappa = parts[qv]
                L = G.lifts(u)
                diff = L - l[None, :]
                good, num, dnm = proportional_exact(np.broadcast_to(dvec, diff.shape), diff)
                for i2 in np.flatnonzero(good):
                    cnum = num[i2] * np.conj(dnm[i2])
                    den2 = int(round((dnm[i2] * np.conj(dnm[i2])).real))
                    new_mu = den2 * kappa - cnum
                    if abs(new_mu) < 0.5:
                        continue
                    others = [den2 * T[q] for q in range(len(T)) if q not in (qi, qv)]
                    Tn = others + [new_mu * (u + l), cnum * (u + L[i2])]
                    if col.add(den * den2, Tn):
                        queue.append(col.found[dec_key([gint(t) for t in Tn])])


# ----------------------------------------------------------------------------- the item recursion

def item_task(args):
    """All decompositions found at one item (configurations plus U2 from the lower list)."""
    phi, k, n, kidx, lower, label = args[:6]
    skip = args[6] if len(args) > 6 else _SKIP
    a, b, eps = g3b.items(n)[kidx]
    G = get_geo(n, a, b, eps)
    Phi = 2 * phi
    v = G.proj(phi)                                   # 2 Pi phi
    col = Collector(Phi, n)
    t0 = time.time()
    info = {"k": kidx, "item": [a, b, eps]}
    if not (np.abs(v) > 0.5).any() or np.max(np.abs(v - Phi)) < 0.5:
        info["status"] = "symmetry"
        return kidx, [], info, time.time() - t0
    pidx = pool(n, a, b, eps)
    pkeys = set(int(i) for i in pidx)
    bases = {}
    cls = None
    for rho_p in range(1, k):
        if cls is not None and cls in skip:
            break                                     # skipped class: no further base lists
        decs = alldec_any(v, rho_p, n, "")
        if decs and cls is None:
            cls = rho_p
        kept = []
        for den0, T0 in decs:
            idx = S.ray_index(np.array([normalize_ray(t) for t in T0]), n)
            if all(int(i) in pkeys for i in idx):
                kept.append((den0, T0))
        bases[rho_p] = kept
    info["chi_v"] = cls
    info["bases"] = {r: len(bl) for r, bl in bases.items()}
    if cls is not None and cls in skip:
        info["status"] = f"skipped class {cls}"
        return kidx, [], info, time.time() - t0
    enum_item(G, Phi, v, k, bases, col.add, pidx)
    info["enum_found"] = len(col.found)
    for den, T in lower:
        unmerge_U2_one(G, Phi, den, [2 * t for t in T], col.add)
    info["after_u2"] = len(col.found)
    closure_U1(G, col, Phi)
    info["after_u1"] = len(col.found)
    info["status"] = "done"
    # rescale to phi: terms sum to den * 2 phi; record as (2 den, T)
    out = [(2 * den, T) for den, T in col.found.values()]
    return kidx, out, info, time.time() - t0


def alldec_items(phi, k, n, label="", shard=None):
    """All k-term decompositions of phi by the item method (k >= 4)."""
    phi = gint(phi)
    key = (n, k, vec_key(phi))
    if key in _MEMO:
        return _MEMO[key]
    rp = S.find_record(label, k) if (label and (label, k) != S._NO_RECORD) else None
    if rp:
        rec, decs = load_record(rp)
        assert rec.get("complete"), f"{rp} is not complete"
        out = verify_all(decs, phi, k, n)
        _MEMO[key] = out
        log(f"alldec_items({label}, k={k}): {len(out)} loaded from {os.path.basename(rp)}")
        return out
    t0 = time.time()
    col = Collector(phi, n)
    supp = np.flatnonzero(np.abs(phi) > 0.5)
    if len(supp) == k:
        col.add(1, [np.eye(1 << n, dtype=complex)[x] * phi[x] for x in supp])
    cover = None
    if _SKIP and label:
        cover = coverage_record(label, k)
        assert cover is not None, f"skipping classes needs results/itemdiag_{label}_coverage_k{k}.json"
        assert set(cover["skipped_classes"]) >= _SKIP, (cover["skipped_classes"], _SKIP)
        for den, T in decs_from_json(cover["top_complement_decompositions"]):
            col.add(den, T)
        log(f"  coverage certificate sha256 {cover['sha256'][:16]}: classes {sorted(_SKIP)} skipped, "
            f"{cover['top_complement_count']} complement decompositions added")
    lower = alldec_any(phi, k - 1, n, label) if k - 1 >= 1 else []
    its = g3b.items(n)
    if label and label.startswith("gg_"):
        import fullsym
        orbits = fullsym.item_orbits(label)
        reps = sorted(orbits)
        _, A, B = label.split("_")
        aa, bb = int(A) + 1, int(B) + 1
    else:
        orbits = {kk: [(kk, None)] for kk in range(len(its))}
        reps = list(range(len(its)))
    if _ITEMS is not None:
        reps = [r for r in reps if r in _ITEMS]
    if shard:
        reps = reps[shard[0]::shard[1]]
    log(f"  items {label or 'vec'} k={k} n={n}: {len(its)} items, {len(reps)} representatives to run"
        + (f" (shard {shard[0]} of {shard[1]})" if shard else ""))
    tasks = [(phi, k, n, r, lower, label) for r in reps]
    infos = {}
    found_at = {}
    done = 0
    if _WORKERS > 1 and len(tasks) > 1:
        import multiprocessing as mp
        with mp.get_context("fork").Pool(_WORKERS) as pool_:
            for kidx, decs, info, secs in pool_.imap_unordered(item_task, tasks):
                infos[kidx] = dict(info, seconds=round(secs, 1))
                found_at[kidx] = decs
                done += 1
                log(f"    item {kidx} {info.get('status')} chi(v)={info.get('chi_v')} bases={info.get('bases')} "
                    f"found={len(decs)} ({secs:.0f}s) [{done}/{len(tasks)}]")
    else:
        for t in tasks:
            kidx, decs, info, secs = item_task(t)
            infos[kidx] = dict(info, seconds=round(secs, 1))
            found_at[kidx] = decs
            done += 1
            log(f"    item {kidx} {info.get('status')} chi(v)={info.get('chi_v')} bases={info.get('bases')} "
                f"found={len(decs)} ({secs:.0f}s) [{done}/{len(tasks)}]")
    # map across orbits and collect
    for kidx, decs in found_at.items():
        for den, T in decs:
            col.add(den, T)
            if label and label.startswith("gg_"):
                import fullsym
                for k2, idxmap in orbits[kidx]:
                    if idxmap is None or k2 == kidx:
                        continue
                    col.add(den, [gint(fullsym.act_fast(t, idxmap, aa, bb)) for t in T])
    out = list(col.found.values())
    _MEMO[key] = out
    log(f"alldec_items({label or 'vec'}, k={k}, n={n}): {len(out)} decompositions ({time.time() - t0:.0f}s)")
    alldec_items.last_infos = infos
    alldec_items.last_cover = cover["sha256"] if cover else None
    return out


alldec_items.last_infos = {}


# ----------------------------------------------------------------------------- two-phase parallel top-level run

_CTX = {}


def _phase0_task(r):
    """Item representative r of the top target: v = 2 Pi phi, pool, the bases AllDec(v, rho') for
    rho' <= 3 filtered to the pool, and chi(v) (the smallest rho' with a base)."""
    phi, k, n = _CTX["phi"], _CTX["k"], _CTX["n"]
    a, b, eps = g3b.items(n)[r]
    G = get_geo(n, a, b, eps)
    v = G.proj(phi)
    if not (np.abs(v) > 0.5).any() or np.max(np.abs(v - 2 * phi)) < 0.5:
        return r, None
    pidx = pool(n, a, b, eps)
    pkeys = set(int(i) for i in pidx)
    bases = {}
    chi = None
    for rho_p in range(1, min(k - 1, 3) + 1):
        if chi is not None and (chi in _SKIP or (_ONLY is not None and chi not in _ONLY)):
            break                                     # skipped class: no further base lists
        decs = S.alldec(v, rho_p, n)
        if decs and chi is None:
            chi = rho_p
        bases[rho_p] = [(d0, T0) for d0, T0 in decs
                        if all(int(i) in pkeys for i in S.ray_index(np.array([normalize_ray(t) for t in T0]), n))]
    if chi is None:
        chi = 4
    return r, {"v": v, "chi": chi, "bases": bases, "pool": pidx}


def _phase1_task(args):
    """Sub-item kk of the rank-4 enumeration of v (the base list rho' = 4 of representative r):
    the list found at kk and its images at the other sub-items of the orbit of kk under the
    stabilizer of v, as compact rows written to parts/rep_<r>/sub_<kk>.npz (the parent only
    records the file)."""
    r, kk = args
    n = _CTX["n"]
    aa, bb = _CTX["ab"]
    v = _CTX["reps"][r]["v"]
    lower = S.alldec(v, 3, n)                  # cached in the forked parent's memo when present
    kidx, decs, inf, secs = item_task((v, 4, n, kk, lower, "", _SUBSKIP))
    t1 = time.time()
    parts = [compact_rows(decs, n)]
    for kk2, idx in _CTX["suborb"][r][kk]:
        if idx is not None and kk2 != kk and decs:
            img = [(den, [gint(fullsym.act_fast(t, idx, aa, bb)) for t in T]) for den, T in decs]
            parts.append(compact_rows(img, n))
    rows = unique_rows(*concat_rows(parts))
    fn = os.path.join(_CTX["partsdir"], f"rep_{r}", f"sub_{kk}.npz")
    np.savez_compressed(fn + ".tmp.npz", idx=rows[0], cre=rows[1], cim=rows[2], den=rows[3])
    os.replace(fn + ".tmp.npz", fn)
    inf = dict(inf, seconds=round(secs, 1), map_seconds=round(time.time() - t1, 1), found=len(decs), rows=int(len(rows[0])))
    return r, kk, inf, fn


def _phase2_task(args):
    """One configuration source at the top level: ('enum', r, rho', base index) or ('u2', r, i)."""
    kind, r, x, y = args
    tid = f"{kind}:{x}:{y}"
    phi, k, n = _CTX["phi"], _CTX["k"], _CTX["n"]
    a, b, eps = g3b.items(n)[r]
    G = get_geo(n, a, b, eps)
    Phi = 2 * phi
    info = _CTX["reps"][r]
    v = info["v"]
    col = Collector(Phi, n)
    t0 = time.time()
    if kind == "enum":
        if x == 4:
            den0, T0 = expand_rows(*info["bases4"], n, which=[y])[0]
        else:
            den0, T0 = info["bases"][x][y]
        U0 = [S.ray_coeff(T)[0] for T in T0]
        rho_p = len(U0)
        for nE in range(0, k - 1 - rho_p + 1):
            for nW in range(0, k - 1 - rho_p - nE + 1):
                if nE >= 1 and nW == 0:
                    continue
                for E, Wset in extra_configs(G, U0, nE, nW, info["pool"]):
                    handle_config(G, Phi, v, k, U0 + E + Wset, col.add)
    else:                                            # U2 from a chunk of the lower list
        for den, T in _CTX["lower_phi"][y * U2_CHUNK:(y + 1) * U2_CHUNK]:
            unmerge_U2_one(G, Phi, den, [2 * t for t in T], col.add)
    return r, tid, list(col.found.values()), time.time() - t0


U2_CHUNK = 64


def _closure_task(args):
    r, decs = args
    phi, n = _CTX["phi"], _CTX["n"]
    a, b, eps = g3b.items(n)[r]
    G = get_geo(n, a, b, eps)
    col = Collector(2 * phi, n)
    for den, T in decs:
        col.add(den, T)
    closure_U1(G, col, 2 * phi)
    return r, list(col.found.values())


def _pool_map(fn, tasks, desc, every=None):
    """Results of fn over the tasks as they complete (a generator, so that the caller's
    checkpoint writes happen during the phase, not after it)."""
    t0 = time.time()
    every = every or max(1, len(tasks) // 50)
    if _WORKERS > 1 and len(tasks) > 1:
        import multiprocessing as mp
        with mp.get_context("fork").Pool(_WORKERS) as pool_:
            for i, res in enumerate(pool_.imap_unordered(fn, tasks)):
                yield res
                if (i + 1) % every == 0 or i + 1 == len(tasks):
                    log(f"    {desc}: {i + 1}/{len(tasks)} ({time.time() - t0:.0f}s)")
    else:
        for i, t in enumerate(tasks):
            yield fn(t)
            if (i + 1) % every == 0 or i + 1 == len(tasks):
                log(f"    {desc}: {i + 1}/{len(tasks)} ({time.time() - t0:.0f}s)")


def subdir(label, k):
    d = os.path.join(RESULTS, f"itemdec_{label}_k{k}_parts" + (f"_{_PARTS_SUFFIX}" if _PARTS_SUFFIX else ""))
    os.makedirs(d, exist_ok=True)
    return d


def decs_from_json(lst):
    """Inverse of slicedec.record: [{terms, coefficients}] -> [(den, T)]."""
    from fractions import Fraction
    out = []
    for d in lst:
        fr = [(Fraction(cr), Fraction(ci)) for cr, ci in d["coefficients"]]
        den = common_denominator(fr)
        terms = [gint(complex(a * den, b * den) * (np.array(re_, dtype=float) + 1j * np.array(im_, dtype=float)))
                 for (re_, im_), (a, b) in zip(d["terms"], fr)]
        out.append((den, terms))
    return out


def ckpt_load(path):
    """Finished tasks of a phase at one representative: {id: line dict} from a JSONL checkpoint
    (a truncated last line is ignored)."""
    done = {}
    if os.path.exists(path):
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    d = json.loads(line)
                except json.JSONDecodeError:
                    break
                done[d["id"]] = d
    return done


def ckpt_append(fh, d):
    fh.write(json.dumps(d) + "\n")
    fh.flush()


def coverage_record(label, k):
    """The coverage certificate itemdiag_<label>_coverage_k<k>.json (required when classes are
    skipped): returns the loaded record or None."""
    fn = os.path.join(RESULTS, f"itemdiag_{label}_coverage_k{k}.json")
    return json.load(open(fn)) if os.path.exists(fn) else None


# ----------------------------------------------------------------------------- compact rows (phase 1 data flow)

def compact_rows(decs, n):
    """Rows (idx, cre, cim, den) of a list of (den, T): dictionary indices of the k terms,
    their coefficients den c_j as Gaussian integers (the dictionary rows have first nonzero
    entry 1, so den c_j is the term's entry there), each row sorted by the term indices.
    Independent terms determine the coefficients, so the sorted index tuple identifies the
    decomposition."""
    if not decs:
        return (np.zeros((0, 0), dtype=np.int64), np.zeros((0, 0), dtype=np.int64),
                np.zeros((0, 0), dtype=np.int64), np.zeros(0, dtype=np.int64))
    k = len(decs[0][1])
    T = np.array([gint(t) for _, T in decs for t in T])
    idx = S.ray_index(T, n)
    re, im = states(n)
    rows = np.arange(len(T))
    f = np.argmax((re[idx] != 0) | (im[idx] != 0), axis=1)
    p = re[idx, f].astype(float) + 1j * im[idx, f].astype(float)
    c = T[rows, f] / p
    cre = np.rint(c.real).astype(np.int64); cim = np.rint(c.imag).astype(np.int64)
    assert np.max(np.abs(c - (cre + 1j * cim))) < 1e-6
    idx = idx.reshape(-1, k); cre = cre.reshape(-1, k); cim = cim.reshape(-1, k)
    den = np.array([d for d, _ in decs], dtype=np.int64)
    order = np.argsort(idx, axis=1)
    return (np.take_along_axis(idx, order, 1), np.take_along_axis(cre, order, 1),
            np.take_along_axis(cim, order, 1), den)


def expand_rows(idx, cre, cim, den, n, which=None):
    """The (den, T) list of compact rows (all, or the rows `which`)."""
    re, im = states(n)
    sel = range(len(idx)) if which is None else which
    out = []
    for q in sel:
        T = [(re[i].astype(float) + 1j * im[i].astype(float)) * complex(cre[q, j], cim[q, j]) for j, i in enumerate(idx[q])]
        out.append((int(den[q]), T))
    return out


def concat_rows(parts):
    parts = [p for p in parts if len(p[0])]
    if not parts:
        return (np.zeros((0, 0), dtype=np.int64),) * 3 + (np.zeros(0, dtype=np.int64),)
    return tuple(np.concatenate([p[i] for p in parts]) for i in range(4))


def unique_rows(idx, cre, cim, den):
    """Distinct decompositions by the sorted term-index key (first occurrence kept)."""
    if len(idx) == 0:
        return idx, cre, cim, den
    _, first = np.unique(idx, axis=0, return_index=True)
    first.sort()
    return idx[first], cre[first], cim[first], den[first]


def write_compact_record(name, k, n, rows, seconds, extra, path):
    """A record in the compact format of slicedec.write_record (JSON header + .npz payload),
    readable by load_record, without expanding the decompositions."""
    idx, cre, cim, den = rows
    out = {"target": name, "k": k, "n": n, "count": int(len(idx)), "complete": True, "method": "itemdec",
           "seconds": round(seconds, 1)}
    out.update(extra or {})
    pz = path.replace(".json", ".npz")
    np.savez_compressed(pz, idx=idx, cre=cre, cim=cim, den=den)
    out["payload"] = os.path.basename(pz)
    out["payload_sha256"] = hashlib.sha256(open(pz, "rb").read()).hexdigest()
    out["decompositions"] = []
    out["sha256"] = sr.sha(out)
    with open(path, "w") as f:
        json.dump(out, f)
    return path, out


def load_compact(path):
    """(header, (idx, cre, cim, den)) of a compact record."""
    rec = json.load(open(path))
    pz = os.path.join(os.path.dirname(path), rec["payload"])
    assert rec["payload_sha256"] == hashlib.sha256(open(pz, "rb").read()).hexdigest()
    z = np.load(pz)
    return rec, (z["idx"], z["cre"], z["cim"], z["den"])


def run_top(phi, k, n, label, shard=None):
    """The top-level item run of a gg target in phases, with the work split over (item,
    sub-item) and (item, base) tasks, checkpointed per representative under
    results/itemdec_<label>_k<k>_parts/."""
    import fullsym
    phi = gint(phi)
    t0 = time.time()
    orbits = fullsym.item_orbits(label)
    reps = sorted(orbits)
    _, A, B = label.split("_")
    aa, bb = int(A) + 1, int(B) + 1
    if _ITEMS is not None:
        reps = [r for r in reps if r in _ITEMS]
    if shard:
        reps = reps[shard[0]::shard[1]]
    cover = coverage_record(label, k)
    if _SKIP or _SUBSKIP:
        assert cover is not None, f"skipping classes needs results/itemdiag_{label}_coverage_k{k}.json"
        assert set(cover["skipped_classes"]) >= _SKIP and set(cover["skipped_subclasses"]) >= _SUBSKIP, \
            (cover["skipped_classes"], cover["skipped_subclasses"], _SKIP, _SUBSKIP)
        cover_sub = {e["k"]: e for e in cover["sub"]}
        log(f"coverage certificate sha256 {cover['sha256'][:16]}: top classes {sorted(_SKIP)} "
            f"(covered states {len(cover['top_covered_states'])}, complement {cover['top_complement_count']}), "
            f"sub-classes {sorted(_SUBSKIP)}")
    lower_phi = alldec_any(phi, k - 1, n, label)
    _CTX.update(dict(phi=phi, k=k, n=n, reps={}, lower_phi=lower_phi))
    log(f"top-level item run {label} k={k}: {len(reps)} representatives" + (f" (shard {shard})" if shard else "")
        + f", lower list {len(lower_phi)}")
    d = subdir(label, k)
    # phase 0
    for r, info in _pool_map(_phase0_task, reps, "phase 0 (projections, bases rho' <= 3)", every=10):
        if info is not None:
            _CTX["reps"][r] = info
    active = [r for r in reps if r in _CTX["reps"]]
    chis = {}
    for r in active:
        chis[_CTX["reps"][r]["chi"]] = chis.get(_CTX["reps"][r]["chi"], 0) + 1
    log(f"  classes chi(v) over the representatives: {chis}")
    skipped = [r for r in active if _CTX["reps"][r]["chi"] in _SKIP]
    active = [r for r in active if _CTX["reps"][r]["chi"] not in _SKIP]
    if skipped:
        log(f"  skipped {len(skipped)} representatives of classes {sorted(_SKIP)} (coverage argument)")
    if _ONLY is not None:
        active = [r for r in active if _CTX["reps"][r]["chi"] in _ONLY]
        log(f"  only classes {sorted(_ONLY)}: {len(active)} representatives")
    # phase 1: AllDec(v, 4) for every active representative, checkpointed per sub-item orbit
    _CTX["ab"] = (aa, bb)
    _CTX["partsdir"] = d
    if k - 1 >= 4:
        need = []
        for r in active:
            fn = os.path.join(d, f"base4_rep_{r}.json")
            if os.path.exists(fn):
                rec, rows = load_compact(fn)
                _CTX["reps"][r]["bases4"] = rows
            else:
                need.append(r)
        for r in need:
            S.alldec(_CTX["reps"][r]["v"], 3, n)          # warm the memo before forking
        suborb = {}
        symstat = {}
        Gall = fullsym.group(aa, bb) if _SUBSYM else None
        tasks = []
        fhs = {}
        lines = {}
        for r in need:
            v = _CTX["reps"][r]["v"]
            os.makedirs(os.path.join(d, f"rep_{r}"), exist_ok=True)
            if _SUBSYM:
                stab = fullsym.stabilizer(v, aa, bb, Gall)
                suborb[r] = fullsym.sub_orbits(stab, aa, bb)
                symstat[r] = {"stabilizer_order": len(stab), "sub_item_orbits": len(suborb[r])}
            else:
                suborb[r] = {kk: [(kk, None)] for kk in range(len(g3b.items(n)))}
                symstat[r] = {"stabilizer_order": 1, "sub_item_orbits": len(suborb[r])}
            done = ckpt_load(os.path.join(d, f"base4_rep_{r}.jsonl"))
            done = {kk: line for kk, line in done.items() if os.path.exists(line["file"])}
            for kk in done:
                assert kk in suborb[r], f"checkpoint of rep {r} has sub-item {kk}, not a representative of the current reduction"
            lines[r] = done
            tasks += [(r, kk) for kk in suborb[r] if kk not in done and (_SUBITEMS is None or kk in _SUBITEMS)]
            fhs[r] = open(os.path.join(d, f"base4_rep_{r}.jsonl"), "a")
            log(f"    rep {r}: stabilizer of order {symstat[r]['stabilizer_order']}, {len(suborb[r])} sub-item orbits"
                + (f", {len(done)} resumed from the checkpoint" if done else ""))
        _CTX["suborb"] = suborb
        log(f"  phase 1: AllDec(v, 4) for {len(need)} representatives, {len(tasks)} sub-item tasks")
        for r, kk, inf, fn in _pool_map(_phase1_task, tasks, "phase 1", every=max(1, len(tasks) // 100)):
            lines[r][kk] = {"id": kk, "info": inf, "file": fn}
            ckpt_append(fhs[r], lines[r][kk])
        for fh in fhs.values():
            fh.close()
        for r in need:
            v = _CTX["reps"][r]["v"]
            t1 = time.time()
            parts = []
            for kk, line in sorted(lines[r].items()):
                z = np.load(line["file"])
                parts.append((z["idx"], z["cre"], z["cim"], z["den"]))
            extra_decs = []
            supp = np.flatnonzero(np.abs(v) > 0.5)
            if len(supp) == 4:
                extra_decs.append((1, [np.eye(1 << n, dtype=complex)[x] * v[x] for x in supp]))
            if _SUBSKIP:
                assert r in cover_sub, f"representative {r} has no sub-level coverage entry"
                extra_decs += decs_from_json(cover_sub[r].get("complement_decompositions", []))
            if extra_decs:
                parts.append(compact_rows(verify_all(extra_decs, v, 4, n), n))
            rows = unique_rows(*concat_rows(parts))
            n_all = len(rows[0])
            pk = np.isin(rows[0], _CTX["reps"][r]["pool"]).all(axis=1) if n_all else np.zeros(0, dtype=bool)
            rows = tuple(x[pk] for x in rows)
            _CTX["reps"][r]["bases4"] = rows
            subinfo = {kk: line["info"] for kk, line in lines[r].items()}
            write_compact_record(f"{label}_rep{r}_v", 4, n, rows, sum(x["seconds"] for x in subinfo.values()),
                                 {"all_decompositions_of_v": int(n_all), "sub_items": subinfo,
                                  "sub_symmetry": symstat[r], "skipped_subclasses": sorted(_SUBSKIP),
                                  "coverage_sha256": cover["sha256"] if (cover and _SUBSKIP) else None,
                                  "merge_seconds": round(time.time() - t1, 1),
                                  "complete": _SUBITEMS is None},
                                 os.path.join(d, f"base4_rep_{r}.json"))
            log(f"    rep {r}: AllDec(v, 4) = {n_all}, {len(rows[0])} with all terms in the pool ({time.time() - t1:.0f}s merge)")
    if _PHASE1_ONLY:
        log(f"top-level item run {label} k={k}: stopped after phase 1 ({time.time() - t0:.0f}s)")
        return None, {"representatives": active, "skipped": skipped, "classes": chis, "phase1_only": True}
    # phase 2: configurations and U2 at every active representative, checkpointed
    tasks = []
    todo = []
    per = {}
    fhs = {}
    for r in active:
        fn = os.path.join(d, f"found_rep_{r}.json")
        if os.path.exists(fn):
            continue
        todo.append(r)
        done = ckpt_load(os.path.join(d, f"found_rep_{r}.jsonl"))
        per[r] = [dec for line in done.values() for dec in decs_from_json(line["decs"])]
        fhs[r] = open(os.path.join(d, f"found_rep_{r}.jsonl"), "a")
        if done:
            log(f"    rep {r}: {len(done)} configuration tasks resumed from the checkpoint")
        nb = {rho_p: len(bl) for rho_p, bl in _CTX["reps"][r]["bases"].items()}
        if "bases4" in _CTX["reps"][r]:
            nb[4] = len(_CTX["reps"][r]["bases4"][0])
        for rho_p, cnt in nb.items():
            for y in range(cnt):
                if f"enum:{rho_p}:{y}" not in done:
                    tasks.append(("enum", r, rho_p, y))
        for y in range((len(lower_phi) + U2_CHUNK - 1) // U2_CHUNK):
            if f"u2:None:{y}" not in done:
                tasks.append(("u2", r, None, y))
    log(f"  phase 2: {len(tasks)} configuration tasks at {len(todo)} representatives")
    for r, tid, decs, secs in _pool_map(_phase2_task, tasks, "phase 2"):
        per[r].extend(decs)
        ckpt_append(fhs[r], {"id": tid, "seconds": round(secs, 2), "decs": S.record(decs)})
    for fh in fhs.values():
        fh.close()
    log(f"  phase 2 done; U1 closures at {len(todo)} representatives")
    for r, decs in _pool_map(_closure_task, [(r, per[r]) for r in todo], "U1 closure", every=5):
        out = [(2 * den, T) for den, T in decs]        # sum T = den * 2 phi
        write_record(f"{label}_rep{r}", k, n, out, 0.0, {"representative": r}, path=os.path.join(d, f"found_rep_{r}.json"))
    # collect, map across orbits
    col = Collector(phi, n)
    supp = np.flatnonzero(np.abs(phi) > 0.5)
    if len(supp) == k:
        col.add(1, [np.eye(1 << n, dtype=complex)[x] * phi[x] for x in supp])
    if _SKIP:
        for den, T in decs_from_json(cover["top_complement_decompositions"]):
            col.add(den, T)
    for r in active:
        rec, decs = load_record(os.path.join(d, f"found_rep_{r}.json"))
        for den, T in decs:
            col.add(den, T)
            for k2, idxmap in orbits[r]:
                if idxmap is not None and k2 != r:
                    col.add(den, [gint(fullsym.act_fast(t, idxmap, aa, bb)) for t in T])
    out = list(col.found.values())
    log(f"top-level item run {label} k={k}: {len(out)} decompositions ({time.time() - t0:.0f}s)")
    return out, {"representatives": active, "skipped": skipped, "classes": chis,
                 "skipped_subclasses": sorted(_SUBSKIP),
                 "coverage_sha256": cover["sha256"] if (cover and (_SKIP or _SUBSKIP)) else None}


# ----------------------------------------------------------------------------- controls

def cmd_planted(name, k, seed, count=3, cap=12):
    """Planted controls of the item engine: random k-term decompositions psi = sum c_j s_j on
    the qubits of NAME (random dictionary states and coefficients), retried until the base
    phi_0 = ... has the needed rank; the planted decomposition must be listed by
    alldec_items(psi, k). (The items of psi are all run; no symmetry.)"""
    rng = np.random.default_rng(seed)
    phi, n = g3b.target(name)
    re, im = states(n)
    nst = len(re)
    ok_all = True
    done = 0
    attempts = 0
    while done < count and attempts < 200:
        attempts += 1
        idx = rng.choice(nst, size=k, replace=False)
        T = [state_vec(n, int(i)) * complex(int(rng.integers(1, 3)), int(rng.integers(-1, 2))) for i in idx]
        psi = sum(T)
        if not independent(T):
            continue
        # avoid vectors of rank < k only if all basis: fine either way
        t0 = time.time()
        psi = gint(psi)
        # the items of the planted terms: (Q, eps) with Q in Lag(t_j), nonzero X-part, eps killing t_j;
        # the planted decomposition must be listed at every one of them (restricted run)
        R3 = S.get_rank3(n)
        its = g3b.items(n)
        index = {it: q for q, it in enumerate(its)}
        lag_items = set()
        for t in T:
            if g3b.support_size(t) == 1:
                continue
            for (a_, b_, e_) in g3b.lagrangian_items(R3, normalize_ray(t)):
                lag_items.add(index[(a_, b_, e_)])
        syms = set((a_, b_) for a_, b_ in g3b.pauli_symmetries(R3.P, psi))
        lag_items = sorted(q for q in lag_items if (its[q][0], its[q][1]) not in syms)
        global _ITEMS
        misses = 0
        sample = lag_items if len(lag_items) <= cap else [lag_items[i] for i in sorted(rng.choice(len(lag_items), size=cap, replace=False))]
        for q in sample:
            _ITEMS = {q}
            decs = alldec_items(psi, k, n, "")
            _MEMO.clear(); S._MEMO.clear()
            if dec_key(T) not in set(dec_key(TT) for _, TT in decs):
                misses += 1
        _ITEMS = None
        hit = misses == 0 and len(sample) > 0
        ok_all &= hit
        print(f"  planted item control {done} (seed {seed}): {len(lag_items)} Lagrangian items of the planted terms, "
              f"{len(sample)} run, planted missing at {misses}; {time.time() - t0:.0f}s; recovered at every item: {hit}", flush=True)
        done += 1
    print(f"planted item controls for {name} k={k}: {done} planted, all recovered: {ok_all}")
    return 0 if ok_all and done == count else 1


if __name__ == "__main__":
    cmd = sys.argv[1]
    args = [a for a in sys.argv[2:] if not a.startswith("--")]
    for a in sys.argv[2:]:
        if a.startswith("--workers="):
            _WORKERS = int(a.split("=")[1]); S._WORKERS = _WORKERS
        if a.startswith("--shard="):
            i, kk = a.split("=")[1].split("/")
            _SHARD = (int(i), int(kk))
        if a.startswith("--skip-classes="):
            _SKIP = set(int(x) for x in a.split("=")[1].split(","))
        if a.startswith("--skip-subclasses="):
            _SUBSKIP = set(int(x) for x in a.split("=")[1].split(","))
        if a.startswith("--items="):
            _ITEMS = set(int(x) for x in a.split("=")[1].split(","))
        if a.startswith("--compare="):
            _COMPARE = a.split("=", 1)[1]
        if a == "--no-subsym":
            _SUBSYM = False
        if a == "--phase1-only":
            _PHASE1_ONLY = True
        if a.startswith("--only-classes="):
            _ONLY = set(int(x) for x in a.split("=")[1].split(","))
        if a.startswith("--parts-suffix="):
            _PARTS_SUFFIX = a.split("=", 1)[1]
        if a.startswith("--sub-items="):
            _SUBITEMS = set(int(x) for x in a.split("=")[1].split(","))
    if cmd in ("run", "runtop"):
        name, k = args[0], int(args[1])
        phi, n = g3b.target(name)
        t0 = time.time()
        final = os.path.join(RESULTS, f"itemdec_{name}_k{k}.json")
        if cmd == "runtop" and _ITEMS is None and not _SHARD and os.path.exists(final) and json.load(open(final)).get("complete"):
            print(f"{os.path.basename(final)} exists and is complete; nothing to do")
            raise SystemExit(0)
        S._NO_RECORD = (name, k)
        if cmd == "runtop":
            decs, meta = run_top(gint(phi), k, n, name, _SHARD)
            if decs is None:
                print(f"{name} k={k}: phase 1 only, per-representative records under {subdir(name, k)} ({time.time() - t0:.0f}s)")
                raise SystemExit(0)
        else:
            decs = alldec_items(gint(phi), k, n, name, _SHARD)
            meta = {"item_infos": alldec_items.last_infos, "coverage_sha256": alldec_items.last_cover}
        extra = {"shard": list(_SHARD)} if _SHARD else {}
        extra["method"] = "itemdec"
        extra.update(meta)
        extra["skipped_classes"] = sorted(_SKIP)
        suffix = ""
        if _SHARD:
            suffix = f"_shard_{_SHARD[0]}_of_{_SHARD[1]}"
        if _ITEMS is not None:
            suffix += "_items_" + "-".join(str(x) for x in sorted(_ITEMS))
            extra["items"] = sorted(_ITEMS)
        if suffix:
            extra["complete"] = False                 # a partial run is never a complete record
        path = os.path.join(RESULTS, f"itemdec_{name}_k{k}{suffix}.json")
        fn, out = write_record(name, k, n, decs, time.time() - t0, extra, path)
        print(f"{name} k={k}: {len(decs)} decompositions; written {os.path.basename(fn)} sha256 {out['sha256'][:16]} "
              f"({time.time() - t0:.0f}s)", flush=True)
        if _COMPARE:
            rec2, decs2 = load_record(_COMPARE)
            ka = set(dec_key([gint(t) for t in T]) for _, T in decs)
            kb = set(dec_key([gint(t) for t in T]) for _, T in decs2)
            print(f"compare with {os.path.basename(_COMPARE)} (sha256 {str(rec2.get('sha256'))[:16]}): {len(ka)} vs {len(kb)}; "
                  f"common {len(ka & kb)}, only this run {len(ka - kb)}, only the record {len(kb - ka)}; "
                  f"{'IDENTICAL' if ka == kb else 'DIFFERENT'}", flush=True)
            raise SystemExit(0 if ka == kb else 1)
    elif cmd == "compare-parts":
        # compare-parts DIR1 DIR2: the base4_rep_<r>.json records present in both directories must
        # have identical term-index sets (exit 1 otherwise)
        import glob
        d1, d2 = args[0], args[1]
        ok = True
        n_cmp = 0
        for f1 in sorted(glob.glob(os.path.join(d1, "base4_rep_*.json"))):
            f2 = os.path.join(d2, os.path.basename(f1))
            if not os.path.exists(f2):
                print(f"{os.path.basename(f1)}: only in {d1}")
                ok = False
                continue
            r1, rows1 = load_compact(f1); r2, rows2 = load_compact(f2)
            k1 = set(map(tuple, rows1[0].tolist())); k2 = set(map(tuple, rows2[0].tolist()))
            same = k1 == k2
            ok &= same
            n_cmp += 1
            print(f"{os.path.basename(f1)}: {len(k1)} vs {len(k2)} (all decompositions {r1.get('all_decompositions_of_v')} vs "
                  f"{r2.get('all_decompositions_of_v')}; sub-item orbits {r1.get('sub_symmetry')} vs {r2.get('sub_symmetry')}); "
                  f"common {len(k1 & k2)}, only first {len(k1 - k2)}, only second {len(k2 - k1)}: {'IDENTICAL' if same else 'DIFFERENT'}", flush=True)
        print(f"compare-parts: {n_cmp} records compared, {'all identical' if ok and n_cmp else 'DIFFERENCES or nothing compared'}")
        raise SystemExit(0 if ok and n_cmp else 1)
    elif cmd == "planted":
        raise SystemExit(cmd_planted(args[0], int(args[1]), int(args[2]), int(args[3]) if len(args) > 3 else 3))
    else:
        raise SystemExit(f"unknown command {cmd}")
