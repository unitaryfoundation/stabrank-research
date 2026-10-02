"""Exact decision of chi(g_2 (x) g_4) <= 4 and chi(g_2 (x) g_5) <= 4, that is, of
gamma(3,5) and gamma(3,6), by an all-visible slice plus an exhaustive enumeration of
the optimal decompositions of the base slice.

Reduction (Note 5, Lemma 4, item 4). psi = g_2 (x) g_4 on six qubits, sliced along a
qubit of the g_4 factor, has the slices phi = g_2 (x) g_3 (chi = 4, Note 6e) and
g_2 (x) |000>. A four-term decomposition of psi restricts at the base slice to a
four-term decomposition of phi, so every term is visible there, the restricted
terms form an optimal decomposition of phi (independent, unique coefficients), and
the other slice of each term is 0 or mu P (base slice). Hence chi(psi) <= 4 iff
some optimal decomposition {tau_j} of phi admits lifts L_j in {0} u {mu P tau_j}
with sum_j L_j = g_2 (x) |000>.

Enumeration of the optimal decompositions of phi (five qubits). Let phi = sum_{j<=4}
c_j t_j be optimal. Not all t_j are basis vectors (|supp phi| = 12 > 4); say t_1 is
not, and let Q in Lag(t_1) have nonzero X-part, with the sign eps for which
Pi = Pi^eps_Q kills t_1. G_phi is trivial (checked), so v = Pi phi is neither 0 nor
phi, and v = sum_{j>=2} c_j Pi t_j has chi(v) <= 3. The precheck establishes
chi(Pi^eps_Q phi) = 3 for every (Q, eps) with nonzero X-part; then the three
survivors c_j Pi t_j are nonzero and independent (a combination of fewer than three
rays would have chi <= 2), so (c_2 Pi t_2, c_3 Pi t_3, c_4 Pi t_4) is a three-term
decomposition of v, listed by the exhaustive rank-3 enumeration of Note 6e
(Proposition 8, here in enumeration mode), c_j t_j lies in the fiber
T(c_j Pi t_j, Q, eps) (Note 6e, Lemma 5), and phi - sum_{j>=2} c_j t_j = c_1 t_1 is
a stabilizer ray. The item (Q, eps) therefore lists every optimal decomposition
whose killed term is t_1 with this Q; running all 1,984 items lists them all.

Interpreter: the stabrank .venv (numpy). Everything is checked against the
complete five-qubit dictionary (2,423,520 states) of stabdict.py.
"""
import sys, os, time, json, hashlib, itertools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "w_product_additive_data"))
from stabdict import StabDict, encode_codes, TOL, bits  # noqa: E402
from rank3 import Rank3, Paulis, gvec, dedupe_rows, support_size  # noqa: E402

ROOTS = np.array([1, 1j, -1, -1j])
RESULTS = os.path.join(HERE, "results")

_DICTS = {}


def get_dict(n):
    if n not in _DICTS:
        _DICTS[n] = StabDict(n)
    return _DICTS[n]


# ----------------------------------------------------------------------------- targets

def target(name):
    """gg_A_B = g_A on the low A qubits, g_B on the high B qubits (as in rank3.py)."""
    _, a, b = name.split("_")
    a, b = int(a), int(b)
    return np.kron(gvec(b), gvec(a)), a + b


def slices_top(psi, n):
    """Slices of an n-qubit vector along its top qubit: (x_top = 0, x_top = 1)."""
    N = 1 << (n - 1)
    return psi[:N].copy(), psi[N:].copy()


# ----------------------------------------------------------------------------- keys

def vkey(v):
    """Exact-enough key of a vector: normalized phase code plus the pivot entry."""
    D = get_dict(int(round(np.log2(len(v)))))
    codes, ok, zero = D.normalize_codes(v[None, :])
    hi, lo = encode_codes(codes)
    if zero[0]:
        return (0, 0, 0.0, 0.0)
    f = int(np.argmax(np.abs(v) > TOL))
    return (int(hi[0]), int(lo[0]), round(float(v[f].real), 9), round(float(v[f].imag), 9))


def deckey(terms):
    return tuple(sorted(vkey(t) for t in terms))


def vec_record(v):
    """Vector as a JSON-able exact record: entries scaled by 2^12 and rounded; the
    re-check reads them back and verifies the sum and the stabilizer test."""
    return {"re": [int(round(x.real * 4096)) for x in v], "im": [int(round(x.imag * 4096)) for x in v]}


def vec_from_record(r):
    return (np.array(r["re"], dtype=float) + 1j * np.array(r["im"], dtype=float)) / 4096.0


def sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


# ----------------------------------------------------------------------------- Pauli symmetries

def pauli_symmetries(P, v):
    """Hermitian Paulis (a, b) != (0, 0) with sigma v = +- v."""
    out = []
    N = P.N
    for a in range(N):
        for b in range(N):
            if a == 0 and b == 0:
                continue
            sv = P.sigma(a, b, v)
            if np.max(np.abs(sv - v)) < 1e-9 or np.max(np.abs(sv + v)) < 1e-9:
                out.append((a, b))
    return out


# ----------------------------------------------------------------------------- rank-3 enumeration (all)

def one_parameter_batch(R, U, Dm):
    """Vectorized Note 6e, Lemma 7: for rows (u, d) of U, Dm (K, N) returns a list of
    (row index, beta) with u - beta d a stabilizer ray (nonzero), using the exhaustive
    candidate set per row plus one generic value."""
    K, N = U.shape
    out = []
    # candidates per row: generic, ratios u(x)/d(x) on supp d, pair relations at x0
    cands = [np.full(K, 0.37 + 0.61j)]
    dnz = np.abs(Dm) > TOL
    with np.errstate(divide="ignore", invalid="ignore"):
        ratio = np.where(dnz, U / np.where(dnz, Dm, 1.0), np.nan)
    for x in range(N):
        cands.append(ratio[:, x])
    S = (np.abs(U) > TOL) | dnz
    x0 = np.argmax(S, axis=1)
    rows = np.arange(K)
    u0, d0 = U[rows, x0], Dm[rows, x0]
    for y in range(N):
        for th in ROOTS:
            den = d0 - th * Dm[:, y]
            ok = (np.abs(den) > TOL) & S[:, y] & (y != x0)
            with np.errstate(divide="ignore", invalid="ignore"):
                val = np.where(ok, (u0 - th * U[:, y]) / np.where(ok, den, 1.0), np.nan)
            cands.append(val)
    C = np.stack(cands, axis=1)                       # (K, M)
    valid = ~np.isnan(C)
    # evaluate all candidates in chunks
    M = C.shape[1]
    for c0 in range(0, M, 64):
        Cc = C[:, c0:c0 + 64]
        Vc = U[:, None, :] - Cc[:, :, None] * Dm[:, None, :]
        Vf = Vc.reshape(-1, N)
        vf = valid[:, c0:c0 + 64].reshape(-1)
        good = np.zeros(len(Vf), dtype=bool)
        if vf.any():
            good[vf] = R.D.is_stab(Vf[vf])
        for j in np.flatnonzero(good):
            k, m = divmod(j, Cc.shape[1])
            out.append((int(k), complex(Cc[k, m])))
    return out


