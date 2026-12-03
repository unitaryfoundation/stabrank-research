#!/usr/bin/env python3
"""One-up lift: the complete list of optimal r-term decompositions of an (m+1)-qubit
vector phi = |bit> A + |1-bit> B (slices along qubit 0, qubit 0 the least significant
bit) from its slice A of rank r - 1 and the complete lists of
  opt  = optimal (r-1)-term decompositions of A, and
  decr = independent r-term decompositions of A with all coefficients nonzero.

Trichotomy (slice lemma S0373 and the structured-rank note, Proposition 3): for an
optimal decomposition phi = sum_{j<=r} c_j s_j, s_j = |bit> u_j + |1-bit> v_j,
sum c_j u_j = A, and exactly one of
  (A)  one u_j = 0: the other r-1 terms are an optimal decomposition of A, each v_j is
       0 or mu P u_j, and the invisible term is |1-bit> (x) (B - sum c_j v_j) / c, a
       stabilizer ray;
  (B2) all u_j nonzero spanning r-1 dimensions: a maximal independent subset is an
       optimal decomposition {d_j} of A and the remaining ray w = sum beta_j d_j; the
       coefficients are c_j - lam beta_j on d_j and lam on w, and the slice equation
       reads sum c_j v_j - B = lam (sum beta_j v_j - v_w);
  (B1) all u_j nonzero and independent: {u_j, c_j} is in decr and the slice equation
       sum c_j v_j = B is solved over the 1 + 4 2^m options per term.
Every decomposition found is verified exactly (sum, stabilizer terms, independence).
Hashes only propose; exact integer or Q(i) comparisons decide.
"""
import itertools
import json
import sys
import time
from fractions import Fraction

import numpy as np

SCRATCH = "/private/tmp/claude-501/-Users-vincent-russo-Projects-genesis-stabrank-research/0f34af33-b60b-4c56-93eb-86965d09b070/scratchpad"
sys.path.insert(0, SCRATCH)
import scan_g24_chain as sc  # noqa: E402
import test_phi4 as tp  # noqa: E402
import alldec5 as ad  # noqa: E402

_rng = np.random.default_rng(9090)
_HV = {}


def hv(width):
    if width not in _HV:
        r = np.random.default_rng(1000 + width)
        _HV[width] = (r.integers(-(1 << 62), 1 << 62, size=width, dtype=np.int64),
                      r.integers(-(1 << 62), 1 << 62, size=width, dtype=np.int64))
    return _HV[width]


def int_hash(R):
    """Exact-value hash of Gaussian-integer rows (collisions only merge; equality is
    checked by the caller)."""
    re = np.rint(R.real).astype(np.int64)
    im = np.rint(R.imag).astype(np.int64)
    a, b = hv(R.shape[1])
    return re @ a + im @ b, re, im


def fcanon_w(R):
    """Float canonical form (exact for parallel rows) for any width."""
    re = np.rint(R.real).astype(np.int64)
    im = np.rint(R.imag).astype(np.int64)
    assert np.abs(re).max(initial=0) < (1 << 21) and np.abs(im).max(initial=0) < (1 << 21)
    nz = (re != 0) | (im != 0)
    has = nz.any(axis=1)
    lead = np.argmax(nz, axis=1)
    rows = np.arange(len(R))
    lr = re[rows, lead]
    li = im[rows, lead]
    r2 = (re * lr[:, None] + im * li[:, None]).astype(np.float64)
    i2 = (im * lr[:, None] - re * li[:, None]).astype(np.float64)
    d = (lr * lr + li * li).astype(np.float64)
    d[d == 0] = 1.0
    cre = r2 / d[:, None]
    cim = i2 / d[:, None]
    a, b = hv(R.shape[1])
    xr = cre.view(np.int64)
    xi = cim.view(np.int64)
    xr = xr ^ (xr >> 31)
    xi = xi ^ (xi >> 31)
    h = xr @ (a | 1) + xi @ (b | 1)
    return h, has, cre, cim


def unslice(u, v, bit):
    s = np.zeros(2 * len(u), dtype=complex)
    s[bit::2] = u
    s[1 - bit::2] = v
    return s


def common_den(coefs):
    den = 1
    for c in coefs:
        for part in c:
            den = den * part.denominator // np.gcd(den, part.denominator)
    return int(den)


def scaled(coefs, den):
    return [complex(int(c[0] * den), int(c[1] * den)) for c in coefs]


