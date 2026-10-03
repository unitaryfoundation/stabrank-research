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

CLI: run NAME K [--workers W] [--shard i/k] [--skip-classes 1,2] [--items k1,k2,...];
merge NAME K k; planted NAME K SEED [COUNT]; selftest.
"""
import sys, os, time, json, itertools, math
import numpy as np
import sr
import g3b
import slicedec as S
from slicedec import (gint, is_ray, ray_key, vec_key, normalize_ray, dec_key, states, state_vec, solve_exact,
                      common_denominator, frac_to_gint_scaled, annihilator, project_states, proportional_exact,
                      lemma7_batch, p1_batch, p2_batch, allsums, hash_join, split_inner, CZERO, Collector, log,
                      load_record, write_record, record_path, verify_all, ROOTS, independent, rank_exact)

RESULTS = S.RESULTS
_WORKERS = 1
_SHARD = None
_SKIP = set()
_ITEMS = None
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
    phi, k, n, kidx, lower, label = args
    a, b, eps = g3b.items(n)[kidx]
    G = ItemGeo(n, a, b, eps)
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
    if cls is not None and cls in _SKIP:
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
    if label and os.path.exists(record_path(label, k)):
        rec, decs = load_record(record_path(label, k))
        out = verify_all(decs, phi, k, n)
        _MEMO[key] = out
        log(f"alldec_items({label}, k={k}): {len(out)} loaded from the record")
        return out
    t0 = time.time()
    col = Collector(phi, n)
    supp = np.flatnonzero(np.abs(phi) > 0.5)
    if len(supp) == k:
        col.add(1, [np.eye(1 << n, dtype=complex)[x] * phi[x] for x in supp])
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
    return out


alldec_items.last_infos = {}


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
        if a.startswith("--items="):
            _ITEMS = set(int(x) for x in a.split("=")[1].split(","))
    if cmd == "run":
        name, k = args[0], int(args[1])
        phi, n = g3b.target(name)
        t0 = time.time()
        decs = alldec_items(gint(phi), k, n, name, _SHARD)
        extra = {"shard": list(_SHARD)} if _SHARD else {}
        extra["method"] = "itemdec"
        extra["item_infos"] = alldec_items.last_infos
        extra["skipped_classes"] = sorted(_SKIP)
        path = os.path.join(RESULTS, f"itemdec_{name}_k{k}" + (f"_shard_{_SHARD[0]}_of_{_SHARD[1]}" if _SHARD else "") + ".json")
        fn, out = write_record(name, k, n, decs, time.time() - t0, extra, path)
        print(f"{name} k={k}: {len(decs)} decompositions; written {os.path.basename(fn)} sha256 {out['sha256'][:16]} "
              f"({time.time() - t0:.0f}s)")
    elif cmd == "planted":
        raise SystemExit(cmd_planted(args[0], int(args[1]), int(args[2]), int(args[3]) if len(args) > 3 else 3))
    else:
        raise SystemExit(f"unknown command {cmd}")