def rank2_filter(R, RES, chunk=128):
    """Boolean mask over the rows of RES: the row has some Hermitian Pauli Q' != I and
    sign with Pi' row a stabilizer ray different from 0 and the row. Every vector of
    rank exactly 2 passes (Note 6e, Lemma 6)."""
    N = R.N
    K = len(RES)
    out = np.zeros(K, dtype=bool)
    paulis = [(a, b) for a in range(N) for b in range(N) if (a, b) != (0, 0)]
    for c0 in range(0, K, chunk):
        X = RES[c0:c0 + chunk]
        # all projections: (len(X), 2 * len(paulis), N)
        S = np.stack([(1j) ** (R.P.pc[a & b] % 4) * R.P.H[b][None, :] * X[:, R.P.x ^ a]
                      for (a, b) in paulis], axis=1)                            # (k, M, N)
        W = np.concatenate([(X[:, None, :] + S) / 2, (X[:, None, :] - S) / 2], axis=1)
        k, M2, _ = W.shape
        Wf = W.reshape(-1, N)
        st = R.D.is_stab(Wf).reshape(k, M2)
        isx = (np.max(np.abs(W - X[:, None, :]), axis=2) < 1e-7)
        out[c0:c0 + k] = (st & ~isx).any(axis=1)
    return out


def in_eigenspace(R, r, a, b, eps):
    """Pi^eps_(a,b) r == r; only such rays have a nonempty fiber."""
    return np.max(np.abs(R.P.proj(a, b, eps, r) - r)) < 1e-7


def enumerate_rank3_all(R, v):
    """All decompositions of v into three linearly independent stabilizer rays summing
    to v, for a vector v that is not a stabilizer ray. The search of Note 6e,
    Proposition 8, in enumeration mode over every (Q', eps') with nonzero X-part, cases
    (i), (ii), (iii); its proof uses only the independence of the three rays and
    Q' not in G_v (which holds for a non-ray v). In case (i) every two-term
    decomposition of the residual is recorded (also when the residual is itself a
    ray); in case (iii) a pair with u proportional to d is skipped, since it yields
    only dependent triples. If |supp v| = 3 the basis decomposition is added (the
    search needs a non-basis term). Returns {deckey: [t1, t2, t3]}."""
    N = R.N
    found = {}
    assert not R.is_stab(v), "v is a stabilizer ray"
    supp = np.flatnonzero(np.abs(v) > TOL)

    def record(terms):
        if np.linalg.matrix_rank(np.array(terms).T, tol=1e-7) == 3:
            found.setdefault(deckey(terms), terms)

    if len(supp) == 3:
        record([np.eye(N, dtype=complex)[x] * v[x] for x in supp])
    for a in range(1, N):
        for b in range(N):
            sv = R.P.sigma(a, b, v)
            for eps in (1, -1):
                w = (v + eps * sv) / 2
                if not (np.abs(w) > TOL).any() or np.max(np.abs(w - v)) < 1e-7:
                    continue
                if R.is_stab(w):
                    Tw = R.T(w, a, b, eps)
                    for bp in Tw:                      # (i)
                        res = v - bp
                        if not (np.abs(res) > TOL).any():
                            continue
                        for r, t in R.enumerate_rank2(res):
                            record([bp, r, t])
                    for ib in range(len(Tw)):          # (iii), batched over a'
                        bp = Tw[ib]
                        u = v - bp
                        Dm = Tw - bp[None, :]
                        rows = np.array([ia for ia in range(len(Tw)) if ia != ib and
                                         not R._proportional(u, Dm[ia])])
                        if len(rows) == 0:
                            continue
                        U = np.broadcast_to(u, (len(rows), N))
                        for kk, al in one_parameter_batch(R, U, Dm[rows]):
                            if abs(al) < TOL or abs(al - 1) < TOL:
                                continue
                            ap = Tw[int(rows[kk])]
                            t1 = u - al * (ap - bp)
                            if not (np.abs(t1) > TOL).any():
                                continue
                            record([al * ap, (1 - al) * bp, t1])
                for r, t in R.enumerate_rank2(w):      # (ii)
                    if not in_eigenspace(R, r, a, b, eps):
                        continue                       # not of the form (c2 Pi t2, c3 Pi t3)
                    Tr = R.T(r, a, b, eps)
                    Tt = R.T(t, a, b, eps)
                    res = v[None, None, :] - Tr[:, None, :] - Tt[None, :, :]
                    res = res.reshape(-1, N)
                    good = R.D.is_stab(res)
                    for j in np.flatnonzero(good):
                        ir, it = divmod(j, len(Tt))
                        record([Tr[ir], Tt[it], res[j]])
    for key, terms in found.items():
        assert R.D.is_stab(np.array(terms)).all()
        assert np.max(np.abs(sum(terms) - v)) < 1e-7
    return found


# ----------------------------------------------------------------------------- items for rank 4

def items(n):
    """The (a, b, eps) with nonzero X-part a, in a fixed order."""
    N = 1 << n
    out = []
    for a in range(1, N):
        for b in range(N):
            for eps in (1, -1):
                out.append((a, b, eps))
    return out


