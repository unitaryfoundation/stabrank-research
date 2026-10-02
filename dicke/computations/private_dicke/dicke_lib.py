"""Exact stabilizer-rank tools for Dicke states, on top of the repository's
exclusion and slice-and-lift machinery (verify_challenge/rank_exclusion.py,
verify_challenge/slice_lift.py).

Conventions. Qubit 0 is the most significant bit of the basis index, as in
the rest of the repository. D(n, k) is the normalised indicator of the
n-bit strings of Hamming weight k.

Symmetries used to cut pivot loops. Every generator is checked at runtime to
fix the target up to a phase and to permute the dictionary. For D(n, k):
the qubit permutations; S^{(x) n}, which is diag(i^{|x|}); the product of
all CZ gates, which is diag((-1)^{C(|x|, 2)}); complex conjugation (the
target is real). For k = 1 every single CZ_{ij} fixes W_n, since no
weight-one string has two ones. For k = n/2, X^{(x) n} swaps weights k and
n - k and so fixes D(n, n/2).

Slice-and-lift for a non-product target. Write the n-qubit target as
|0> a + |1> b with a, b (n-1)-qubit states, and suppose chi(a) = r (a is the
"base" slice; the roles of a and b can be swapped). A rank-r decomposition
sum_i c_i s_i of the target restricts on the base slice to a decomposition
of a with r terms, all nonzero (else chi(a) < r), and on the other slice
each term restricts to either 0 or mu_i Q_i u_i with Q_i a Pauli and mu_i a
fourth root of unity, because the support of a stabilizer state is an
affine flat and its phases form a Z_4-valued quadratic form with even cross
terms, so two parallel sub-flats carry amplitudes related by a Pauli up to
a fourth root. Conversely |0> u + |1> mu Q u and |0> u are stabilizer
states. So every rank-r decomposition of the target is a lift of a minimal
rank-r decomposition of a, and the lift condition is the single matching
    sum_i c_i mu_i Q_i u_i = b   with mu_i in {0, 1, i, -1, -i}.
Enumerating one decomposition of a per orbit of a slice-preserving symmetry
group suffices, since the group carries lifts to lifts.
"""

from __future__ import annotations

import itertools
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "verify_challenge"))

from rank_exclusion import dictionary, rank2_search, _parallel_groups, PROJ_DIM  # noqa: E402
from slice_lift import (decompositions_with_pivot, pauli_images_qubit, _sum_table,  # noqa: E402
                        _match_sums, _decode, stabilizer_orbit_labels, TOL)
from to_witness import term_from_vector, NotStabilizer  # noqa: E402

FOURTH = np.array([1, 1j, -1, -1j])
CACHE = os.environ.get("DICKE_CACHE", os.path.join(HERE, "data"))


# ------------------------------------------------------------- targets ------

def weights(n):
    x = np.arange(1 << n)
    return np.array([bin(v).count("1") for v in x])


def dicke(n, k):
    """Normalised D(n, k)."""
    v = (weights(n) == k).astype(complex)
    return v / np.linalg.norm(v)


def dicke_int(n, k):
    """Unnormalised integer indicator of weight k, as an int array."""
    return (weights(n) == k).astype(int)


# ------------------------------------------------------------ dictionary ----

def load_dictionary(n):
    """dictionary(2, n), cached as int8 (re, im) of the phase-canonical
    columns under CACHE, rebuilt from the Clifford closure when absent."""
    path = os.path.join(CACHE, f"dict_qubit_{n}.npz")
    if os.path.exists(path):
        z = np.load(path)
        C = z["re"].astype(np.float64) + 1j * z["im"].astype(np.float64)
        D = np.ascontiguousarray(C.T)
        return D / np.linalg.norm(D, axis=0)
    t = time.time()
    D = dictionary(2, n)
    C = canon(D)
    os.makedirs(CACHE, exist_ok=True)
    np.savez_compressed(path, re=np.rint(C.real).astype(np.int8).T,
                        im=np.rint(C.imag).astype(np.int8).T)
    print(f"built {D.shape[1]} states on {n} qubits in {time.time() - t:.0f}s, cached", flush=True)
    return D


def canon(D):
    """Columns rescaled so the first nonzero entry is 1; entries then lie in
    {0, 1, -1, i, -i} exactly (up to rounding) for stabilizer states."""
    nz = np.abs(D) > 1e-9
    first = np.argmax(nz, axis=0)
    ref = D[first, np.arange(D.shape[1])]
    return D / ref[None, :]


