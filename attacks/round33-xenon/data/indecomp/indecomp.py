"""Word dictionaries for |T>^m: letters, matroid components, hyperplane covers,
and exact word ranks by MILP.

Frame. Everything here lives in the T frame, |T> = (|0> + w|1>)/sqrt 2 with
w = exp(i pi/4), because there the Galois structure is clean: the unnormalized
m-copy target 2^{m/2} |T>^m = E_m + w O_m with E_m, O_m Gaussian-integer
vectors (E_m[x] = i^{|x|/2} on even-weight x, O_m[x] = i^{(|x|-1)/2} on odd
weight). The repository's qubit_H state cos(pi/8)|0> + sin(pi/8)|1> is
C|T> up to phase with C = S H, so a subspace V here corresponds to C^(x)m V
in the repository's frame; `to_repo_frame` performs that change of frame on
vectors and `witness_term` writes a letter as a (k, x0, W, Q, l) term in the
repository's frame.

Letters are stored unnormalized, with entries in {0, +-1, +-i}; a letter with
support 2^k has norm 2^{k/2}.
"""

from __future__ import annotations

import itertools
import os
import sys
import time

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "verify_challenge"))
sys.path.insert(0, os.path.join(ROOT, "research", "constructions"))

from to_witness import NotStabilizer, term_from_vector  # noqa: E402

W8 = np.exp(1j * np.pi / 4)
I4 = np.array([1, 1j, -1, -1j])
TOL = 1e-9

# ------------------------------------------------------------- targets ----


def t_state():
    return np.array([1, W8]) / np.sqrt(2)


def target_T(m):
    v = t_state()
    out = v
    for _ in range(m - 1):
        out = np.kron(out, v)
    return out


def weights(n):
    """Hamming weight of every index 0..2^n-1 (most significant qubit first)."""
    idx = np.arange(1 << n)
    return np.array([bin(i).count("1") for i in idx])