def precheck_item(R, phi, a, b, eps):
    """chi(Pi^eps_(a,b) phi): returns (rank_class, w) with rank_class in
    {"zero", "phi", 1, 2, 3} where 3 means chi >= 3."""
    w = R.P.proj(a, b, eps, phi)
    if not (np.abs(w) > TOL).any():
        return "zero", w
    if np.max(np.abs(w - phi)) < 1e-7:
        return "phi", w
    if R.is_stab(w):
        return 1, w
    if R.rank_le_2(w):
        return 2, w
    return 3, w


def fiber_lift_triples(R, phi, decs3, a, b, eps, found, counts):
    """Survivors independent: for every three-term decomposition (r2, r3, r4) of v and
    every (a2, a3, a4) in the fibers, phi - a2 - a3 - a4 must be a stabilizer ray."""
    N = R.N
    for key3, (r2, r3, r4) in decs3.items():
        if not all(in_eigenspace(R, r, a, b, eps) for r in (r2, r3, r4)):
            counts["triples_outside_eigenspace"] = counts.get("triples_outside_eigenspace", 0) + 1
            continue
        F2, F3, F4 = (R.T(r, a, b, eps) for r in (r2, r3, r4))
        base = (phi[None, None, :] - F3[:, None, :] - F4[None, :, :]).reshape(-1, N)
        for a2 in F2:
            res = base - a2[None, :]
            counts["residuals"] += len(res)
            for j in np.flatnonzero(R.D.is_stab(res)):
                i3, i4 = divmod(j, len(F4))
                terms = [a2, F3[i3], F4[i4], res[j]]
                record4(R, phi, terms, found, counts)


def record4(R, phi, terms, found, counts):
    assert np.max(np.abs(sum(terms) - phi)) < 1e-7
    assert R.D.is_stab(np.array(terms)).all()
    if np.linalg.matrix_rank(np.array(terms).T, tol=1e-7) == 4:
        found.setdefault(deckey(terms), terms)
    else:
        counts["dependent_quadruples"] += 1


def ray_directions_in_span(R, r, s):
    """Every stabilizer ray in span(r, s), r and s independent rays, as a list of
    (w, kr, ks) with w = kr r + ks s: s itself, and r - alpha s for alpha in the
    candidate set of Note 6e, Lemma 7 (alpha = 0 is r)."""
    out = [(s, 0.0, 1.0)]
    alphas = set([0.0])
    for al in R.one_parameter(r, s):
        alphas.add(complex(al))
    for al in sorted(alphas, key=lambda z: (z.real, z.imag)):
        w = r - al * s
        if (np.abs(w) > TOL).any() and R.is_stab(w):
            out.append((w, 1.0, -al))
    return out


def rank4_item_degenerate(R, phi, v, a, b, eps, found, counts):
    """Item with chi(v) = 2. The survivors' projections p_j = c_j Pi t_j (j in S)
    span a space of dimension rho; chi(v) = 2 leaves |S| = 3 with rho = 3 (same lift
    as the regular item), |S| = 2 with rho = 2 (Two(v), fibers, residual of rank 2),
    and |S| = 3 with rho = 2 (Two(v) gives (r, s) proportional to two of the p_j, the
    third is a ray w in span(r, s), c_j t_j = beta_j a_j with a_2 in T(r), a_3 in
    T(s), a_4 in T(w), beta_2 + beta_4 kr = beta_3 + beta_4 ks = 1, and
    phi - (1 - beta kr) a_2 - (1 - beta ks) a_3 - beta a_4 = (phi - a_2 - a_3) -
    beta (a_4 - kr a_2 - ks a_3) is a stabilizer ray for the one free parameter
    beta, pinned by Lemma 7 since u proportional to d would give chi(phi) <= 3)."""
    N = R.N
    t0 = time.time()
    verbose = os.environ.get("G3B_VERBOSE")
    if os.environ.get("G3B_SKIP_PART1"):           # testing only: parts 2 and 3 alone
        decs3 = {}
    else:
        decs3 = enumerate_rank3_all(R, v)
    counts["three_term_decompositions_of_v"] = len(decs3)
    fiber_lift_triples(R, phi, decs3, a, b, eps, found, counts)
    two = R.enumerate_rank2(v)
    counts["two_term_decompositions_of_v"] = len(two)
    if verbose:
        print(f"      degenerate: {len(decs3)} triples, {len(two)} pairs, part 1 done {time.time() - t0:.0f}s", file=sys.stderr, flush=True)
    for r, s in two:
        if not in_eigenspace(R, r, a, b, eps):
            counts["pairs_outside_eigenspace"] = counts.get("pairs_outside_eigenspace", 0) + 1
            continue
        Fr, Fs = R.T(r, a, b, eps), R.T(s, a, b, eps)
        # |S| = 2: residual of rank <= 2. Necessary condition first (Note 6e, Lemma 6):
        # a residual c1 t1 + c2 t2 has a Hermitian Pauli Q' with Pi' res a stabilizer
        # ray different from 0 and res; the full two-term enumeration runs on the
        # residuals passing that filter.
        res = (phi[None, None, :] - Fr[:, None, :] - Fs[None, :, :]).reshape(-1, N)
        nz = (np.abs(res) > TOL).any(axis=1)
        counts["rank2_residual_tests"] += int(nz.sum())
        assert not R.D.is_stab(res[nz]).any(), "phi would have rank <= 3"
        cand = rank2_filter(R, res[nz])
        counts["rank2_filter_survivors"] = counts.get("rank2_filter_survivors", 0) + int(cand.sum())
        for j in np.flatnonzero(nz)[cand]:
            for p, q in R.enumerate_rank2(res[j]):
                i3, i4 = divmod(int(j), len(Fs))
                record4(R, phi, [Fr[i3], Fs[i4], p, q], found, counts)
        if verbose:
            print(f"      pair: part 2 done {time.time() - t0:.0f}s, {len(found)} found", file=sys.stderr, flush=True)
        # |S| = 3, rho = 2: one-parameter family
        dirs = ray_directions_in_span(R, r, s)
        counts["ray_directions"] += len(dirs)
        for w, kr, ks in dirs:
            if verbose:
                print(f"      pair: direction {time.time() - t0:.0f}s, {len(found)} found", file=sys.stderr, flush=True)
            Fw = R.T(w, a, b, eps)
            for a2 in Fr:
                # rows over (a3, a4)
                U = (phi - a2)[None, None, :] - Fs[:, None, :]
                U = np.broadcast_to(U, (len(Fs), len(Fw), N)).reshape(-1, N)
                Dm = (Fw[None, :, :] - kr * a2[None, None, :] - ks * Fs[:, None, :]).reshape(-1, N)
                # a genuine configuration has d != 0 and u not proportional to d (else
                # chi(phi) <= 3); other rows of the enumeration are skipped
                keep = np.array([(np.abs(Dm[k]) > TOL).any() and not R._proportional(U[k], Dm[k])
                                 for k in range(len(U))])
                rows = np.flatnonzero(keep)
                counts["one_parameter_rows"] += len(rows)
                if len(rows) == 0:
                    continue
                for kk, beta in one_parameter_batch(R, U[rows], Dm[rows]):
                    k = int(rows[kk])
                    if abs(beta) < TOL or abs(1 - beta * kr) < TOL or abs(1 - beta * ks) < TOL:
                        continue
                    i3, i4 = divmod(k, len(Fw))
                    t1 = U[k] - beta * Dm[k]
                    record4(R, phi, [(1 - beta * kr) * a2, (1 - beta * ks) * Fs[i3], beta * Fw[i4], t1],
                            found, counts)