def qi_from_ratio(num, d):
    """num / d for Gaussian integers given as complex numbers."""
    return sc.qi_div(sc.to_qi(num), sc.to_qi(d))


def pauli_options(d, m):
    return tp.pauli_options(d, m)


def ray_key(w):
    return tp.ray_key(w)


class Dict3:
    """Dictionary on m qubits with canonical keys and float-canonical hashes."""

    def __init__(self, m):
        self.m = m
        self.D = sc.stabilizer_dictionary(m)
        self.keys = {ray_key(self.D[i]): i for i in range(len(self.D))}
        h, has, _, _ = fcanon_w(self.D)
        self.fh = h
        self.fh_set = set(int(x) for x in h)
        self.fh_index = {}
        for i, x in enumerate(h):
            self.fh_index.setdefault(int(x), []).append(i)

    def index_of_ray(self, w):
        return self.keys.get(ray_key(w))


# --------------------------------------------------------------------------- cases
def case_A(opt, B, bit, Dm, m, log):
    K = 1 + 4 * (1 << m)
    found = []
    t0 = time.time()
    for n_dec, (idx, coef) in enumerate(opt):
        den = common_den(coef)
        cs = scaled(coef, den)
        Bs = B * den
        opts = [pauli_options(Dm.D[a], m) for a in idx]
        r1 = len(idx)
        # residual over all K^(r-1) patterns
        R = Bs[None, :].copy()
        shape = []
        for j in range(r1):
            R = R[:, None, :] - (cs[j] * opts[j])[None, :, :]
            R = R.reshape(-1, 1 << m)
        h, has, _, _ = fcanon_w(R)
        cand = np.flatnonzero(has & np.isin(h, Dm.fh))
        assert has.all(), "a four-term decomposition of phi (rank drop)"
        for c in cand:
            r = R[c]
            w = Dm.index_of_ray(r)
            if w is None:
                continue
            # r = rho * D[w]
            q = np.flatnonzero(np.abs(Dm.D[w]) > 0.5)[0]
            rho = qi_from_ratio(r[q], Dm.D[w][q])          # scaled: c_r * den = rho
            c_r = sc.qi_div(rho, (Fraction(den), Fraction(0)))
            # pattern indices
            pat = []
            cc = int(c)
            for j in reversed(range(r1)):
                pat.append(cc % K)
                cc //= K
            pat = pat[::-1]
            terms = [unslice(Dm.D[idx[j]], opts[j][pat[j]], bit) for j in range(r1)]
            terms.append(unslice(np.zeros(1 << m, dtype=complex), Dm.D[w], bit))
            found.append((terms, list(coef) + [c_r], "A"))
        if log and n_dec % 500 == 0:
            log(f"      case A: {n_dec}/{len(opt)} base decompositions, {len(found)} found ({time.time()-t0:.0f}s)")
    return found


def case_B1(decr, B, bit, Dm, m, log):
    found = []
    t0 = time.time()
    for n_dec, (idx, coef) in enumerate(decr):
        den = common_den(coef)
        cs = scaled(coef, den)
        Bs = B * den
        opts = [pauli_options(Dm.D[a], m) for a in idx]
        r = len(idx)
        kl = r // 2
        L = np.zeros((1, 1 << m), dtype=complex)
        for j in range(kl):
            L = (L[:, None, :] + (cs[j] * opts[j])[None, :, :]).reshape(-1, 1 << m)
        Rr = Bs[None, :].copy()
        for j in range(kl, r):
            Rr = (Rr[:, None, :] - (cs[j] * opts[j])[None, :, :]).reshape(-1, 1 << m)
        hL, reL, imL = int_hash(L)
        hR, reR, imR = int_hash(Rr)
        table = {}
        for i, x in enumerate(hL):
            table.setdefault(int(x), []).append(i)
        K = len(opts[0])
        for jr in np.flatnonzero(np.isin(hR, hL)):
            for il in table.get(int(hR[jr]), []):
                if np.array_equal(reL[il], reR[jr]) and np.array_equal(imL[il], imR[jr]):
                    pat = []
                    cc = int(il)
                    for j in reversed(range(kl)):
                        pat.append(cc % K)
                        cc //= K
                    pat = pat[::-1]
                    cc = int(jr)
                    pat2 = []
                    for j in reversed(range(kl, r)):
                        pat2.append(cc % K)
                        cc //= K
                    pat = pat + pat2[::-1]
                    terms = [unslice(Dm.D[idx[j]], opts[j][pat[j]], bit) for j in range(r)]
                    found.append((terms, list(coef), "B1"))
        if log and n_dec % 2000 == 0:
            log(f"      case B1: {n_dec}/{len(decr)} base decompositions, {len(found)} found ({time.time()-t0:.0f}s)")
    return found