def codes(D):
    """One bytes key per column, constant on a projective point."""
    C = canon(D)
    code = (np.rint(C.real).astype(np.int8) + 1) + 3 * (np.rint(C.imag).astype(np.int8) + 1)
    code = np.ascontiguousarray(code.T.astype(np.uint8))
    return [row.tobytes() for row in code]


def index_of(D):
    keys = codes(D)
    idx = {k: i for i, k in enumerate(keys)}
    if len(idx) != D.shape[1]:
        raise AssertionError("dictionary states are not distinct up to phase")
    return idx


# ------------------------------------------------------------- symmetry -----

def perm_matrix(perm, n):
    """Unitary permuting the qubits: qubit j of the output is qubit perm[j] of
    the input, as a 2^n x 2^n 0/1 matrix."""
    dim = 1 << n
    src = np.arange(dim)
    bits = [(src >> (n - 1 - j)) & 1 for j in range(n)]
    dst = np.zeros(dim, dtype=np.int64)
    for j in range(n):
        dst |= bits[perm[j]] << (n - 1 - j)
    M = np.zeros((dim, dim))
    M[dst, src] = 1
    return M


def diag_gen(phases):
    return np.diag(phases.astype(complex))


def dicke_generators(n, k):
    """(matrix, is_antiunitary) pairs generating a symmetry group of D(n, k)."""
    w = weights(n)
    gens = []
    if n >= 2:
        gens.append((perm_matrix((1, 0) + tuple(range(2, n)), n), False))
        gens.append((perm_matrix(tuple(range(1, n)) + (0,), n), False))
    gens.append((diag_gen(1j ** w), False))                          # S^{(x) n}
    gens.append((diag_gen((-1.0) ** (w * (w - 1) // 2)), False))      # all CZ
    if k in (1, n - 1) and n >= 2:
        x = np.arange(1 << n)
        b0 = (x >> (n - 1)) & 1
        b1 = (x >> (n - 2)) & 1
        gens.append((diag_gen((-1.0) ** (b0 * b1)), False))           # CZ_{01}
    if 2 * k == n:
        gens.append((perm_matrix(tuple(range(n)), n)[:, ::-1], False))  # X^{(x) n}
    gens.append((np.eye(1 << n), True))                              # conjugation
    return gens


def symmetry_perms(psi, D, gens, index=None):
    """Permutations of the dictionary induced by the generators, each checked
    to fix psi up to phase and to map the dictionary to itself."""
    index = index or index_of(D)
    N = D.shape[1]
    perms = []
    for g, anti in gens:
        target = g @ (psi.conj() if anti else psi)
        if abs(abs(np.vdot(psi, target)) - 1) > 1e-9:
            raise AssertionError("a proposed symmetry does not fix the target up to phase")
        img = g @ (D.conj() if anti else D)
        keys = codes(img)
        try:
            pm = np.array([index[kk] for kk in keys], dtype=np.int64)
        except KeyError:
            raise AssertionError("a proposed symmetry does not map the dictionary to itself")
        if len(np.unique(pm)) != N:
            raise AssertionError("a proposed symmetry is not a permutation of the dictionary")
        perms.append(pm)
    return perms


def orbit_roots(perms, N):
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    ident = np.arange(N)
    rows = np.concatenate([ident] * len(perms))
    cols = np.concatenate(perms)
    graph = coo_matrix((np.ones(len(rows), dtype=np.int8), (rows, cols)), shape=(N, N))
    _, labels = connected_components(graph, directed=False)
    # representative of each component: its least member
    order = np.argsort(labels, kind="stable")
    lab_sorted = labels[order]
    first = np.concatenate(([True], lab_sorted[1:] != lab_sorted[:-1]))
    reps_by_label = order[first]
    roots = reps_by_label[labels]
    return roots, np.sort(reps_by_label)


def orbit_reps(psi, D, gens, antiunitary=True):
    """One dictionary index per orbit under the group generated by gens
    (antiunitary generators dropped when antiunitary=False), with the
    roots array and the permutations."""
    index = index_of(D)
    use = [(g, a) for g, a in gens if antiunitary or not a]
    perms = symmetry_perms(psi, D, use, index)
    roots, reps = orbit_roots(perms, D.shape[1])
    return reps, {"roots": roots, "perms": perms, "orbits": len(reps)}


# -------------------------------------------------------- decompositions ----

def fit(D_or_cols, psi):
    A = D_or_cols
    x, *_ = np.linalg.lstsq(A, psi, rcond=None)
    return x, float(np.linalg.norm(A @ x - psi))


def all_decompositions_psi(psi, D, rank, gens, verbose=True, label=""):
    """Every rank-`rank` decomposition of psi up to the group generated by
    `gens` (one member of each orbit, and possibly more), as index tuples.
    Rank 2 is the complete pair list from rank2_search (no symmetry needed);
    ranks 3 and 4 use one pivot per orbit, as in slice_lift.all_decompositions."""
    t0 = time.time()
    if rank == 2:
        pairs, worst = rank2_search(psi, D)
        if pairs == "RANK1":
            return "RANK1", None
        out = sorted(set(tuple(sorted(p)) for p in pairs))
        if verbose:
            print(f"{label}: rank 2: {len(out)} pairs (complete list), closest non-parallel "
                  f"approach {worst:.4f}, {time.time() - t0:.1f}s", flush=True)
        return out, None
    reps, info = orbit_reps(psi, D, gens, antiunitary=True)
    if verbose:
        print(f"{label}: {D.shape[1]} states, {info['orbits']} pivot orbits", flush=True)
    roots = info["roots"]
    out = set()
    for m, i in enumerate(reps):
        t = time.time()
        partners = members = None
        note = ""
        if rank == 4:
            orbit_size = int(np.count_nonzero(roots == i))
            labels, _ = stabilizer_orbit_labels(info["perms"], int(i), stabilizer_order=None)
            cand = np.flatnonzero(roots >= i)
            _, first = np.unique(labels[cand], return_index=True)
            partners = cand[first]
            members = cand
            note = f", {len(partners)} partners of {len(cand)}"
        decs = decompositions_with_pivot(psi, D, int(i), rank, partners=partners, members=members)
        out.update(decs)
        if verbose and (len(reps) <= 40 or m % max(1, len(reps) // 20) == 0):
            print(f"  pivot {m + 1}/{len(reps)} (state {i}): {len(decs)} decompositions{note}, "
                  f"{time.time() - t:.1f}s", flush=True)
    if verbose:
        print(f"{label}: rank {rank}: {len(out)} decompositions from {len(reps)} pivots, "
              f"{time.time() - t0:.0f}s", flush=True)
    return sorted(out), reps


def rank3_excluded(psi, D, gens, label="", verbose=True):
    """True when no rank-3 (or rank-2) decomposition exists, by the pivot
    search over one representative per symmetry orbit."""
    decs, _ = all_decompositions_psi(psi, D, 3, gens, verbose=verbose, label=label)
    return len(decs) == 0


# ------------------------------------------------------------------ lifts ----

def lift_options(u, d, m):
    """Rows d * mu * Q u over Pauli classes Q mod Stab(u) and mu in the fourth
    roots, plus one zero row (the term |base> (x) u with nothing on the other
    slice). Returns (rows, images) with images[c] the class-c Pauli image."""
    imgs = pauli_images_qubit(u, m)
    rows = [np.zeros(len(u), dtype=complex)]
    rows += [d * mu * qu for qu in imgs for mu in FOURTH]
    return np.array(rows), imgs


def decode_option(c, imgs):
    """The other-slice vector (without the coefficient) for option index c."""
    if c == 0:
        return np.zeros(imgs[0].shape[0], dtype=complex)
    c -= 1
    return FOURTH[c % 4] * imgs[c // 4]


def lifts_to(base_states, base_coeffs, other, m, base_slice, tol=TOL):
    """All lifts of the minimal decomposition sum_i d_i u_i (of the base
    slice) to decompositions of |base_slice> (x) base + |1 - base_slice> (x)
    other. Returns (list of term lists on m + 1 qubits, (matches, gap))."""
    r = len(base_states)
    opts, imgs = zip(*[lift_options(u, d, m) for u, d in zip(base_states, base_coeffs)])
    sizes = [len(o) for o in opts]
    half = max(1, r // 2)
    L = _sum_table(list(opts[:half]))
    R = _sum_table(list(opts[half:])) if r > half else np.zeros((1, len(other)), dtype=complex)
    matches, gap = _match_sums(L, R, other, tol)
    found = []
    for l, rr in matches:
        combo = _decode(l, sizes[:half]) + (_decode(rr, sizes[half:]) if r > half else [])
        terms = []
        for i, c in enumerate(combo):
            v = decode_option(c, imgs[i])
            terms.append(np.concatenate((base_states[i], v)) if base_slice == 0
                         else np.concatenate((v, base_states[i])))
        found.append(terms)
    return found, (len(matches), gap)


def lifts_to_targets(base_states, base_coeffs, others, m, base_slice, tol=TOL):
    """`lifts_to` for a list of other-slice targets sharing the same base
    decomposition; the option tables are built once. Returns a list (one
    entry per target) of (term lists, gap)."""
    r = len(base_states)
    opts, imgs = zip(*[lift_options(u, d, m) for u, d in zip(base_states, base_coeffs)])
    sizes = [len(o) for o in opts]
    half = max(1, r // 2)
    L = _sum_table(list(opts[:half]))
    R = _sum_table(list(opts[half:])) if r > half else np.zeros((1, len(others[0])), dtype=complex)
    out = []
    for other in others:
        matches, gap = _match_sums(L, R, other, tol)
        found = []
        for l, rr in matches:
            combo = _decode(l, sizes[:half]) + (_decode(rr, sizes[half:]) if r > half else [])
            terms = []
            for i, c in enumerate(combo):
                v = decode_option(c, imgs[i])
                terms.append(np.concatenate((base_states[i], v)) if base_slice == 0
                             else np.concatenate((v, base_states[i])))
            found.append(terms)
        out.append((found, gap))
    return out


def term_key(v):
    j = np.flatnonzero(np.abs(v) > 1e-9)[0]
    w = v / v[j]
    return (np.rint(w.real).astype(np.int8).tobytes() + np.rint(w.imag).astype(np.int8).tobytes())


def dec_key(terms):
    return tuple(sorted(term_key(t) for t in terms))


def lift_all_to(decs, target_full, base, other, m, base_slice, verbose=True, label=""):
    """Lift every decomposition (list of base-slice term vectors) and confirm
    each lift against the full target; deduplicate by term set."""
    t0 = time.time()
    seen = {}
    gap = float("inf")
    for terms in decs:
        A = np.column_stack(terms)
        d, res = fit(A, base)
        if res > 1e-9:
            raise AssertionError("a listed decomposition does not reproduce the base slice")
        L, (_, g) = lifts_to(terms, d, other, m, base_slice)
        gap = min(gap, g)
        for lifted in L:
            _, res = fit(np.column_stack(lifted), target_full)
            if res > 1e-8:
                raise AssertionError(f"a lift failed its confirmation, residual {res:.2e}")
            for v in lifted:
                term_from_vector(v, 2, m + 1)          # raises if not a stabilizer state
            seen.setdefault(dec_key(lifted), lifted)
    out = list(seen.values())
    if verbose:
        print(f"{label}: {len(decs)} decompositions -> {len(out)} distinct lifts"
              + (f"; every rejected assignment misses by at least {gap:.2e}" if gap < float('inf') else "")
              + f", {time.time() - t0:.1f}s", flush=True)
    return out, gap


# --------------------------------------------------------------- structure ---

def describe_term(v, n):
    """(k, real, css, symmetric) for a stabilizer vector."""
    t = term_from_vector(v, 2, n)
    v = v / np.linalg.norm(v)
    real = all(e % 2 == 0 for e in t["l"])
    css = real and all(t["Q"][i][j] == 0 for i in range(t["k"]) for j in range(t["k"]))
    sym = True
    for perm in [(1, 0) + tuple(range(2, n)), tuple(range(1, n)) + (0,)]:
        w = perm_matrix(perm, n) @ v
        if abs(abs(np.vdot(v, w)) - 1) > 1e-9:
            sym = False
    return t, real, css, sym


def describe_decomposition(terms, psi, n):
    A = np.column_stack(terms)
    c, res = fit(A, psi)
    info = [describe_term(v, n) for v in terms]
    keys = set(term_key(v) for v in terms)
    setsym = True
    for perm in [(1, 0) + tuple(range(2, n)), tuple(range(1, n)) + (0,)]:
        P = perm_matrix(perm, n)
        if set(term_key(P @ v) for v in terms) != keys:
            setsym = False
    return {"coeffs": c, "residual": res, "supports": [1 << t["k"] for t, *_ in info],
            "real": all(r for _, r, _, _ in info), "css": all(s for _, _, s, _ in info),
            "term_symmetric": all(s for _, _, _, s in info), "set_symmetric": setsym,
            "terms": [t for t, *_ in info]}


# ------------------------------------------------------------ exact check ----

def exact_verify(terms_param, n, k):
    """Exact rational/cyclotomic check that the parametrised terms span
    D(n, k); returns the exact coefficients (sympy) or None."""
    import sympy as sp
    from stabrank_verify import stabilizer_vector
    cols = [stabilizer_vector(t, 2, n) for t in terms_param]
    A = sp.Matrix.hstack(*cols)
    target = sp.Matrix(dicke_int(n, k).tolist()) / sp.sqrt(math.comb(n, k))
    try:
        sol = A.solve_least_squares(target)
    except Exception:
        sol, params = A.gauss_jordan_solve(target)
        sol = sol.subs({p: 0 for p in params})
    if sp.simplify(A * sol - target) != sp.zeros(1 << n, 1):
        return None
    return [sp.nsimplify(sp.simplify(s)) for s in sol]