def rank4_item(R, phi, a, b, eps):
    """One item (Q = (a, b), eps): all optimal decompositions of phi whose killed term
    is annihilated by Pi^eps_Q. Regular path when chi(Pi phi) = 3, degenerate path
    when chi(Pi phi) = 2; chi(Pi phi) <= 1 (not occurring for g_2 (x) g_3) is refused.
    Returns (record dict, {deckey: [4 terms]})."""
    t0 = time.time()
    cls, v = precheck_item(R, phi, a, b, eps)
    rec = {"item": [a, b, eps], "v_class": cls, "v_key": list(vkey(v))}
    found = {}
    counts = {"residuals": 0, "dependent_quadruples": 0, "rank2_residual_tests": 0, "ray_directions": 0,
              "one_parameter_rows": 0}
    if cls == 3:
        decs3 = enumerate_rank3_all(R, v)
        counts["three_term_decompositions_of_v"] = len(decs3)
        fiber_lift_triples(R, phi, decs3, a, b, eps, found, counts)
        rec["status"] = "done"
    elif cls == 2:
        rank4_item_degenerate(R, phi, v, a, b, eps, found, counts)
        rec["status"] = "done"
    else:
        rec["status"] = "refused"
    rec["counts"] = counts
    rec["four_term_decompositions"] = sorted(
        [[vec_record(t) for t in terms] for terms in found.values()], key=lambda d: json.dumps(d))
    rec["seconds"] = round(time.time() - t0, 2)
    return rec, found


# ----------------------------------------------------------------------------- lifts

def lifts_of(R, t):
    """{0} u {mu sigma_P t}: every possible other slice of a stabilizer state whose
    base slice is t (Note 5, Lemma 4, item 2), deduplicated."""
    N = R.N
    out = [np.zeros(N, complex)]
    for a in range(N):
        for b in range(N):
            s = R.P.sigma(a, b, t)
            for mu in ROOTS:
                out.append(mu * s)
    return dedupe_rows(R.D, np.array(out))


def lift_decompositions(R, decs, slice1, verbose=True):
    """For each decomposition of the base slice, all lift patterns with
    sum_j L_j = slice1. Returns list of (deckey, [L_j]) solutions."""
    sols = []
    checked = 0
    for key, terms in decs.items():
        Ls = [lifts_of(R, t) for t in terms]
        k = len(terms)
        h = k // 2
        left = Ls[:h]
        right = Ls[h:]
        # sums over the left half and over the right half
        def allsums(lst):
            acc = np.zeros((1, R.N), complex)
            idx = [()]
            for L in lst:
                acc = (acc[:, None, :] + L[None, :, :]).reshape(-1, R.N)
                idx = [i + (j,) for i in idx for j in range(len(L))]
            return acc, idx
        SL, iL = allsums(left)
        SR, iR = allsums(right)
        checked += len(SL) * len(SR)
        need = slice1[None, :] - SR            # need[j] = slice1 - SR[j]; want SL[i] == need[j]
        # hash join on rounded entries
        def keys(M):
            Mr = np.concatenate([np.round(M.real * 4096), np.round(M.imag * 4096)], axis=1).astype(np.int64)
            return [hashlib.blake2b(row.tobytes(), digest_size=16).digest() for row in np.ascontiguousarray(Mr)]
        kl = keys(SL)
        table = {}
        for i, kk in enumerate(kl):
            table.setdefault(kk, []).append(i)
        for j, kk in enumerate(keys(need)):
            for i in table.get(kk, []):
                if np.max(np.abs(SL[i] + SR[j] - slice1)) < 1e-7:
                    Lsol = [left[m][iL[i][m]] for m in range(len(left))] + \
                           [right[m][iR[j][m]] for m in range(len(right))]
                    sols.append((key, terms, Lsol))
    if verbose:
        print(f"  lift patterns checked: {checked}")
    return sols, checked


def is_stabilizer_state_vector(v):
    """Direct test (no dictionary): support an affine flat, equal moduli, phases a
    quadratic form mod 4 on the flat; v != 0."""
    n = int(round(np.log2(len(v))))
    supp = np.flatnonzero(np.abs(v) > TOL)
    if len(supp) == 0:
        return False
    mods = np.abs(v[supp])
    if np.max(np.abs(mods - mods[0])) > 1e-7:
        return False
    x0 = int(supp[0])
    S = set(int(x) for x in supp)
    dirs = sorted(x ^ x0 for x in S)
    # affine flat: closed under x0 + (d1 ^ d2)
    k = int(round(np.log2(len(S))))
    if (1 << k) != len(S):
        return False
    for d1 in dirs:
        for d2 in dirs:
            if (x0 ^ d1 ^ d2) not in S:
                return False
    # phases relative to x0 must be fourth roots of unity and quadratic
    ph = v[supp] / v[x0]
    q = np.rint(np.angle(ph) / (np.pi / 2)).astype(int) % 4
    if np.max(np.abs(ph - (1j) ** q)) > 1e-7:
        return False
    f = {int(x): int(qq) for x, qq in zip(supp, q)}
    # quadratic: f(x0+d1+d2) - f(x0+d1) - f(x0+d2) + f(x0) is bilinear in (d1,d2) and
    # takes values in {0, 2}; check the cocycle identity on all triples of directions
    def B(d1, d2):
        return (f[x0 ^ d1 ^ d2] - f[x0 ^ d1] - f[x0 ^ d2] + f[x0]) % 4
    for d1 in dirs:
        for d2 in dirs:
            if B(d1, d2) % 2:
                return False
            for d3 in dirs:
                if (B(d1 ^ d2, d3) - B(d1, d3) - B(d2, d3)) % 4:
                    return False
    return True