def rays_in_span(basis_idx, Dm):
    """Indices of dictionary rays in the span of the basis (the basis rays included)."""
    D = Dm.D
    R = D.copy()
    for a in basis_idx:
        piv = R[a]
        if not np.any(np.abs(piv) > 0.5):
            continue
        q = np.flatnonzero(np.abs(piv) > 0.5)[0]
        R = piv[q] * R - np.outer(R[:, q], piv)
        R = sc.content_rows(R)
    zero = ~(np.abs(R) > 0.5).any(axis=1)
    return [int(i) for i in np.flatnonzero(zero)]


def case_B2(opt, B, bit, Dm, m, log):
    found = []
    t0 = time.time()
    npairs = 0
    for n_dec, (idx, coef) in enumerate(opt):
        r1 = len(idx)
        ws = rays_in_span(idx, Dm)
        assert all(a in ws for a in idx)
        den = common_den(coef)
        cs = scaled(coef, den)
        Bs = B * den
        opts = [pauli_options(Dm.D[a], m) for a in idx]
        # X = sum c_j v_j - B over all patterns (scaled by den)
        X = (-Bs)[None, :].copy()
        for j in range(r1):
            X = (X[:, None, :] + (cs[j] * opts[j])[None, :, :]).reshape(-1, 1 << m)
        hX, hasX, creX, cimX = fcanon_w(X)
        assert hasX.all(), "a four-term decomposition of phi (rank drop)"
        for w in ws:
            beta = tp.solve_exact([Dm.D[a] for a in idx], Dm.D[w])
            assert beta is not None
            denb = common_den(beta)
            bs = scaled(beta, denb)
            Y0 = np.zeros((1, 1 << m), dtype=complex)
            for j in range(r1):
                Y0 = (Y0[:, None, :] + (bs[j] * opts[j])[None, :, :]).reshape(-1, 1 << m)
            optw = pauli_options(Dm.D[w], m)
            npairs += 1
            for ko in range(len(optw)):
                Z = Y0 - denb * optw[ko][None, :]
                hZ, hasZ, creZ, cimZ = fcanon_w(Z)
                hit = np.flatnonzero(hasZ & (hZ == hX))
                for c in hit:
                    if not (np.array_equal(creX[c], creZ[c]) and np.array_equal(cimX[c], cimZ[c])):
                        continue
                    # lam = X_u / Z_u at a nonzero coordinate (unscaled: X_u = X/den, Z_u = Z/denb)
                    q = np.flatnonzero(np.abs(Z[c]) > 0.5)[0]
                    lam = qi_from_ratio(X[c][q] * denb, Z[c][q] * den)
                    new_c = [sc.qi_sub(coef[j], sc.qi_mul(lam, beta[j])) for j in range(r1)] + [lam]
                    if any(sc.qi_zero(x) for x in new_c):
                        continue
                    pat = []
                    cc = int(c)
                    K = len(opts[0])
                    for j in reversed(range(r1)):
                        pat.append(cc % K)
                        cc //= K
                    pat = pat[::-1]
                    terms = [unslice(Dm.D[idx[j]], opts[j][pat[j]], bit) for j in range(r1)]
                    terms.append(unslice(Dm.D[w], optw[ko], bit))
                    found.append((terms, new_c, "B2"))
        if log and n_dec % 200 == 0:
            log(f"      case B2: {n_dec}/{len(opt)} base decompositions, {npairs} (dec, w) pairs, {len(found)} found ({time.time()-t0:.0f}s)")
    return found


# --------------------------------------------------------------------------- checks
def exact_sum_ok(terms, coef, target):
    den = common_den(coef)
    cs = scaled(coef, den)
    s = sum(c * t for c, t in zip(cs, terms))
    return np.array_equal(np.rint(s.real), np.rint((target * den).real)) and np.array_equal(np.rint(s.imag), np.rint((target * den).imag))


def independent(terms):
    M = np.array(terms)
    return np.linalg.matrix_rank(M) == len(terms)