def galois_plane(n):
    """(E_n, O_n): Gaussian-integer vectors with 2^{n/2} |T>^n = E_n + w O_n."""
    wt = weights(n)
    E = np.where(wt % 2 == 0, I4[(wt // 2) % 4], 0).astype(complex)
    O = np.where(wt % 2 == 1, I4[((wt - 1) // 2) % 4], 0).astype(complex)
    return E, O


def repo_clifford():
    """C = S H with C|T> proportional to the repository's qubit_H state."""
    H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    S = np.diag([1, 1j])
    return S @ H


def to_repo_frame(v, m):
    C = repo_clifford()
    out = np.asarray(v, dtype=complex).reshape((2,) * m)
    for q in range(m):
        out = np.moveaxis(np.tensordot(C, out, axes=([1], [q])), 0, q)
    return out.reshape(-1)


def witness_term(letter, m):
    """(k, x0, W, Q, l) of the letter after the change of frame to qubit_H."""
    return term_from_vector(to_repo_frame(letter, m), 2, m)


# --------------------------------------------------------- dictionary ----


def _rref_bases(n, k):
    """Every k x n reduced row echelon matrix over F_2 (one per subspace)."""
    out = []
    for piv in itertools.combinations(range(n), k):
        free = [[c for c in range(n) if c > piv[i] and c not in piv] for i in range(k)]
        nfree = sum(len(f) for f in free)
        for bits in itertools.product((0, 1), repeat=nfree):
            W = np.zeros((k, n), dtype=np.int64)
            pos = 0
            for i in range(k):
                W[i, piv[i]] = 1
                for c in free[i]:
                    W[i, c] = bits[pos]
                    pos += 1
            out.append((W, piv))
    return out


def _phase_patterns(k):
    """Exponent table (4^k 2^{k(k-1)/2}, 2^k) of i-powers for the phases
    i^{l.y} (-1)^{sum_{i<j} Q_ij y_i y_j}; the diagonal of Q is absorbed by l."""
    Y = np.array(list(itertools.product((0, 1), repeat=k)), dtype=np.int64)  # (2^k, k)
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    YY = np.array([[y[i] * y[j] for (i, j) in pairs] for y in Y], dtype=np.int64)  # (2^k, P)
    L = np.array(list(itertools.product(range(4), repeat=k)), dtype=np.int64)  # (4^k, k)
    Qs = np.array(list(itertools.product((0, 1), repeat=len(pairs))), dtype=np.int64)  # (2^P, P)
    lin = (L @ Y.T) % 4                       # (4^k, 2^k)
    quad = (2 * (Qs @ YY.T)) % 4 if pairs else np.zeros((1, 1 << k), dtype=np.int64)
    exps = (lin[:, None, :] + quad[None, :, :]) % 4
    return exps.reshape(-1, 1 << k), Y


def stab_dictionary(n, verbose=False):
    """Every n-qubit stabilizer state up to phase, unnormalized, as a uint8
    code array (N, 2^n): 0 = zero entry, 1 + e = i^e. Count checked against
    2^n prod (2^j + 1)."""
    t0 = time.time()
    dim = 1 << n
    blocks = []
    wts = (1 << (n - 1 - np.arange(n)))
    for k in range(n + 1):
        exps, Y = _phase_patterns(k)
        codes = (1 + exps).astype(np.uint8)   # (P, 2^k)
        for W, piv in _rref_bases(n, k):
            nonpiv = [c for c in range(n) if c not in piv]
            for bits in itertools.product((0, 1), repeat=len(nonpiv)):
                x0 = np.zeros(n, dtype=np.int64)
                x0[nonpiv] = bits
                pts = (x0[None, :] + Y @ W) % 2    # (2^k, n)
                pos = pts @ wts
                block = np.zeros((codes.shape[0], dim), dtype=np.uint8)
                block[:, pos] = codes
                blocks.append(block)
    D = np.concatenate(blocks, axis=0)
    want = dim
    for j in range(1, n + 1):
        want *= (1 << j) + 1
    if D.shape[0] != want:
        raise AssertionError(f"{D.shape[0]} states on {n} qubits, expected {want}")
    if verbose:
        print(f"[dictionary n={n}: {want} states, {time.time() - t0:.1f}s]", flush=True)
    return D


def decode(codes):
    """uint8 codes -> complex vectors (unnormalized)."""
    codes = np.asarray(codes)
    table = np.concatenate(([0], I4))
    return table[codes]


def vec_key(v):
    """Phase-free exact key of a vector with entries in {0, +-1, +-i} times a scalar."""
    v = np.asarray(v, dtype=complex).ravel()
    nz = np.flatnonzero(np.abs(v) > 1e-9)
    w = v / v[nz[0]]
    return np.rint(w.real).astype(np.int8).tobytes() + np.rint(w.imag).astype(np.int8).tobytes()


def dict_index(D):
    """key -> row for a code dictionary."""
    X = decode(D)
    return {vec_key(X[i]): i for i in range(X.shape[0])}


# ------------------------------------------------------------ subspaces ----


def orth_basis(vectors, tol=1e-9):
    """Orthonormal basis (rows) of the span of the given vectors (rows)."""
    A = np.atleast_2d(np.asarray(vectors, dtype=complex))
    if A.shape[0] == 0:
        return np.zeros((0, A.shape[1]), dtype=complex)
    U, s, Vh = np.linalg.svd(A, full_matrices=False)
    r = int((s > tol * max(1.0, s[0])).sum())
    return Vh[:r]


def residual_norms(X, B):
    """Norms of the components of the rows of X orthogonal to the row space of B
    (B orthonormal rows)."""
    X = np.atleast_2d(X)
    if B.shape[0] == 0:
        return np.linalg.norm(X, axis=1)
    R = X - (X @ B.conj().T) @ B
    return np.linalg.norm(R, axis=1)


def in_span(x, B, tol=TOL):
    return residual_norms(np.asarray(x)[None, :], B)[0] <= tol * max(1.0, np.linalg.norm(x))


def letters_in_dict(B, D, tol=TOL, batch=200000):
    """Rows of the code dictionary D lying in the row space of B (orthonormal)."""
    hits = []
    for lo in range(0, D.shape[0], batch):
        X = decode(D[lo:lo + batch])
        r = residual_norms(X, B)
        nrm = np.linalg.norm(X, axis=1)
        hits.append(lo + np.flatnonzero(r <= tol * nrm))
    return np.concatenate(hits) if hits else np.zeros(0, dtype=np.int64)


def _flats(n):
    """Every affine flat of F_2^n as (k, index positions), k = 0..n."""
    wts = (1 << (n - 1 - np.arange(n)))
    out = []
    for k in range(n + 1):
        Y = np.array(list(itertools.product((0, 1), repeat=k)), dtype=np.int64).reshape(1 << k, k)
        for W, piv in _rref_bases(n, k):
            nonpiv = [c for c in range(n) if c not in piv]
            for bits in itertools.product((0, 1), repeat=len(nonpiv)):
                x0 = np.zeros(n, dtype=np.int64)
                x0[nonpiv] = bits
                pts = (x0[None, :] + Y @ W) % 2
                out.append((k, pts @ wts))
    return out


_FLAT_CACHE = {}
_PATTERN_CACHE = {}


def letters_in(B, n, tol=1e-7):
    """Every n-qubit stabilizer state in the row space of B (orthonormal rows),
    found flat by flat without the dictionary: for a flat F the vectors of V
    supported inside F form a subspace V_F, and a stabilizer state with support
    F is fixed by its values on dim(V_F) pivot points of F, each a fourth root
    of unity up to the global phase; when there are fewer stabilizer phase
    patterns on F than pivot patterns, those are tested for membership in V_F
    instead. Returns unnormalized vectors."""
    B = np.atleast_2d(B)
    dim = 1 << n
    if n not in _FLAT_CACHE:
        _FLAT_CACHE[n] = _flats(n)
    r = B.shape[0]
    out = []
    for k, pos in _FLAT_CACHE[n]:
        mask = np.ones(dim, dtype=bool)
        mask[pos] = False
        comp = np.flatnonzero(mask)
        if comp.size:
            # coefficient vectors c with (c @ B)[comp] = 0
            A = B[:, comp].T                 # (|comp|, r)
            U, s, Vh = np.linalg.svd(A, full_matrices=True)
            rank = int((s > 1e-9).sum()) if s.size else 0
            N = Vh[rank:].conj().T           # (r, dF)
        else:
            N = np.eye(r, dtype=complex)
        dF = N.shape[1]
        if dF == 0:
            continue
        M = (N.T @ B)[:, pos]                # (dF, 2^k) restriction to F
        # pivot points of F where M has full column rank
        Q, R, piv = _qr_pivot(M)
        if len(piv) < dF:
            continue
        total = 4 ** (dF - 1)
        n_stab = (4 ** k) * (2 ** (k * (k - 1) // 2))
        if n_stab < total:
            # fewer stabilizer phase patterns on F than pivot patterns: test
            # every stabilizer state with support exactly F for membership
            if k not in _PATTERN_CACHE:
                exps, _ = _phase_patterns(k)
                _PATTERN_CACHE[k] = I4[exps]                    # (P, 2^k) complex
            pats = _PATTERN_CACHE[k]
            BF = orth_basis(M)                                   # (dF, 2^k) orthonormal
            for lo in range(0, pats.shape[0], 1 << 15):
                Pc = pats[lo:lo + (1 << 15)]
                res = residual_norms(Pc, BF)
                for row in np.flatnonzero(res <= 1e-7 * np.sqrt(1 << k)):
                    full = np.zeros(dim, dtype=complex)
                    full[pos] = Pc[row]
                    out.append(full)
            continue
        Mp = M[:, piv]                       # (dF, dF)
        T = np.linalg.inv(Mp) @ M            # (dF, 2^k): values on F from pivot values
        chunk = 1 << 16
        for lo in range(0, total, chunk):
            idx = np.arange(lo, min(total, lo + chunk))
            digits = (idx[:, None] // (4 ** np.arange(dF - 1))[None, :]) % 4   # (c, dF-1)
            up = np.concatenate([np.ones((len(idx), 1), dtype=complex), I4[digits]], axis=1)
            U = up @ T                       # (c, 2^k)
            au = np.abs(U)
            ok = (au.min(axis=1) >= 1 - 1e-6) & (au.max(axis=1) <= 1 + 1e-6)
            if not ok.any():
                continue
            ex = np.angle(U[ok]) / (np.pi / 2)
            good = np.abs(ex - np.rint(ex)).max(axis=1) <= 1e-6
            for row in np.rint(ex[good]).astype(int) % 4:
                full = np.zeros(dim, dtype=complex)
                full[pos] = I4[row]
                try:
                    term_from_vector(full, 2, n, tol)
                except NotStabilizer:
                    continue
                out.append(full)
    return out


def _qr_pivot(M):
    """Column-pivoted QR of a (d x c) matrix; returns (Q, R, pivot columns)."""
    import scipy.linalg
    Q, R, P = scipy.linalg.qr(M, pivoting=True, mode="economic")
    d = np.abs(np.diag(R))
    rank = int((d > 1e-9 * max(1.0, d[0] if d.size else 1.0)).sum())
    return Q, R, list(P[:rank])


# ----------------------------------------------------- matroid structure ----


def greedy_basis(L, tol=1e-8):
    """Indices of a basis of the row space of L chosen greedily in order."""
    basis = []
    B = np.zeros((0, L.shape[1]), dtype=complex)
    for i in range(L.shape[0]):
        x = L[i]
        nx = np.linalg.norm(x)
        if nx < tol:
            continue
        r = x - (x @ B.conj().T) @ B if B.shape[0] else x
        nr = np.linalg.norm(r)
        if nr > tol * nx:
            B = np.vstack([B, r / nr])
            basis.append(i)
    return basis, B


def components(L, v, tol=1e-8):
    """Connected components of the linear matroid of the letters (rows of L),
    with the component carrying a nonzero part of v flagged.

    Returns dict with
      comps:    list of index lists (letters per component)
      carries:  list of bools (v has a nonzero component in V_i)
      s:        number of components carrying v
      v_in_span: whether v lies in span(L)
      v_parts:  the components v_i of v in the direct sum (rows)
    """
    L = np.atleast_2d(np.asarray(L, dtype=complex))
    nL = L.shape[0]
    basis, B = greedy_basis(L, tol)
    Lb = L[basis]                                   # (r, d)
    # coordinates of every letter and of v in the basis
    coords = np.linalg.lstsq(Lb.T, L.T, rcond=None)[0].T   # (nL, r)
    cv = np.linalg.lstsq(Lb.T, v, rcond=None)[0]           # (r,)
    v_in = np.linalg.norm(cv @ Lb - v) <= 1e-7 * max(1.0, np.linalg.norm(v))
    parent = list(range(len(basis)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for i in range(nL):
        supp = np.flatnonzero(np.abs(coords[i]) > tol)
        for a in supp[1:]:
            ra, rb = find(int(supp[0])), find(int(a))
            if ra != rb:
                parent[ra] = rb
    roots = {}
    comp_of_basis = []
    for j in range(len(basis)):
        r = find(j)
        roots.setdefault(r, len(roots))
        comp_of_basis.append(roots[r])
    ncomp = len(roots)
    comps = [[] for _ in range(ncomp)]
    for i in range(nL):
        supp = np.flatnonzero(np.abs(coords[i]) > tol)
        comps[comp_of_basis[int(supp[0])]].append(i)
    carries = []
    v_parts = []
    for c in range(ncomp):
        js = [j for j in range(len(basis)) if comp_of_basis[j] == c]
        part = cv[js] @ Lb[js]
        v_parts.append(part)
        carries.append(bool(np.linalg.norm(part) > 1e-7))
    return {"comps": comps, "carries": carries, "s": int(sum(carries)),
            "v_in_span": bool(v_in), "v_parts": v_parts, "rank": len(basis),
            "basis": basis}


def closure(L, subset, tol=1e-8):
    """Letters of L in the span of the given subset (as a sorted tuple)."""
    B = orth_basis(L[list(subset)])
    r = residual_norms(L, B)
    nrm = np.linalg.norm(L, axis=1)
    return tuple(int(i) for i in np.flatnonzero(r <= tol * nrm))


def hyperplanes(L, rank, budget=20000, tol=1e-8):
    """All flats of rank `rank - 1` of the letter matroid (as letter index
    tuples), built by closing lower flats; returns (list, exact) where exact
    is False when more than `budget` closures would be needed (the list is
    then whatever level was completed and should not be used)."""
    nL = L.shape[0]
    level = {closure(L, (i,), tol) for i in range(nL)}
    calls = nL
    for r in range(2, rank):
        nxt = set()
        for F in level:
            inF = set(F)
            seen_ext = set()
            for i in range(nL):
                if i in inF or i in seen_ext:
                    continue
                G = closure(L, F + (i,), tol)
                calls += 1
                seen_ext.update(G)
                nxt.add(G)
                if calls > budget:
                    return sorted(nxt), False
        level = nxt
    return sorted(level), True


def random_avoiding_hyperplanes(L, v, samples=1500, seed=5, tol=1e-8):
    """Maximal letter flats not containing v, grown greedily in random
    orders. A maximal v-avoiding flat is a hyperplane avoiding v (if its rank
    were smaller some letter could still be added with v kept out, by the
    quotient argument in `cover_number`)."""
    rng = np.random.default_rng(seed)
    nL = L.shape[0]
    nrm = np.linalg.norm(L, axis=1)
    out = set()
    for _ in range(samples):
        order = rng.permutation(nL)
        B = np.zeros((0, L.shape[1]), dtype=complex)
        members = []
        for i in order:
            x = L[i]
            r = x - (x @ B.conj().T) @ B if B.shape[0] else x
            nr = np.linalg.norm(r)
            if nr <= tol * nrm[i]:
                continue
            B2 = np.vstack([B, r / nr])
            if in_span(v, B2, 1e-7):
                continue
            B = B2
            members.append(int(i))
        out.add(tuple(int(j) for j in np.flatnonzero(residual_norms(L, B) <= tol * nrm)))
    return sorted(out)


def set_cover(sets, universe, time_limit=60.0):
    """Minimum number of the given sets covering `universe`, by MILP.
    Returns (size, chosen indices, proven)."""
    from scipy.optimize import LinearConstraint, Bounds, milp
    from scipy.sparse import lil_matrix
    universe = sorted(universe)
    uidx = {u: i for i, u in enumerate(universe)}
    nS = len(sets)
    A = lil_matrix((len(universe), nS))
    for j, S in enumerate(sets):
        for u in S:
            if u in uidx:
                A[uidx[u], j] = 1
    A = A.tocsr()
    if (np.asarray(A.sum(axis=1)).ravel() == 0).any():
        return None, [], True
    res = milp(c=np.ones(nS), constraints=LinearConstraint(A, lb=1, ub=np.inf),
               integrality=np.ones(nS), bounds=Bounds(0, 1),
               options={"time_limit": time_limit, "disp": False})
    if res.x is None:
        return None, [], False
    chosen = [j for j in range(nS) if res.x[j] > 0.5]
    proven = res.status == 0
    return len(chosen), chosen, proven


def cover_number(L, v, tol=1e-8, budget=20000, samples=1500):
    """Minimum number t of hyperplanes of span(L), none containing v, that
    cover the letters. Only hyperplanes spanned by letters are needed: a
    hyperplane H avoiding v has letter set S with v not in span(S), and in
    the quotient by span(S) the letters span and v is nonzero, so a basis of
    letter images with the coordinate of v's nonzero entry dropped spans a
    letter hyperplane containing S and avoiding v. The exact value comes
    from an exhaustive flat enumeration when it fits in `budget` closures;
    otherwise `samples` random maximal v-avoiding flats give a cover, hence
    an upper bound on t, which still yields a valid (weaker) floor.
    Returns dict(t, exact, hyperplanes, cover, method)."""
    L = np.atleast_2d(np.asarray(L, dtype=complex))
    nL = L.shape[0]
    basis, B = greedy_basis(L, tol)
    rank = len(basis)
    nrm = np.linalg.norm(L, axis=1)
    par = np.flatnonzero(residual_norms(L, orth_basis(v[None, :])) <= tol * nrm)
    if par.size:
        return {"t": None, "exact": True, "note": "a letter is parallel to v", "cover": [],
                "method": "parallel"}
    if rank == 1:
        return {"t": None, "exact": True, "note": "rank 1", "cover": [], "method": "rank1"}
    hps, exact = hyperplanes(L, rank, budget, tol)
    if exact:
        good = [H for H in hps if not in_span(v, orth_basis(L[list(H)]), 1e-7)]
        method = "exact"
    else:
        good = random_avoiding_hyperplanes(L, v, samples, tol=tol)
        method = "sampled"
    t, chosen, proven = set_cover(good, range(nL))
    return {"t": t, "exact": bool(exact and proven), "hyperplanes": len(good),
            "cover": [good[j] for j in chosen], "method": method}


# ------------------------------------------------------------ word ranks ----


def galois_split_target(n_total):
    return galois_plane(n_total)


def words_matrix(L, k):
    """Sparse matrix (2^{nk} x |L|^k) of the k-letter products (columns), and
    the index tuples."""
    from scipy.sparse import csc_matrix, kron
    L = np.atleast_2d(np.asarray(L, dtype=complex))
    S = csc_matrix(L.T)
    M = S
    for _ in range(k - 1):
        M = kron(M, S, format="csc")
    idx = list(itertools.product(range(L.shape[0]), repeat=k))
    return M, idx


def word_rank_milp(M, E, O, bigM=16.0, time_limit=600.0, verbose=False, rel_gap=0.0):
    """Smallest number of columns of M whose span contains E + w O, with the
    Galois split: E = M a, O = M b over Q(i) with shared support z.
    Returns dict(rank, lower, proven, support, a, b, status)."""
    from scipy.optimize import LinearConstraint, Bounds, milp
    from scipy.sparse import csc_matrix, hstack, vstack, identity, csr_matrix
    nrow, nW = M.shape
    Mr = csr_matrix(M.real)
    Mi = csr_matrix(M.imag)
    Z = csr_matrix((nrow, nW))
    # variable order: a_re, a_im, b_re, b_im (each nW), z (nW)
    Aeq = vstack([
        hstack([Mr, -Mi, Z, Z, Z]),      # Re E
        hstack([Mi, Mr, Z, Z, Z]),       # Im E
        hstack([Z, Z, Mr, -Mi, Z]),      # Re O
        hstack([Z, Z, Mi, Mr, Z]),       # Im O
    ], format="csr")
    beq = np.concatenate([E.real, E.imag, O.real, O.imag])
    I = identity(nW, format="csr")
    Zi = csr_matrix((nW, nW))
    rows = []
    for pos in range(4):
        blocks = [Zi] * 4
        blocks[pos] = I
        rows.append(hstack(blocks + [-bigM * I]))
        blocks = [Zi] * 4
        blocks[pos] = -I
        rows.append(hstack(blocks + [-bigM * I]))
    Aineq = vstack(rows, format="csr")
    c = np.concatenate([np.zeros(4 * nW), np.ones(nW)])
    lb = np.concatenate([-bigM * np.ones(4 * nW), np.zeros(nW)])
    ub = np.concatenate([bigM * np.ones(4 * nW), np.ones(nW)])
    integrality = np.concatenate([np.zeros(4 * nW), np.ones(nW)])
    cons = [LinearConstraint(Aeq, beq, beq), LinearConstraint(Aineq, -np.inf, 0)]
    res = milp(c=c, constraints=cons, integrality=integrality, bounds=Bounds(lb, ub),
               options={"time_limit": time_limit, "disp": verbose, "mip_rel_gap": rel_gap})
    out = {"status": int(res.status), "message": res.message}
    if res.x is None:
        out.update({"rank": None, "lower": getattr(res, "mip_dual_bound", None), "proven": False})
        return out
    x = res.x
    z = x[4 * nW:]
    supp = [int(j) for j in np.flatnonzero(z > 0.5)]
    a = x[:nW] + 1j * x[nW:2 * nW]
    b = x[2 * nW:3 * nW] + 1j * x[3 * nW:4 * nW]
    # Re-solve the coefficients on the support by least squares for cleanliness.
    Ms = M[:, supp].toarray()
    a_s = np.linalg.lstsq(Ms, E, rcond=None)[0]
    b_s = np.linalg.lstsq(Ms, O, rcond=None)[0]
    resid = max(np.linalg.norm(Ms @ a_s - E), np.linalg.norm(Ms @ b_s - O))
    lower = getattr(res, "mip_dual_bound", None)
    proven = res.status == 0 and resid < 1e-6
    out.update({"rank": len(supp), "lower": lower, "proven": bool(proven), "support": supp,
                "a": a_s, "b": b_s, "resid": float(resid)})
    return out


def R1(L, m, **kw):
    """Stabilizer rank of |T>^m within the letters (rows of L)."""
    from scipy.sparse import csc_matrix
    E, O = galois_plane(m)
    M = csc_matrix(np.atleast_2d(np.asarray(L, dtype=complex)).T)
    return word_rank_milp(M, E, O, **kw)


def Rk(L, m, k, **kw):
    """Word rank of |T>^{mk} over k-letter products."""
    E, O = galois_plane(m * k)
    M, idx = words_matrix(L, k)
    out = word_rank_milp(M, E, O, **kw)
    if out.get("support") is not None:
        out["words"] = [idx[j] for j in out["support"]]
    return out


# ------------------------------------------------------------- symmetry ----


def kron_all(mats):
    out = np.array([[1.0 + 0j]])
    for M in mats:
        out = np.kron(out, M)
    return out


def qubit_perm_matrix(perm, m):
    """Unitary permuting the qubits: qubit q of the input goes to position perm[q]."""
    dim = 1 << m
    P = np.zeros((dim, dim))
    for src in range(dim):
        bits = [(src >> (m - 1 - q)) & 1 for q in range(m)]
        dst_bits = [0] * m
        for q in range(m):
            dst_bits[perm[q]] = bits[q]
        dst = sum(b << (m - 1 - q) for q, b in enumerate(dst_bits))
        P[dst, src] = 1
    return P


def pi_symmetry_group(m):
    """The symmetry group of the Galois plane used for the m=4 enumeration:
    qubit permutations, K = S X on any subset of qubits, and the antiunitary
    X^(x)m followed by complex conjugation. Returns list of (U, antiunitary)."""
    K = np.array([[0, 1], [1j, 0]])
    X = np.array([[0, 1], [1, 0]])
    I2 = np.eye(2)
    out = []
    for perm in itertools.permutations(range(m)):
        P = qubit_perm_matrix(perm, m)
        for sub in itertools.product((0, 1), repeat=m):
            Ks = kron_all([K if s else I2 for s in sub])
            for anti in (0, 1):
                U = P @ Ks @ (kron_all([X] * m) if anti else np.eye(1 << m))
                out.append((U, bool(anti)))
    return out


def vec_codes(X):
    """Phase-free integer code of every row of X (entries in {0, +-1, +-i}
    times a row scalar): base-5 digits over the positions, vectorised."""
    X = np.atleast_2d(np.asarray(X, dtype=complex))
    N, d = X.shape
    nz = np.abs(X) > 1e-9
    first = nz.argmax(axis=1)
    piv = X[np.arange(N), first]
    W = X / piv[:, None]
    re = np.rint(W.real).astype(np.int64)
    im = np.rint(W.imag).astype(np.int64)
    if (np.abs(W.real - re).max() > 1e-6) or (np.abs(W.imag - im).max() > 1e-6):
        raise ValueError("a row is not a {0, +-1, +-i} pattern up to phase")
    # symbol: 0 -> 0, 1 -> 1, -1 -> 2, i -> 3, -i -> 4
    sym = np.where(re == 1, 1, 0) + np.where(re == -1, 2, 0) + np.where(im == 1, 3, 0) + np.where(im == -1, 4, 0)
    if d > 27:
        raise ValueError("code overflow: too many positions for an int64 base-5 code")
    pw = (5 ** np.arange(d)).astype(np.int64)
    return sym @ pw


def group_permutations(group, D, index=None):
    """Permutations of the dictionary rows induced by each group element."""
    X = decode(D)
    codes = vec_codes(X)
    order = np.argsort(codes)
    sc = codes[order]
    if len(np.unique(sc)) != len(sc):
        raise AssertionError("dictionary codes are not distinct")
    perms = []
    for U, anti in group:
        Y = (X.conj() if anti else X) @ U.T
        cy = vec_codes(Y)
        pos = np.searchsorted(sc, cy)
        if (pos >= len(sc)).any() or (sc[np.minimum(pos, len(sc) - 1)] != cy).any():
            raise AssertionError("a proposed symmetry does not map the dictionary to itself")
        pm = order[pos]
        if len(np.unique(pm)) != len(pm):
            raise AssertionError("a proposed symmetry is not a permutation of the dictionary")
        perms.append(pm)
    return np.array(perms)


def check_symmetry(group, v, B_pi):
    """Every element must fix v up to phase or map it into the Galois plane,
    and must map the plane to itself."""
    for U, anti in group:
        w = U @ (v.conj() if anti else v)
        if not in_span(w, B_pi, 1e-7):
            raise AssertionError("a proposed symmetry moves the target out of the Galois plane")
        for row in B_pi:
            if not in_span(U @ (row.conj() if anti else row), B_pi, 1e-7):
                raise AssertionError("a proposed symmetry does not preserve the Galois plane")


def canonical_set(perms, S):
    """Lexicographically least image of the sorted index set S under the perms."""
    S = np.asarray(sorted(S), dtype=np.int64)
    imgs = np.sort(perms[:, S], axis=1)
    order = np.lexsort(imgs.T[::-1])
    return tuple(int(x) for x in imgs[order[0]])


# ---------------------------------------------------------------- stats ----


def dictionary_stats(L, m, with_R2=True, r2_cap=300, time_limit=600.0, verbose=False):
    """s, per-component cover numbers, R_1, R_2 and the floors for letters L
    (rows, unnormalized) and the target |T>^m."""
    L = np.atleast_2d(np.asarray(L, dtype=complex))
    v = target_T(m)
    comp = components(L, v)
    st = {"nL": int(L.shape[0]), "rank": comp["rank"], "s": comp["s"],
          "v_in_span": comp["v_in_span"], "ncomp": len(comp["comps"]),
          "comp_sizes": [len(c) for c in comp["comps"]], "carries": comp["carries"]}
    if not comp["v_in_span"]:
        st["note"] = "target not in span(L)"
        return st
    ts = []
    factors = []
    exact_all = True
    methods = []
    for c, carries, part in zip(comp["comps"], comp["carries"], comp["v_parts"]):
        if not carries:
            ts.append(None)
            methods.append(None)
            continue
        cv = cover_number(L[c], part)
        ts.append(cv["t"])
        methods.append(cv["method"])
        exact_all &= cv["exact"]
        if cv["t"] is None:
            factors.append(1.0)
        else:
            factors.append(cv["t"] / (cv["t"] - 1))
    st["t_per_component"] = ts
    st["t_methods"] = methods
    st["t_exact"] = exact_all
    if comp["s"] == 1:
        # one carrying component: the whole-space cover is that component's
        st["t"] = ts[comp["carries"].index(True)]
        st["t_whole_exact"] = exact_all
    else:
        # at least two carrying components: the sum of all but one component
        # is a hyperplane-contained subspace avoiding v, so two of those cover
        # everything and t = 2 (the per-component numbers carry the floor)
        st["t"] = 2
        st["t_whole_exact"] = True
    st["F1"] = float(np.log2(st["s"]) / m)
    st["F2"] = float(np.log2(st["t"] / (st["t"] - 1)) / m) if st["t"] else 0.0
    st["F12"] = float(np.log2(sum(factors)) / m) if factors else 0.0
    r1 = R1(L, m, time_limit=time_limit)
    st["R1"] = r1["rank"]
    st["R1_proven"] = r1["proven"]
    st["R1_support"] = r1.get("support")
    if with_R2 and L.shape[0] <= r2_cap:
        r2 = Rk(L, m, 2, time_limit=time_limit, verbose=verbose)
        st["R2"] = r2["rank"]
        st["R2_lower"] = r2["lower"]
        st["R2_proven"] = r2["proven"]
        st["R2_words"] = r2.get("words")
        st["R2_a"] = r2.get("a")
        st["R2_b"] = r2.get("b")
        if r2["rank"]:
            st["g2"] = float(np.log2(r2["rank"]) / (2 * m))
    return st