# ----------------------------------------------------------------------------- symmetry

def block_permutations(name):
    """Qubit permutations preserving gg_A_B: S_A on the low block times S_B on the high
    block. Returns a list of bit permutations pi (tuples: qubit i goes to pi[i])."""
    _, A, B = name.split("_")
    A, B = int(A), int(B)
    out = []
    for p1 in itertools.permutations(range(A)):
        for p2 in itertools.permutations(range(A, A + B)):
            out.append(tuple(p1) + tuple(p2))
    return out


def perm_bits(x, pi):
    y = 0
    for i, j in enumerate(pi):
        if (x >> i) & 1:
            y |= 1 << j
    return y


def perm_index(pi):
    n = len(pi)
    return np.array([perm_bits(x, pi) for x in range(1 << n)])


def perm_vector(v, pi):
    idx = perm_index(pi)
    out = np.zeros_like(v)
    out[idx] = v
    return out


def orbit_representatives(name, n):
    """Items up to the block permutations: {representative k: [orbit members k]}."""
    its = items(n)
    index = {it: k for k, it in enumerate(its)}
    perms = block_permutations(name)
    reps = {}
    seen = set()
    for k, (a, b, eps) in enumerate(its):
        if k in seen:
            continue
        orbit = sorted(set(index[(perm_bits(a, pi), perm_bits(b, pi), eps)] for pi in perms))
        for m in orbit:
            seen.add(m)
        reps[k] = orbit
    return reps


# ----------------------------------------------------------------------------- planted controls

def decode_state(D, idx):
    """Dictionary entry idx as a vector with entries in {0, 1, i, -1, -i}."""
    hi, lo = int(D.hi[idx]), int(D.lo[idx])
    N = 1 << D.n
    v = np.zeros(N, complex)
    for j in range(N):
        c = (lo >> (3 * j)) & 7 if j < 16 else (hi >> (3 * (j - 16))) & 7
        if c:
            v[j] = (1j) ** (c - 1)
    return v


def random_lifted_state(R, rng):
    """Random (n+1)-qubit stabilizer state with nonzero base slice: |0> u + |1> L with
    u from the dictionary and L in {0} u {mu sigma_P u}."""
    u = decode_state(R.D, int(rng.integers(R.D.size)))
    if rng.random() < 0.25:
        L = np.zeros_like(u)
    else:
        a, b = int(rng.integers(R.N)), int(rng.integers(R.N))
        L = ROOTS[int(rng.integers(4))] * R.P.sigma(a, b, u)
    return u, L


def lagrangian_items(R, t):
    """Items (a, b, eps) with a != 0, sigma_(a,b) in Lag(t), eps the killing sign."""
    out = []
    for a in range(1, R.N):
        for b in range(R.N):
            st = R.P.sigma(a, b, t)
            if np.max(np.abs(st - t)) < 1e-7:
                out.append((a, b, -1))
            elif np.max(np.abs(st + t)) < 1e-7:
                out.append((a, b, 1))
    return out


def cmd_planted(nbase, seed, which="planted", cap=None):
    """Planted control: psi = sum_j c_j (|0> u_j + |1> L_j) on nbase + 1 qubits with
    random stabilizer terms and random coefficients, retried until the base slice
    phi = sum c_j u_j has rank 4 (decided by the rank-3 search of Note 6e). Then the
    items of the base are run (all of them, or those of the planted terms' Lagrangians,
    which must list the planted base decomposition), the decompositions found are
    lifted, and the planted decomposition must be among the lifts."""
    rng = np.random.default_rng(seed)
    D = get_dict(nbase)
    R = Rank3(nbase, D)
    coeff_pool = np.array([1, -1, 1j, 2, 0.5, 1 + 1j, -0.5, 3])
    for attempt in range(200):
        us, Ls, cs = [], [], []
        for j in range(4):
            u, L = random_lifted_state(R, rng)
            us.append(u); Ls.append(L); cs.append(coeff_pool[int(rng.integers(len(coeff_pool)))])
        phi = sum(c * u for c, u in zip(cs, us))
        if np.linalg.matrix_rank(np.array(us).T, tol=1e-7) < 4:
            continue
        if R.is_stab(phi) or R.rank_le_2(phi):
            continue
        if R.search(phi, verbose=False, stop_at_first=True):
            continue
        break
    else:
        raise SystemExit("no rank-4 base found")
    s1 = sum(c * L for c, L in zip(cs, Ls))
    psi = np.concatenate([phi, s1])
    terms_base = [c * u for c, u in zip(cs, us)]
    key_planted = deckey(terms_base)
    print(f"planted control nbase={nbase} seed={seed}: base |supp| {support_size(phi)}, rank 4 after {attempt + 1} draws; "
          f"planted base terms supports {[support_size(t) for t in terms_base]}, lifts nonzero "
          f"{[bool((np.abs(L) > TOL).any()) for L in Ls]}")
    its = items(nbase)
    if which == "all":
        ks = list(range(len(its)))
    else:
        ks = set()
        for u in us:
            for it in lagrangian_items(R, u):
                ks.add(its.index(it))
        ks = sorted(ks)
        if cap:
            ks = [ks[i] for i in sorted(rng.choice(len(ks), size=min(cap, len(ks)), replace=False).tolist())]
    t0 = time.time()
    decs = {}
    classes = {}
    hit_items = []
    for k in ks:
        a, b, eps = its[k]
        rec, found = rank4_item(R, phi, a, b, eps)
        classes[str(rec["v_class"])] = classes.get(str(rec["v_class"]), 0) + 1
        hit = key_planted in found
        if hit:
            hit_items.append((k, rec["v_class"]))
        print(f"    item {k} class {rec['v_class']}: {len(found)} decompositions, planted {'found' if hit else 'MISSING'}, "
              f"{rec['seconds']}s, counts {rec['counts']}", flush=True)
        if which == "planted":
            assert hit, "a Lagrangian item of a planted term must list the planted decomposition"
        decs.update(found)
    print(f"  {len(ks)} items run ({which}), classes {classes}, {len(decs)} optimal decompositions of the base, "
          f"planted base decomposition found at {len(hit_items)} items {hit_items[:8]} ({time.time() - t0:.0f}s)")
    assert key_planted in decs, "planted base decomposition missed"
    sols, checked = lift_decompositions(R, decs, s1, verbose=False)
    full = set()
    for key, terms, Lsol in sols:
        lifted = [np.concatenate([t, L]) for t, L in zip(terms, Lsol)]
        assert all(is_stabilizer_state_vector(v) for v in lifted)
        assert np.max(np.abs(sum(lifted) - psi)) < 1e-7
        full.add(tuple(sorted(tuple(np.round(v * 4096).astype(int).tolist()) for v in
                              [np.concatenate([x.real, x.imag]) for x in lifted])))
    planted_full = tuple(sorted(tuple(np.round(v * 4096).astype(int).tolist()) for v in
                                [np.concatenate([x.real, x.imag]) for x in
                                 [np.concatenate([c * u, c * L]) for c, u, L in zip(cs, us, Ls)]]))
    ok = planted_full in full
    print(f"  lifts: {checked} patterns, {len(full)} four-term decompositions of psi, planted recovered: {ok}")
    assert ok
    return 0