def is_stabilizer(v, n, Dn=None):
    """Membership in the dictionary (n <= 4) or the Lagrangian count 2^n (n >= 5)."""
    if Dn is not None:
        return Dn.index_of_ray(v) is not None
    N = 1 << n
    cnt = 0
    k = fcanon_w(v[None, :])[0][0]
    for a in range(N):
        for b in range(N):
            w = tp.pauli_apply(a, b, v, n)
            if fcanon_w(w[None, :])[0][0] == k:
                cnt += 1
    return cnt == N


def dedupe(found):
    out = {}
    for terms, coef, case in found:
        key = frozenset(ray_key(t) for t in terms)
        if len(key) < len(terms):
            continue  # repeated term ray: not a decomposition into distinct terms
        if key not in out:
            out[key] = (terms, coef, case)
    return list(out.values())


_PG = {}


def _pcase(args):
    which, lo, hi = args
    opt, B, bit, Dm, m = _PG["opt"], _PG["B"], _PG["bit"], _PG["Dm"], _PG["m"]
    f = case_A if which == "A" else case_B2
    return f(opt[lo:hi], B, bit, Dm, m, None)


def parallel_case(which, opt, B, bit, Dm, m, procs, log):
    import multiprocessing as mp
    _PG.update(opt=opt, B=B, bit=bit, Dm=Dm, m=m)
    chunk = max(1, min(50, len(opt) // (4 * procs) + 1))
    jobs = [(which, lo, min(lo + chunk, len(opt))) for lo in range(0, len(opt), chunk)]
    out = []
    t0 = time.time()
    ctx = mp.get_context("fork")
    with ctx.Pool(procs) as pool:
        for k, res in enumerate(pool.imap_unordered(_pcase, jobs)):
            out.extend(res)
            if log and (k % 20 == 0 or k == len(jobs) - 1):
                log(f"      case {which}: {k+1}/{len(jobs)} chunks, {len(out)} found ({time.time()-t0:.0f}s)")
    return out


def one_up(A, B, bit, opt, decr, m, r, log=print, Dnext=None, procs=4):
    Dm = Dict3(m)
    phi = unslice(A, B, bit)
    log(f"   one-up r={r}, m={m}: {len(opt)} optimal base decompositions, {len(decr)} independent {r}-term base decompositions")
    fA = parallel_case("A", opt, B, bit, Dm, m, procs, log)
    log(f"   case A: {len(fA)}")
    fB1 = case_B1(decr, B, bit, Dm, m, log)
    log(f"   case B1: {len(fB1)}")
    fB2 = parallel_case("B2", opt, B, bit, Dm, m, procs, log)
    log(f"   case B2: {len(fB2)}")
    allf = dedupe(fA + fB1 + fB2)
    log(f"   distinct decompositions: {len(allf)}")
    bad = 0
    for terms, coef, case in allf:
        ok = exact_sum_ok(terms, coef, phi) and independent(terms) and all(not sc.qi_zero(c) for c in coef)
        ok = ok and all(is_stabilizer(t, m + 1, Dnext) for t in terms)
        if not ok:
            bad += 1
    log(f"   verification failures: {bad}")
    assert bad == 0
    return allf, phi


# --------------------------------------------------------------------------- lists of A
def opt_list(A, D, r1, procs=4):
    """Optimal (r1)-term decompositions of A, r1 in {2, 3, 4}."""
    if r1 == 4:
        decs, _ = tp.all_opt4(A, D, procs=procs)
        assert decs is not None
        return decs
    if r1 == 3:
        # pairs (a, b) with parallel residues mod span(A, s1), not mod span(s1); exact confirm
        return _opt3_or_dec3(A, D, want_terms=3)
    if r1 == 2:
        return _opt2(A, D)
    raise ValueError(r1)


def _opt2(A, D):
    out = []
    Rv = sc.content_rows(sc.residues(np.vstack([A[None, :], D]), 0)[1:])
    h, has, cre, cim = fcanon_w(Rv)
    for a, b in hash_pairs(h, has):
        sol = tp.solve_exact([D[a], D[b]], A)
        if sol is not None and all(not sc.qi_zero(c) for c in sol):
            out.append(((a, b), sol))
    return out


def hash_pairs(h, has):
    """All pairs (a < b) of nonzero rows with equal hash (full groups, not only
    neighbors in sorted order)."""
    order = np.argsort(h, kind="stable")
    hs = h[order]
    pairs = []
    n = len(order)
    t = 0
    while t < n:
        u = t + 1
        while u < n and hs[u] == hs[t]:
            u += 1
        if u - t >= 2:
            members = [int(order[k]) for k in range(t, u) if has[order[k]]]
            members.sort()
            for i in range(len(members)):
                for j in range(i + 1, len(members)):
                    pairs.append((members[i], members[j]))
        t = u
    return pairs


def _opt3_or_dec3(A, D, want_terms):
    """Independent 3-sets with A in the span and nonzero coefficients (optimal when
    chi(A) = 3, the independent three-term list when chi(A) = 2)."""
    N = len(D)
    Rv = sc.content_rows(sc.residues(np.vstack([A[None, :], D]), 0)[1:])
    _, has1, _, _ = fcanon_w(Rv)
    out = []
    for s1 in range(N):
        if not has1[s1]:
            continue
        later = np.arange(s1 + 1, N)
        R2 = sc.content_rows(sc.residues(Rv, s1))[later]
        R20 = sc.content_rows(sc.residues(D, s1))[later]
        h2, has2, cre2, cim2 = fcanon_w(R2)
        _, has20, cre20, cim20 = fcanon_w(R20)
        for a, b in hash_pairs(h2, has2):
            if not (has20[a] and has20[b]):
                continue
            if not (np.array_equal(cre2[a], cre2[b]) and np.array_equal(cim2[a], cim2[b])):
                continue
            if np.array_equal(cre20[a], cre20[b]) and np.array_equal(cim20[a], cim20[b]):
                continue
            q = (s1, int(later[a]), int(later[b]))
            sol = tp.solve_exact([D[x] for x in q], A)
            if sol is not None and all(not sc.qi_zero(c) for c in sol):
                out.append((q, sol))
    return out


def dec_list(A, D, r, procs=4):
    """Independent r-term decompositions of A with nonzero coefficients, chi(A) = r-1."""
    if r == 5:
        decs, stats = ad.alldec5(A, D, procs)
        return decs
    if r == 4:
        # quadruple candidates of the rank test, confirmed with nonzero coefficients
        import multiprocessing as mp
        N = len(D)
        Rv = sc.content_rows(sc.residues(np.vstack([A[None, :], D]), 0)[1:])
        _, has1, _, _ = sc.hash_rows(Rv)
        sc._G.update(Rv=Rv, has1=has1, N=N, D=D)
        out = []
        ctx = mp.get_context("fork")
        with ctx.Pool(procs) as pool:
            for c3, c4, _ in pool.imap(sc._worker, range(N), chunksize=4):
                for q in c4:
                    sol = tp.solve_exact([D[a] for a in q], A)
                    if sol is not None and all(not sc.qi_zero(c) for c in sol):
                        out.append((tuple(int(a) for a in q), sol))
        return out
    if r == 3:
        return _opt3_or_dec3(A, D, want_terms=3)
    raise ValueError(r)


# --------------------------------------------------------------------------- controls
def control_g22():
    """g_2 (x) g_2 (four qubits, rank 3) from its slice along qubit 0: expected exactly
    the two block-identity decompositions."""
    print("control 1: g_2 (x) g_2 from a rank-2 slice (expected 2 decompositions)", flush=True)
    g2 = sc.g(2)
    t = np.kron(g2, g2)          # g_2 on qubits 0,1 and on qubits 2,3
    A = sc.slice_at(t, 0, 4, 0)  # (|0>+|1>) on qubit 1 (x) g_2
    B = sc.slice_at(t, 0, 4, 1)  # |0> (x) g_2
    D3 = sc.stabilizer_dictionary(3)
    low, info = sc.rank_at_most_4(A, D3)
    assert low and info[0] == "rank2", info
    opt = opt_list(A, D3, 2)
    decr = dec_list(A, D3, 3)
    D4 = Dict3(4)
    found, phi = one_up(A, B, 0, opt, decr, 3, 3, Dnext=D4)
    assert np.array_equal(phi, t)
    print(f"control 1 result: {len(found)} decompositions, cases {sorted(c for _, _, c in found)}", flush=True)
    return len(found)


def control_phi1():
    """The paper's phi_1 = (H' g_2) (x) w' (four qubits, rank 4, 11,520 optimal
    decompositions) from a slice of rank 3, if one exists among its qubits."""
    print("control 2: phi_1 of the (3,4) chain (expected 11520)", flush=True)
    g2 = sc.g(2)
    hg2 = sc.apply_1q(g2, sc.H2, 1, 2)      # H on qubit 2 of g_2 (x) g_3 is qubit 1 of g_2
    wp = np.array([1 - 1j, 1, 1, 0], dtype=complex)
    phi1 = np.kron(wp, hg2)                 # hg2 on qubits 0,1; w' on qubits 2,3
    D3 = sc.stabilizer_dictionary(3)
    D4 = Dict3(4)
    for q in range(4):
        for bit in (0, 1):
            # move qubit q to position 0 by swapping with qubit 0 (a basis permutation)
            v = phi1.reshape([2] * 4)
            v = np.swapaxes(v, sc.ax(q, 4), sc.ax(0, 4)).reshape(-1) if q != 0 else phi1
            A = sc.slice_at(v, 0, 4, bit)
            B = sc.slice_at(v, 0, 4, 1 - bit)
            low, info = sc.rank_at_most_4(A, D3)
            rk = info[0] if low else "rank5"
            print(f"   qubit {q} bit {bit}: slice {rk}", flush=True)
            if low and info[0] == "rank3":
                opt = opt_list(A, D3, 3)
                decr = dec_list(A, D3, 4)
                found, phi = one_up(A, B, bit, opt, decr, 3, 4, Dnext=D4)
                print(f"control 2 result: {len(found)} decompositions (expected 11520), cases "
                      f"{ {c: sum(1 for _, _, x in found if x == c) for c in ('A', 'B1', 'B2')} }", flush=True)
                return len(found)
    rng = np.random.default_rng(5)
    for t in range(40):
        v = phi1
        gates = []
        for q in range(4):
            for _ in range(int(rng.integers(0, 4))):
                gt = ("H", q) if rng.random() < 0.5 else ("S", q)
                gates.append(gt)
                v = sc.apply_gate(v, gt, 4)
        v = v / sc.content(v)
        A = sc.slice_at(v, 0, 4, 0)
        B = sc.slice_at(v, 0, 4, 1)
        if np.count_nonzero(A) < 4:
            continue
        low, info = sc.rank_at_most_4(A, D3)
        rk = info[0] if low else "rank5"
        print(f"   rotation {t} {gates}: slice {rk}", flush=True)
        if low and info[0] == "rank3":
            opt = opt_list(A, D3, 3)
            decr = dec_list(A, D3, 4)
            found, phi = one_up(A, B, 0, opt, decr, 3, 4, Dnext=D4)
            print(f"control 2 result: {len(found)} decompositions (expected 11520), cases "
                  f"{ {c: sum(1 for _, _, x in found if x == c) for c in ('A', 'B1', 'B2')} }", flush=True)
            return len(found)
    print("control 2: no rank-3 slice found", flush=True)
    return None


def control_phi2():
    """The paper's phi_2 = (2|0> + |1>) (x) w' (three qubits, rank 4, 41,349 optimal
    decompositions) from a two-qubit slice of rank 3: one-up with r = 4, m = 2, against
    the direct enumeration."""
    print("control 3: phi_2 of the (3,4) chain from a rank-3 two-qubit slice (expected 41349)", flush=True)
    a = np.array([2, 1], dtype=complex)
    wp = np.array([1 - 1j, 1, 1, 0], dtype=complex)
    phi2 = np.kron(wp, a)              # a on qubit 0, w' on qubits 1, 2
    D2 = sc.stabilizer_dictionary(2)
    D3 = sc.stabilizer_dictionary(3)
    direct, _ = tp.all_opt4(phi2, D3)
    print(f"   direct enumeration: {len(direct)} optimal decompositions of phi_2", flush=True)
    Dn = Dict3(3)
    for q in (1, 2, 0):
        v = phi2
        if q != 0:
            w = phi2.reshape([2] * 3)
            v = np.swapaxes(w, sc.ax(q, 3), sc.ax(0, 3)).reshape(-1)
        for bit in (0, 1):
            A = sc.slice_at(v, 0, 3, bit)
            B = sc.slice_at(v, 0, 3, 1 - bit)
            # rank of a two-qubit vector: 1, 2, 3, or 4 by direct checks
            rk = rank_small(A, D2)
            print(f"   qubit {q} bit {bit}: slice rank {rk}", flush=True)
            if rk == 3:
                opt = opt_list(A, D2, 3)
                decr = dec_list(A, D2, 4, procs=2)
                found, phi = one_up(A, B, bit, opt, decr, 2, 4, Dnext=Dn, procs=2)
                assert np.array_equal(phi, v)
                cases = {c: sum(1 for _, _, x in found if x == c) for c in ("A", "B1", "B2")}
                print(f"control 3 result: {len(found)} decompositions (direct {len(direct)}), cases {cases}", flush=True)
                return len(found), len(direct)
    print("control 3: no rank-3 slice", flush=True)
    return None, len(direct)


def rank_small(A, D):
    """Stabilizer rank of a vector over a small dictionary by direct subset search up
    to four terms (exact solves)."""
    N = len(D)
    for k in (1, 2, 3, 4):
        for sub in itertools.combinations(range(N), k):
            if k >= 3 and np.linalg.matrix_rank(np.array([D[i] for i in sub])) < k:
                continue
            sol = tp.solve_exact([D[i] for i in sub], A) if k > 1 else (
                [(Fraction(1), Fraction(0))] if Dict_index(D, A) == sub[0] else None)
            if sol is not None:
                return k
    return 5


def Dict_index(D, A):
    key = ray_key(A)
    for i in range(len(D)):
        if ray_key(D[i]) == key:
            return i
    return None


def run_real(procs=4):
    """The one-up lift at the rotated phi_4 of the chain (try 2): phi4' = |b4> A + |1-b4> B."""
    import hashlib
    base = json.load(open(f"{SCRATCH}/alldec5_try2.json"))
    A = np.array(base["A_re"], dtype=complex) + 1j * np.array(base["A_im"])
    B = np.array(base["B_re"], dtype=complex) + 1j * np.array(base["B_im"])
    bit = base["b4"]
    D3 = sc.stabilizer_dictionary(3)

    def parse(entries):
        out = []
        for e in entries:
            coef = [(Fraction(c[0]), Fraction(c[1])) for c in e["coef"]]
            out.append((tuple(e["idx"]), coef))
        return out
    opt = parse(base["opt4"])
    decr = parse(base["dec5"])
    print(f"real run: {len(opt)} optimal and {len(decr)} independent five-term base decompositions", flush=True)
    Dn = Dict3(4)
    found, phi = one_up(A, B, bit, opt, decr, 3, 5, Dnext=Dn, procs=procs)
    cases = {c: sum(1 for _, _, x in found if x == c) for c in ("A", "B1", "B2")}
    print(f"optimal decompositions of the rotated phi4: {len(found)}, cases {cases}", flush=True)
    # carry back to phi4 (inverse of g4): apply inverse gates to every term, recompute coefficients
    import avlift5 as av
    phi4 = np.array(base["phi4_re"], dtype=complex) + 1j * np.array(base["phi4_im"])
    w4 = av.apply_gates(phi4, base["g4"], 4)
    c = sc.content(w4)
    assert np.array_equal(w4 / c, phi), "frame mismatch"
    decs = av.back_to_frame([(t, cf) for t, cf, _ in found], base["g4"], 4, phi4, label="w4 -> phi4")
    av.verify_all(decs, phi4, 4, label="phi4")
    out = {"source": f"{SCRATCH}/alldec5_try2.json", "cases": cases, "n": len(decs),
           "decs_phi4": [{"terms": [{"re": np.rint(t.real).astype(int).tolist(), "im": np.rint(t.imag).astype(int).tolist()} for t in terms],
                          "coef": [[str(cc[0]), str(cc[1])] for cc in coef]} for terms, coef in decs]}
    blob = json.dumps(out, sort_keys=True).encode()
    out["sha256"] = hashlib.sha256(blob).hexdigest()
    with open(f"{SCRATCH}/oneup_phi4_try2.json", "w") as fh:
        json.dump(out, fh)
    print(f"wrote oneup_phi4_try2.json: {len(decs)} optimal decompositions of phi4, sha256 {out['sha256'][:16]}", flush=True)


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "controls"
    if which == "controls":
        n1 = control_g22()
        n2 = control_phi1()
        print(f"controls: g22 -> {n1} (expect 2), phi1 -> {n2} (expect 11520)", flush=True)
    elif which == "control3":
        n3, nd = control_phi2()
        print(f"control 3: one-up {n3}, direct {nd} (expect 41349)", flush=True)
    elif which == "run":
        run_real(int(sys.argv[2]) if len(sys.argv) > 2 else 4)