# ----------------------------------------------------------------------------- lift without dictionary (n >= 6)

def rows_key(M):
    Mr = np.concatenate([np.round(M.real * 4096), np.round(M.imag * 4096)], axis=1).astype(np.int64)
    return [hashlib.blake2b(row.tobytes(), digest_size=16).digest() for row in np.ascontiguousarray(Mr)]


def lifts_direct(P, t):
    N = P.N
    out = [np.zeros(N, complex)]
    for a in range(N):
        for b in range(N):
            s = P.sigma(a, b, t)
            for mu in ROOTS:
                out.append(mu * s)
    M = np.array(out)
    keys = rows_key(M)
    seen = {}
    for i, k in enumerate(keys):
        seen.setdefault(k, i)
    return M[sorted(seen.values())]


def cmd_lift_direct(base_file, full):
    """Lift the complete list of four-term decompositions of a base target (from
    lift_<base>.json) to `full` = base plus one top qubit, without a dictionary:
    lifts {0} u {mu sigma_P t}, meet in the middle, every lifted term verified by the
    direct stabilizer test."""
    psi, n1 = target(full)
    s0, s1 = slices_top(psi, n1)
    n = n1 - 1
    P = Paulis(n)
    agg = json.load(open(base_file))
    decs = [[vec_from_record(t) for t in d] for d in agg["decompositions"]]
    for terms in decs:
        assert np.max(np.abs(sum(terms) - s0)) < 1e-7
    print(f"{full}: {len(decs)} four-term decompositions of the base slice (complete={agg.get('base_complete', agg.get('complete'))})")
    t0 = time.time()
    found = []
    checked = 0
    for terms in decs:
        Ls = [lifts_direct(P, t) for t in terms]
        SL = (Ls[0][:, None, :] + Ls[1][None, :, :]).reshape(-1, P.N)
        SR = (Ls[2][:, None, :] + Ls[3][None, :, :]).reshape(-1, P.N)
        checked += len(SL) * len(SR)
        table = {}
        for i, k in enumerate(rows_key(SL)):
            table.setdefault(k, []).append(i)
        for j, k in enumerate(rows_key(s1[None, :] - SR)):
            for i in table.get(k, []):
                i0, i1 = divmod(i, len(Ls[1])); j2, j3 = divmod(j, len(Ls[3]))
                lifted = [np.concatenate([t, L]) for t, L in
                          zip(terms, [Ls[0][i0], Ls[1][i1], Ls[2][j2], Ls[3][j3]])]
                if np.max(np.abs(sum(lifted) - psi)) < 1e-7 and all(is_stabilizer_state_vector(v) for v in lifted):
                    found.append(lifted)
    print(f"{full}: {checked} lift patterns, {len(found)} four-term decompositions ({time.time() - t0:.0f}s)")
    out = {"target": full, "base_file": os.path.basename(base_file), "lift_patterns": checked,
           "decompositions": [[vec_record(v) for v in dec] for dec in found]}
    out["sha256"] = sha(out)
    with open(os.path.join(RESULTS, f"lift_{full}.json"), "w") as f:
        json.dump(out, f)
    if found:
        print(f"DECOMPOSITION FOUND: chi({full}) = 4")
    elif not decs:
        print(f"the base slice has no four-term decomposition (its rank is at least 5), so a four-term "
              f"decomposition of {full} would restrict to one at the base (Note 5, slice lemma): none exists")
        print(f"CERTIFIED chi({full}) >= 5 (base list empty, lift sha256 {out['sha256'][:16]})")
    else:
        print(f"CERTIFIED chi({full}) >= 5 (lift sha256 {out['sha256'][:16]})")
    return 0


def cmd_selftest(seed=3):
    """Batch routines against their scalar originals, the direct stabilizer test against
    the dictionary, and the (3,4) control."""
    rng = np.random.default_rng(seed)
    n = 4
    D = get_dict(n)
    R = Rank3(n, D)
    # one_parameter vs batch on planted u = t + alpha d
    rows_U, rows_D, truth = [], [], []
    for k in range(60):
        t = decode_state(D, int(rng.integers(D.size))) * (1 + 0.5j)
        d = decode_state(D, int(rng.integers(D.size))) - 0.5 * decode_state(D, int(rng.integers(D.size)))
        al = complex(rng.integers(-3, 4), rng.integers(-2, 3)) / 2
        u = t + al * d
        if R._proportional(u, d) or not (np.abs(d) > TOL).any():
            continue
        rows_U.append(u); rows_D.append(d); truth.append(al)
    U, Dm = np.array(rows_U), np.array(rows_D)
    batch = {}
    for k, al in one_parameter_batch(R, U, Dm):
        batch.setdefault(k, set()).add((round(al.real, 6), round(al.imag, 6)))
    bad = 0
    for k in range(len(U)):
        scal = set((round(complex(a).real, 6), round(complex(a).imag, 6)) for a in R.one_parameter(U[k], Dm[k]))
        planted = (round(truth[k].real, 6), round(truth[k].imag, 6))
        if scal != batch.get(k, set()) or planted not in scal:
            bad += 1
    print(f"one_parameter batch vs scalar on {len(U)} planted rows: {bad} mismatches")
    assert bad == 0
    # direct stabilizer test vs dictionary
    ok = 0
    for k in range(300):
        v = decode_state(D, int(rng.integers(D.size))) * ROOTS[int(rng.integers(4))] * (0.5 if k % 2 else 2.0)
        assert is_stabilizer_state_vector(v)
        w = v.copy()
        j = int(rng.choice(np.flatnonzero(np.abs(w) > TOL)))
        w[j] *= 1.0 + 1.0j if k % 3 else -1.0 + 0.0j   # a non-root phase or a sign flip
        assert is_stabilizer_state_vector(w) == bool(R.D.is_stab(w[None, :])[0])
        ok += 1
    print(f"direct stabilizer test agrees with the dictionary on {ok} states and perturbations")
    # rank2_filter passes every rank-2 vector
    RES = []
    for k in range(50):
        RES.append(decode_state(D, int(rng.integers(D.size))) + 2.0 * decode_state(D, int(rng.integers(D.size))))
    RES = np.array(RES)
    nz = (np.abs(RES) > TOL).any(axis=1)
    f = rank2_filter(R, RES[nz])
    print(f"rank2_filter passes {int(f.sum())} of {int(nz.sum())} planted rank-<=2 vectors")
    assert f.all()
    return 0


# ----------------------------------------------------------------------------- CLI

def cmd_precheck(name, lo=None, hi=None):
    phi, n = target(name)
    D = get_dict(n)
    R = Rank3(n, D)
    P = R.P
    syms = pauli_symmetries(P, phi)
    print(f"{name}: n={n}, |supp|={support_size(phi)}, Pauli symmetries (nontrivial): {syms}")
    its = items(n)
    lo = lo or 0
    hi = hi or len(its)
    t0 = time.time()
    classes = {}
    out = []
    for k in range(lo, hi):
        a, b, eps = its[k]
        cls, w = precheck_item(R, phi, a, b, eps)
        classes[str(cls)] = classes.get(str(cls), 0) + 1
        out.append({"k": k, "item": [a, b, eps], "class": cls, "supp": support_size(w)})
        if (k - lo + 1) % 100 == 0:
            print(f"  {k - lo + 1}/{hi - lo} items, {time.time() - t0:.0f}s, classes {classes}", flush=True)
    print(f"{name} precheck items {lo}..{hi}: classes {classes}, {time.time() - t0:.1f}s, "
          f"{R.stats['lookups']} lookups")
    os.makedirs(RESULTS, exist_ok=True)
    rec = {"target": name, "range": [lo, hi], "classes": classes, "items": out,
           "pauli_symmetries": syms}
    rec["sha256"] = sha({k: v for k, v in rec.items()})
    with open(os.path.join(RESULTS, f"precheck_{name}_{lo}_{hi}.json"), "w") as f:
        json.dump(rec, f)
    return classes


def cmd_item(name, k, outdir=None, force=False):
    phi, n = target(name)
    outdir = outdir or os.path.join(RESULTS, name)
    os.makedirs(outdir, exist_ok=True)
    fn = os.path.join(outdir, f"item_{k}.json")
    if os.path.exists(fn) and not force:
        print(f"item {k}: present, skipped")
        return
    D = get_dict(n)
    R = Rank3(n, D)
    a, b, eps = items(n)[k]
    t0 = time.time()
    rec, found = rank4_item(R, phi, a, b, eps)
    content = {kk: rec[kk] for kk in rec if kk not in ("seconds",)}
    rec["k"] = k
    rec["target"] = name
    rec["content_sha256"] = sha(content)
    rec["wall_seconds"] = round(time.time() - t0, 2)
    rec["lookups"] = R.stats["lookups"]
    with open(fn, "w") as f:
        json.dump(rec, f)
    print(f"item {k} {name} Q=({a:0{n}b},{b:0{n}b}) eps={eps}: {rec['status']}, v class {rec['v_class']}, "
          f"3-decs {rec.get('three_term_decompositions_of_v', '-')}, 4-decs "
          f"{len(rec.get('four_term_decompositions', []))}, {rec['wall_seconds']}s, hash {rec['content_sha256'][:16]}")


def load_items(name, ks, outdir=None):
    outdir = outdir or os.path.join(RESULTS, name)
    recs = {}
    missing = []
    for k in ks:
        fn = os.path.join(outdir, f"item_{k}.json")
        if not os.path.exists(fn):
            missing.append(k)
            continue
        rec = json.load(open(fn))
        content = {kk: rec[kk] for kk in rec if kk not in
                   ("seconds", "k", "target", "content_sha256", "wall_seconds", "lookups")}
        if sha(content) != rec["content_sha256"]:
            raise SystemExit(f"item {k}: content hash mismatch")
        recs[k] = rec
    return recs, missing


def cmd_aggregate(name, recheck=0, seed=0, symmetric=True):
    """Collects the item records (orbit representatives when symmetric), verifies the
    hashes, applies the block permutations, and writes the complete list of optimal
    decompositions of the target. Seeded re-runs of `recheck` representatives are
    compared on content hash."""
    phi, n = target(name)
    its = items(n)
    reps = orbit_representatives(name, n) if symmetric else {k: [k] for k in range(len(its))}
    recs, missing = load_items(name, sorted(reps))
    if missing:
        print(f"NOT COMPLETE: {len(missing)} of {len(reps)} representative items missing, first {missing[:10]}")
        return 1
    refused = [k for k, r in recs.items() if r["status"] != "done"]
    D = get_dict(n)
    R = Rank3(n, D)
    perms = block_permutations(name) if symmetric else [tuple(range(n))]
    for pi in perms:
        assert np.max(np.abs(perm_vector(phi, pi) - phi)) < 1e-12
    decs = {}
    nrec = 0
    for k, r in recs.items():
        for d in r.get("four_term_decompositions", []):
            nrec += 1
            terms0 = [vec_from_record(t) for t in d]
            for pi in perms:
                terms = [perm_vector(t, pi) for t in terms0]
                assert R.D.is_stab(np.array(terms)).all()
                assert np.max(np.abs(sum(terms) - phi)) < 1e-7
                assert np.linalg.matrix_rank(np.array(terms).T, tol=1e-7) == 4
                decs.setdefault(deckey(terms), terms)
    classes = {}
    for r in recs.values():
        classes[str(r["v_class"])] = classes.get(str(r["v_class"]), 0) + 1
    cpu = sum(r["wall_seconds"] for r in recs.values()) / 3600
    print(f"{name}: {len(its)} items in {len(reps)} orbits under {len(perms)} block permutations; "
          f"representative classes {classes}; {len(refused)} refused {refused[:20]}; {nrec} four-term records, "
          f"{len(decs)} distinct optimal decompositions of {name} after the group; {cpu:.2f} CPU-h")
    digest = sha(sorted(r["content_sha256"] for r in recs.values()))
    print(f"content digest over {len(recs)} item records: {digest}")
    ok = not refused
    if recheck:
        rng = np.random.default_rng(seed)
        ks = sorted(rng.choice(sorted(reps), size=recheck, replace=False).tolist())
        for k in ks:
            a, b, eps = its[k]
            rec, _ = rank4_item(R, phi, a, b, eps)
            content = {kk: rec[kk] for kk in rec if kk not in ("seconds",)}
            h = sha(content)
            match = h == recs[k]["content_sha256"]
            ok &= match
            print(f"  recheck item {k} (seed {seed}): content hash {h[:16]} {'matches' if match else 'DIFFERS'}")
    out = {"target": name, "items": len(its), "representatives": len(reps), "refused_items": refused,
           "digest": digest, "decompositions": [[vec_record(t) for t in terms] for terms in decs.values()],
           "complete": not refused}
    with open(os.path.join(RESULTS, f"decompositions_{name}.json"), "w") as f:
        json.dump(out, f)
    return 0 if ok else 1


def cmd_lift(base, full):
    """base = gg_2_3, full = gg_2_4: lift every optimal decomposition of the base
    slice to the full target and decide chi(full) <= 4."""
    phi, n = target(base)
    psi, n1 = target(full)
    assert n1 == n + 1
    s0, s1 = slices_top(psi, n1)
    assert np.max(np.abs(s0 - phi)) < 1e-12
    agg = json.load(open(os.path.join(RESULTS, f"decompositions_{base}.json")))
    D = get_dict(n)
    R = Rank3(n, D)
    decs = {}
    for d in agg["decompositions"]:
        terms = [vec_from_record(t) for t in d]
        decs[deckey(terms)] = terms
    print(f"{full}: base slice {base} with {len(decs)} optimal decompositions (complete={agg['complete']}), "
          f"other slice |supp| = {support_size(s1)}")
    t0 = time.time()
    sols, checked = lift_decompositions(R, decs, s1)
    full_decs = []
    for key, terms, Ls in sols:
        lifted = [np.concatenate([t, L]) for t, L in zip(terms, Ls)]
        st = [is_stabilizer_state_vector(v) for v in lifted]
        ok = np.max(np.abs(sum(lifted) - psi)) < 1e-7
        print(f"  lift found: terms stabilizer {st}, sum ok {ok}")
        if all(st) and ok:
            full_decs.append(lifted)
    print(f"{full}: {checked} lift patterns, {len(full_decs)} four-term decompositions, {time.time() - t0:.1f}s")
    out = {"target": full, "base": base, "base_complete": agg["complete"], "lift_patterns": checked,
           "decompositions": [[vec_record(v) for v in dec] for dec in full_decs]}
    out["sha256"] = sha(out)
    with open(os.path.join(RESULTS, f"lift_{full}.json"), "w") as f:
        json.dump(out, f)
    if not agg["complete"]:
        print(f"NOT CERTIFIED: the base enumeration has degenerate items")
        return 1
    if full_decs:
        print(f"DECOMPOSITION FOUND: chi({full}) = 4")
    else:
        print(f"CERTIFIED chi({full}) >= 5 (base digest {agg['digest'][:16]}, lift sha256 {out['sha256'][:16]})")
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "precheck":
        lo = int(sys.argv[3]) if len(sys.argv) > 3 else None
        hi = int(sys.argv[4]) if len(sys.argv) > 4 else None
        cmd_precheck(sys.argv[2], lo, hi)
    elif cmd == "item":
        cmd_item(sys.argv[2], int(sys.argv[3]), force="--force" in sys.argv)
    elif cmd == "aggregate":
        rc = int(sys.argv[3]) if len(sys.argv) > 3 else 0
        seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        raise SystemExit(cmd_aggregate(sys.argv[2], rc, seed, symmetric="--all-items" not in sys.argv))
    elif cmd == "planted":
        raise SystemExit(cmd_planted(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else "planted",
                                     int(sys.argv[5]) if len(sys.argv) > 5 else None))
    elif cmd == "lift-direct":
        raise SystemExit(cmd_lift_direct(sys.argv[2], sys.argv[3]))
    elif cmd == "selftest":
        raise SystemExit(cmd_selftest())
    elif cmd == "reps":
        name = sys.argv[2]
        _, n = target(name)
        reps = orbit_representatives(name, n)
        print(" ".join(str(k) for k in sorted(reps)))
        print(f"# {len(reps)} orbits of {len(items(n))} items", file=sys.stderr)
    elif cmd == "lift":
        raise SystemExit(cmd_lift(sys.argv[2], sys.argv[3]))
    else:
        raise SystemExit(f"unknown command {cmd}")
