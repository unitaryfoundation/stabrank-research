"""Exact certificates for the Dicke lower bounds and decomposition lists.

The scripts step_b2, step_b3, step_c, and step_h decide the exclusions in
floating point with a margin. This module re-decides every one of them in
exact arithmetic over the Gaussian integers Z[i], so that the lower bounds
of the paper rest on integer computations only:

* the dictionary of n-qubit stabilizer states is loaded as Gaussian-integer
  vectors (entries in {0, 1, -1, i, -i} after dividing by the first nonzero
  entry), its size is compared with 2^n prod_{j <= n} (2^j + 1), its columns
  are checked to be pairwise distinct up to phase, and every column is
  checked to be a stabilizer state by recovering its (k, x0, W, Q, l)
  parametrization exactly (to_witness.term_from_vector);
* a rank-2 search for a 0/1 target t reduces every state modulo t by the
  exact Z[i]-linear map that subtracts the entry at a fixed support point of
  t, brings every nonzero residue to a canonical projective representative
  (multiply by the conjugate of the first nonzero entry, divide by the gcd
  of all real and imaginary parts), and collects equal representatives:
  t lies in the span of two distinct states exactly when their residues
  are parallel, so the list of pairs is exact and complete;
* a rank-3 search with a pivot s_i reduces every state modulo span(t, s_i)
  by an exact Z[i]-linear map (Cramer's rule with the 2 x 2 minor at two
  coordinates), canonicalizes, and collects parallel residues; each pair
  found is then re-decided by an exact linear solve over Q(i), which
  separates a spanning triple from a dependent one;
* a lift matches sum_j p_j mu_j P_j u_j = q b over the finite option set
  (zero, or a Pauli image times a fourth root of unity, for each term) by
  hashing the exact integer vectors with two integer linear functionals and
  re-checking every hash match entrywise, so the list of solutions is exact.

Hashes of integer vectors are a superset device only: every equality that
matters is re-decided on the integer vectors themselves.

Usage (from the repository root, one stage at a time):

    uv run --extra challenge --extra test python research/private_dicke/exact_certify.py STAGE

with STAGE one of dict4, dict5, rank2, orbits, rank3 [a b], dchain, wchain,
sym, witnesses, extras, all. Results accumulate in results/exact_certificate.json.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import math
import os
import sys
import time
from fractions import Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "verify_challenge"))

from qubit_states import all_states, count as stab_count  # noqa: E402
from to_witness import term_from_vector, NotStabilizer  # noqa: E402

DATA = os.path.join(HERE, "data")
RESULTS = os.path.join(HERE, "results")
OUT = os.path.join(RESULTS, "exact_certificate.json")
FOURTH = np.array([1, 1j, -1, -1j])


# ----------------------------------------------------------------- utilities

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def load_results():
    if os.path.exists(OUT):
        with open(OUT) as f:
            return json.load(f)
    return {}


def save_results(res):
    os.makedirs(RESULTS, exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(res, f, indent=1, sort_keys=True)


def weights(n):
    return np.array([bin(v).count("1") for v in range(1 << n)])


def indicator(n, k):
    return (weights(n) == k).astype(np.int64)


def as_gauss(Z):
    """Round a complex array with Gaussian-integer entries to exact int64
    real and imaginary parts, asserting the rounding error is tiny."""
    re, im = np.rint(Z.real), np.rint(Z.imag)
    if np.abs(Z.real - re).max() > 1e-6 or np.abs(Z.imag - im).max() > 1e-6:
        raise AssertionError("an entry is not a Gaussian integer")
    return re.astype(np.int64), im.astype(np.int64)


def canon_projective(re, im):
    """Canonical projective representative of Gaussian-integer columns.

    Columns are (dim, N) int64 arrays of real and imaginary parts. A nonzero
    column is multiplied by the conjugate of its first nonzero entry (so that
    entry becomes a positive integer) and divided by the gcd of all its real
    and imaginary parts. Two columns are parallel over Q(i) if and only if
    their representatives are equal. Zero columns stay zero."""
    nz = (re != 0) | (im != 0)
    any_nz = nz.any(axis=0)
    first = np.argmax(nz, axis=0)
    cols = np.arange(re.shape[1])
    ar, ai = re[first, cols], im[first, cols]
    # multiply by conj(a) = ar - i ai:  (re + i im)(ar - i ai)
    nre = re * ar[None, :] + im * ai[None, :]
    nim = im * ar[None, :] - re * ai[None, :]
    g = np.gcd.reduce(np.abs(np.concatenate((nre, nim), axis=0)), axis=0)
    g[~any_nz] = 1
    return nre // g[None, :], nim // g[None, :]


class Hasher:
    """Two integer linear functionals on (re, im) columns; exact int64."""

    def __init__(self, dim, seed=12345):
        rng = np.random.default_rng(seed)
        self.A = rng.integers(1, 1 << 40, size=(2, 2 * dim), dtype=np.int64)

    def __call__(self, re, im):
        """Structured array of two int64 hashes per column."""
        dim, N = re.shape
        Ar, Ai = self.A[:, :dim], self.A[:, dim:]
        out = np.empty(N, dtype=[("a", "<i8"), ("b", "<i8")])
        step = 1 << 17
        for s in range(0, N, step):
            H = Ar @ re[:, s:s + step] + Ai @ im[:, s:s + step]
            out["a"][s:s + step] = H[0]
            out["b"][s:s + step] = H[1]
        return out


def lookup(table, order, queries):
    """For each query hash, the positions (in `order`) of the table entries
    equal to it on both fields; `order` sorts `table` by field a."""
    ta = table["a"][order]
    lo = np.searchsorted(ta, queries["a"], side="left")
    hi = np.searchsorted(ta, queries["a"], side="right")
    hits = []
    for qi in np.flatnonzero(hi > lo):
        for pos in range(lo[qi], hi[qi]):
            if table["b"][order[pos]] == queries["b"][qi]:
                hits.append((int(qi), int(order[pos])))
    return hits


def parallel_classes(re, im, hasher):
    """Groups (index arrays, size >= 2) of mutually parallel nonzero columns,
    decided exactly: hash-equal runs are split by entrywise comparison of
    the canonical representatives."""
    cre, cim = canon_projective(re, im)
    nonzero = (cre != 0).any(axis=0) | (cim != 0).any(axis=0)
    idx = np.flatnonzero(nonzero)
    h = hasher(cre[:, idx], cim[:, idx])
    order = np.argsort(h["a"], kind="stable")
    hs = h[order]
    same = hs["a"][1:] == hs["a"][:-1]
    starts = np.concatenate(([0], np.flatnonzero(~same) + 1, [len(hs)]))
    groups = []
    for a, b in zip(starts[:-1], starts[1:]):
        if b - a < 2:
            continue
        members = idx[order[a:b]]
        # exact split of the run into equal canonical vectors
        keys = {}
        for m_ in members:
            key = cre[:, m_].tobytes() + cim[:, m_].tobytes()
            keys.setdefault(key, []).append(int(m_))
        for g in keys.values():
            if len(g) >= 2:
                groups.append(np.array(g))
    return groups, int((~nonzero).sum())


# ------------------------------------------------------- exact Q(i) algebra

class GQ:
    """A Gaussian rational a + b i with Fraction parts."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = Fraction(a), Fraction(b)

    def __add__(self, o):
        return GQ(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        return GQ(self.a - o.a, self.b - o.b)

    def __mul__(self, o):
        return GQ(self.a * o.a - self.b * o.b, self.a * o.b + self.b * o.a)

    def __neg__(self):
        return GQ(-self.a, -self.b)

    def inv(self):
        n = self.a * self.a + self.b * self.b
        return GQ(self.a / n, -self.b / n)

    def __truediv__(self, o):
        return self * o.inv()

    def is_zero(self):
        return self.a == 0 and self.b == 0

    def __eq__(self, o):
        return self.a == o.a and self.b == o.b

    def __repr__(self):
        return f"({self.a}+{self.b}i)"

    def to_complex(self):
        return complex(float(self.a), float(self.b))


def gq_from_complex_int(z):
    return GQ(int(round(z.real)), int(round(z.imag)))


def solve_exact(cols, target):
    """Solve target = sum_j x_j cols[j] over Q(i) by Gaussian elimination.

    cols: list of complex arrays with Gaussian-integer entries; target: an
    integer array. Returns (status, x): status is "unique" with the list of
    GQ coefficients, "inconsistent", or "dependent" (consistent but the
    columns are linearly dependent, or the columns are dependent)."""
    r = len(cols)
    dim = len(target)
    M = [[gq_from_complex_int(cols[j][x]) for j in range(r)]
         + [gq_from_complex_int(complex(target[x]))] for x in range(dim)]
    row = 0
    pivcols = []
    for c in range(r):
        piv = next((i for i in range(row, dim) if not M[i][c].is_zero()), None)
        if piv is None:
            continue
        M[row], M[piv] = M[piv], M[row]
        inv = M[row][c].inv()
        M[row] = [v * inv for v in M[row]]
        for i in range(dim):
            if i != row and not M[i][c].is_zero():
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[row])]
        pivcols.append(c)
        row += 1
    for i in range(row, dim):
        if not M[i][r].is_zero():
            return "inconsistent", None
    if len(pivcols) < r:
        return "dependent", None
    return "unique", [M[i][r] for i in range(r)]


def lcm_denominators(coeffs):
    q = 1
    for c in coeffs:
        q = math.lcm(q, c.a.denominator, c.b.denominator)
    return q


# ------------------------------------------------------------- dictionaries

def load_dictionary(n):
    """(re, im) int64 arrays of shape (2^n, N), exact Gaussian integers, one
    column per stabilizer state up to phase, first nonzero entry 1."""
    path = os.path.join(DATA, f"dict_qubit_{n}.npz")
    if n <= 4 or not os.path.exists(path):
        D = all_states(n)                        # asserts the count itself
        first = np.argmax(np.abs(D) > 1e-9, axis=0)
        D = D / D[first, np.arange(D.shape[1])][None, :]
        re, im = as_gauss(D)
    else:
        z = np.load(path)
        re, im = z["re"].astype(np.int64).T, z["im"].astype(np.int64).T
    return np.ascontiguousarray(re), np.ascontiguousarray(im)


def check_dictionary(n, re, im, workers=4):
    """Count, distinctness up to phase, and stabilizer-ness of every column."""
    N = re.shape[1]
    want = stab_count(n)
    if N != want:
        raise AssertionError(f"{N} states, expected {want}")
    cre, cim = canon_projective(re, im)
    keys = set()
    for j in range(N):
        keys.add(cre[:, j].tobytes() + cim[:, j].tobytes())
    if len(keys) != N:
        raise AssertionError("columns are not distinct up to phase")
    vecs = (re + 1j * im).T
    bad = 0
    if workers > 1 and N > 100000:
        import multiprocessing as mp
        with mp.get_context("fork").Pool(workers, initializer=_nice) as pool:
            for ok in pool.imap_unordered(_is_stab_chunk,
                                          np.array_split(np.arange(N), 64)):
                bad += ok
    else:
        bad = _is_stab_chunk(np.arange(N), vecs, n)
    if bad:
        raise AssertionError(f"{bad} columns are not stabilizer states")
    return {"states": int(N), "formula": int(want), "distinct": True,
            "all_stabilizer": True}


_VECS = None
_N = None


def _nice():
    try:
        os.nice(19)
    except OSError:
        pass


def _is_stab_chunk(idx, vecs=None, n=None):
    vecs = _VECS if vecs is None else vecs
    n = _N if n is None else n
    bad = 0
    for j in idx:
        try:
            term_from_vector(vecs[j], 2, n)
        except NotStabilizer:
            bad += 1
    return bad


def stage_dict(n):
    global _VECS, _N
    t0 = time.perf_counter()
    re, im = load_dictionary(n)
    _VECS, _N = (re + 1j * im).T, n
    info = check_dictionary(n, re, im)
    info["seconds"] = round(time.perf_counter() - t0, 1)
    print(f"dictionary n={n}: {info}", flush=True)
    return info


# ------------------------------------------------------------ rank-2 search

def residue_mod_target(re, im, t):
    """Exact Z[i]-linear map killing span(t) for a 0/1 vector t: subtract
    t_x times the entry at the first support point p0 of t; the coordinate
    p0 itself becomes 0 and is kept (harmless)."""
    p0 = int(np.flatnonzero(t)[0])
    return re - t[:, None] * re[p0][None, :], im - t[:, None] * im[p0][None, :]


def rank2_exact(n, k, re, im, hasher):
    t = indicator(n, k)
    rre, rim = residue_mod_target(re, im, t)
    groups, zeros = parallel_classes(rre, rim, hasher)
    pairs = sorted({(int(g[a]), int(g[b])) for g in groups
                    for a in range(len(g)) for b in range(a + 1, len(g))})
    # belt and braces: every pair re-solved exactly; every pair must be unique
    cols = lambda j: re[:, j] + 1j * im[:, j]   # noqa: E731
    for i, j in pairs:
        status, _ = solve_exact([cols(i), cols(j)], t)
        if status != "unique":
            raise AssertionError(f"pair {(i, j)} does not span D({n},{k}) exactly")
    return pairs, zeros


def stage_rank2():
    res = {}
    for n in (3, 4):
        re, im = load_dictionary(n)
        hasher = Hasher(1 << n)
        for k in range(1, n // 2 + 1):
            t0 = time.perf_counter()
            pairs, zeros = rank2_exact(n, k, re, im, hasher)
            res[f"D{n}_{k}"] = {"pairs": len(pairs), "rank1": zeros,
                                "seconds": round(time.perf_counter() - t0, 2),
                                "list": pairs}
            print(f"D({n},{k}): {len(pairs)} rank-2 pairs, {zeros} parallel states, "
                  f"{res[f'D{n}_{k}']['seconds']} s", flush=True)
    re, im = load_dictionary(5)
    hasher = Hasher(32)
    for k in (1, 2):
        t0 = time.perf_counter()
        pairs, zeros = rank2_exact(5, k, re, im, hasher)
        res[f"D5_{k}"] = {"pairs": len(pairs), "rank1": zeros,
                          "seconds": round(time.perf_counter() - t0, 2), "list": pairs}
        print(f"D(5,{k}): {len(pairs)} rank-2 pairs, {zeros} parallel states, "
              f"{res[f'D5_{k}']['seconds']} s", flush=True)
    return res


# ------------------------------------------------------------------ symmetry

def apply_generator(name, re, im, n):
    """Exact action of a symmetry generator on Gaussian-integer columns."""
    w = weights(n)
    x = np.arange(1 << n)
    if name == "swap01":
        b0, b1 = (x >> (n - 1)) & 1, (x >> (n - 2)) & 1
        y = x ^ ((b0 ^ b1) << (n - 1)) ^ ((b0 ^ b1) << (n - 2))
        return re[y], im[y]
    if name == "cycle":
        # qubit j of the output is qubit j+1 of the input, last gets first
        y = ((x << 1) & ((1 << n) - 1)) | (x >> (n - 1))
        return re[y], im[y]
    if name == "S":
        ph = w % 4
        nre, nim = re.copy(), im.copy()
        for m_ in range(4):
            rows = ph == m_
            if m_ == 1:
                nre[rows], nim[rows] = -im[rows], re[rows]
            elif m_ == 2:
                nre[rows], nim[rows] = -re[rows], -im[rows]
            elif m_ == 3:
                nre[rows], nim[rows] = im[rows], -re[rows]
        return nre, nim
    if name == "K":
        s = (-1) ** ((w * (w - 1) // 2) % 2)
        return re * s[:, None], im * s[:, None]
    if name == "CZ01":
        b0, b1 = (x >> (n - 1)) & 1, (x >> (n - 2)) & 1
        s = (-1) ** (b0 * b1)
        return re * s[:, None], im * s[:, None]
    if name == "conj":
        return re, -im
    if name == "X":
        return re[::-1], im[::-1]
    if name == "Z1Krest":
        # the induced map Gamma_{K_{n-1}} on n qubits, up to sign:
        # (-1)^(x_1 + C(|x'|, 2)) with x' the last n - 1 bits
        b0 = (x >> (n - 1)) & 1
        wr = w - b0
        s = (-1) ** ((b0 + wr * (wr - 1) // 2) % 2)
        return re * s[:, None], im * s[:, None]
    raise ValueError(name)


def fixes_target(name, n, k):
    """Check exactly that the generator fixes the indicator of weight k up
    to a fourth root of unity."""
    t = indicator(n, k)
    re, im = apply_generator(name, t[:, None].copy(), np.zeros((1 << n, 1), np.int64), n)
    v = re[:, 0] + 1j * im[:, 0]
    return any(np.array_equal(v, mu * t) for mu in FOURTH)


def dictionary_permutation(name, n, re, im, hasher, canon_hash, canon_order):
    """The permutation of the dictionary induced by a generator, decided
    exactly: images are canonicalised, located by hash, and compared
    entrywise with the located column."""
    ire, iim = apply_generator(name, re, im, n)
    cre, cim = canon_projective(ire, iim)
    h = hasher(cre, cim)
    ta = canon_hash["a"][canon_order]
    lo = np.searchsorted(ta, h["a"], side="left")
    hi = np.searchsorted(ta, h["a"], side="right")
    if (hi <= lo).any():
        raise AssertionError("image outside the dictionary")
    perm = canon_order[lo].copy()
    # first-field collisions: pick the candidate whose second field matches
    for j in np.flatnonzero(hi - lo > 1):
        cands = canon_order[lo[j]:hi[j]]
        match = cands[canon_hash["b"][cands] == h["b"][j]]
        if len(match) != 1:
            raise AssertionError("hash lookup of an image is not unique")
        perm[j] = match[0]
    if not np.array_equal(canon_hash["b"][perm], h["b"]):
        raise AssertionError("image outside the dictionary")
    dre, dim_ = canon_projective(re, im)
    if not (np.array_equal(cre, dre[:, perm]) and np.array_equal(cim, dim_[:, perm])):
        raise AssertionError(f"generator {name} does not map the dictionary to itself")
    if len(np.unique(perm)) != len(perm):
        raise AssertionError(f"generator {name} is not a permutation")
    return perm


def orbit_reps(perms, N):
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    rows = np.concatenate([np.arange(N)] * len(perms))
    cols = np.concatenate(perms)
    graph = coo_matrix((np.ones(len(rows), dtype=np.int8), (rows, cols)), shape=(N, N))
    _, labels = connected_components(graph, directed=False)
    order = np.argsort(labels, kind="stable")
    lab = labels[order]
    first = np.concatenate(([True], lab[1:] != lab[:-1]))
    reps = np.sort(order[first])
    return reps, labels


GENS_W = ["swap01", "cycle", "S", "K", "CZ01", "conj"]
GENS_D = ["swap01", "cycle", "S", "K", "conj"]


def stage_orbits():
    t0 = time.perf_counter()
    n = 5
    re, im = load_dictionary(n)
    hasher = Hasher(1 << n)
    cre, cim = canon_projective(re, im)
    ch = hasher(cre, cim)
    order = np.argsort(ch["a"], kind="stable")
    out = {}
    for label, gens, k in (("G_W5", GENS_W, 1), ("H", GENS_D, 1)):
        perms = []
        for g in gens:
            if not fixes_target(g, n, k):
                raise AssertionError(f"{g} does not fix W_5")
            if label == "H" and not fixes_target(g, n, 2):
                raise AssertionError(f"{g} does not fix D(5,2)")
            perms.append(dictionary_permutation(g, n, re, im, hasher, ch, order))
        reps, labels = orbit_reps(perms, re.shape[1])
        out[label] = {"generators": gens, "orbits": int(len(reps))}
        np.savez_compressed(os.path.join(DATA, f"orbits_W5_{label}.npz"), reps=reps, labels=labels)
        print(f"{label}: {len(reps)} orbits of the {re.shape[1]} five-qubit states", flush=True)
    out["seconds"] = round(time.perf_counter() - t0, 1)
    return out


# ------------------------------------------------------------ rank-3 search

def residue_mod_two(re, im, t, sre, sim):
    """Exact Z[i]-linear map killing span(t, s), t a 0/1 vector and s a
    Gaussian-integer column not parallel to t. With p the first support
    point of t and q a coordinate where s_q != t_q s_p, and
    Delta = t_p s_q - t_q s_p, the map is r(v) = Delta v - alpha t - beta s
    with (alpha, beta) = (s_q v_p - s_p v_q, t_p v_q - t_q v_p), so that
    r(v) vanishes at p and q."""
    p = int(np.flatnonzero(t)[0])
    s = sre + 1j * sim
    d = s - t * s[p]
    q = int(np.flatnonzero(d)[0])
    v = re + 1j * im
    Delta = t[p] * s[q] - t[q] * s[p]
    alpha = s[q] * v[p] - s[p] * v[q]
    beta = t[p] * v[q] - t[q] * v[p]
    r = Delta * v - alpha[None, :] * t[:, None] - beta[None, :] * s[:, None]
    return as_gauss(r)


def rank3_with_pivot(n, k, re, im, i, hasher):
    t = indicator(n, k)
    rre, rim = residue_mod_two(re, im, t, re[:, i], im[:, i])
    if rre[:, i].any() or rim[:, i].any():
        raise AssertionError("the pivot's residue is not zero")
    groups, zeros = parallel_classes(rre, rim, hasher)
    if zeros != 1:
        raise AssertionError(f"{zeros - 1} states lie in span(t, s_i): a rank-2 decomposition")
    cols = lambda j: re[:, j] + 1j * im[:, j]   # noqa: E731
    triples, dependent = set(), 0
    for g in groups:
        for a in range(len(g)):
            for b in range(a + 1, len(g)):
                status, _ = solve_exact([cols(i), cols(g[a]), cols(g[b])], t)
                if status == "unique":
                    triples.add(tuple(sorted((int(i), int(g[a]), int(g[b])))))
                else:
                    # parallel residues without a spanning triple: the three
                    # states must be linearly dependent; check that exactly
                    st2, _ = solve_exact([cols(i), cols(g[a])], cols(g[b]))
                    if status == "inconsistent" and st2 != "unique":
                        raise AssertionError("parallel residues but no exact relation")
                    dependent += 1
    return sorted(triples), dependent


def stage_rank3(a=0, b=None):
    t0 = time.perf_counter()
    n = 5
    re, im = load_dictionary(n)
    hasher = Hasher(1 << n)
    reps = np.load(os.path.join(DATA, "orbits_W5_G_W5.npz"))["reps"]
    b = len(reps) if b is None else min(b, len(reps))
    path = os.path.join(DATA, "decs_W5_rank3_exact.txt")
    found = set()
    if os.path.exists(path) and a == 0:
        os.remove(path)
    dep_total = 0
    with open(path, "a") as f:
        for m_ in range(a, b):
            t1 = time.perf_counter()
            triples, dep = rank3_with_pivot(n, 1, re, im, int(reps[m_]), hasher)
            dep_total += dep
            new = 0
            for tr in triples:
                if tr not in found:
                    found.add(tr)
                    f.write(" ".join(map(str, tr)) + "\n")
                    new += 1
            f.flush()
            print(f"  pivot {m_}/{len(reps)} (state {reps[m_]}): {len(triples)} triples, "
                  f"{new} new, {dep} dependent, {time.perf_counter() - t1:.1f} s", flush=True)
    secs = time.perf_counter() - t0
    print(f"W_5 rank 3: {len(found)} triples from pivots {a}..{b - 1}, {secs:.0f} s", flush=True)
    return {"pivots": [a, b], "triples_new": len(found), "dependent_pairs": dep_total,
            "seconds": round(secs, 1)}


# ------------------------------------------------------------------- lifts

def pauli_images_exact(u, m):
    """One Gaussian-integer image P u per Pauli class modulo the stabilizer
    of u, for P = X^a Z^z on m qubits: (P u)[x xor a] = (-1)^(z.x) u[x].
    Exactly 2^m distinct images up to phase."""
    dim = 1 << m
    x = np.arange(dim)
    par = np.array([[bin(z & xx).count("1") & 1 for z in range(dim)] for xx in x])
    PH = 1 - 2 * par                                      # (dim, dim): rows x, cols z
    imgs = np.empty((dim * dim, dim), dtype=complex)      # index a*dim + z
    for a in range(dim):
        blk = np.zeros((dim, dim), dtype=complex)
        blk[x ^ a, :] = PH * u[:, None]
        imgs[a * dim:(a + 1) * dim] = blk.T
    re, im = as_gauss(imgs.T)
    cre, cim = canon_projective(re, im)
    keys = {}
    for j in range(dim * dim):
        keys.setdefault(cre[:, j].tobytes() + cim[:, j].tobytes(), j)
    if len(keys) != dim:
        raise AssertionError(f"{len(keys)} Pauli images, expected {dim}")
    return [imgs[j] for j in keys.values()]


def lift_exact(base_terms, coeffs, rhs_list, m, hasher_dim):
    """All solutions of sum_j c_j mu_j P_j u_j = rhs, mu_j in {0, 1, i, -1, -i},
    P_j a Pauli class, for each rhs in rhs_list (integer vectors), decided
    exactly. Returns a list (per rhs) of solutions, each a list of the
    other-slice vectors v_j (Gaussian integers, coefficient not included)."""
    r = len(base_terms)
    q = lcm_denominators(coeffs)
    p = [GQ(c.a * q, c.b * q) for c in coeffs]
    for pj in p:
        assert pj.a.denominator == 1 and pj.b.denominator == 1
    pz = [complex(int(pj.a), int(pj.b)) for pj in p]
    hasher = Hasher(hasher_dim, seed=777)
    opts, raw = [], []
    for j in range(r):
        imgs = pauli_images_exact(base_terms[j], m)
        rows = [np.zeros(1 << m, dtype=complex)]
        rows += [mu * img for img in imgs for mu in FOURTH]
        raw.append(np.array(rows))
        opts.append(pz[j] * raw[-1])
    hs = []
    for o in opts:
        re, im = as_gauss(o.T)
        h = hasher(re, im)
        hs.append(h)
    # combine the terms after the first into one sorted table of hash sums
    rest_a = hs[1]["a"].astype(np.int64)
    rest_b = hs[1]["b"].astype(np.int64)
    sizes = [len(o) for o in opts]
    for j in range(2, r):
        rest_a = (rest_a[:, None] + hs[j]["a"][None, :]).ravel()
        rest_b = (rest_b[:, None] + hs[j]["b"][None, :]).ravel()
    rest = np.empty(len(rest_a), dtype=[("a", "<i8"), ("b", "<i8")])
    rest["a"], rest["b"] = rest_a, rest_b
    order = np.argsort(rest["a"], kind="stable")
    out = []
    for rhs in rhs_list:
        tgt = q * np.asarray(rhs, dtype=np.int64)
        th = hasher(tgt[:, None], np.zeros((len(tgt), 1), np.int64))[0]
        need = np.empty(len(hs[0]), dtype=rest.dtype)
        need["a"] = th["a"] - hs[0]["a"]
        need["b"] = th["b"] - hs[0]["b"]
        sols = []
        for l, idx in lookup(rest, order, need):
            combo = [l]
            for sz in reversed(sizes[2:]):
                combo.insert(1, idx % sz)
                idx //= sz
            combo.insert(1, idx)
            total = sum(opts[j][combo[j]] for j in range(r))
            if np.array_equal(total, tgt.astype(complex)):
                sols.append([raw[j][combo[j]] for j in range(r)])
        out.append(sols)
    return out


def term_key(v):
    re, im = as_gauss(v[:, None])
    cre, cim = canon_projective(re, im)
    return cre.tobytes() + cim.tobytes()


def dec_key(terms):
    return tuple(sorted(term_key(t) for t in terms))


def lift_list(decs, n, k, base_slice, label, twists=None):
    """Lift every decomposition in `decs` (lists of Gaussian-integer vectors
    on n-1 qubits) of the base slice of D(n,k) to the other slice; return
    the distinct lifted term sets, each verified exactly. With `twists`, a
    list of sign vectors nu on the base slice, the lifts of nu . dec are
    computed for every nu through the twisted right-hand side nu b and the
    solutions mapped back by I (x) nu."""
    t0 = time.perf_counter()
    m = n - 1
    t = indicator(n, k)
    half = 1 << m
    a, b = t[:half], t[half:]
    base, other = (a, b) if base_slice == 0 else (b, a)
    rhs_list = [other] if twists is None else [nu * other for nu in twists]
    seen = {}
    for terms in decs:
        status, c = solve_exact(terms, base)
        if status != "unique":
            raise AssertionError("a listed decomposition does not span the base slice")
        sols_per_rhs = lift_exact(terms, c, rhs_list, m, half)
        for ridx, sols in enumerate(sols_per_rhs):
            nu = None if twists is None else twists[ridx]
            for vs in sols:
                lifted = []
                for u, v in zip(terms, vs):
                    if nu is not None:
                        u, v = nu * u, nu * v
                    full = np.concatenate((u, v)) if base_slice == 0 else np.concatenate((v, u))
                    term_from_vector(full, 2, n)      # raises unless a stabilizer state
                    lifted.append(full)
                status, cc = solve_exact(lifted, t)
                if status != "unique":
                    raise AssertionError("a lift does not reproduce the target exactly")
                seen.setdefault(dec_key(lifted), lifted)
    out = list(seen.values())
    secs = time.perf_counter() - t0
    print(f"{label}: {len(decs)} decompositions -> {len(out)} distinct lifts, {secs:.1f} s",
          flush=True)
    return out, secs


def save_decs(path, decs):
    np.savez_compressed(path, *[np.column_stack(d) for d in decs])


def load_decs(path):
    z = np.load(path)
    return [[z[key][:, j] for j in range(z[key].shape[1])] for key in z.files]


def w5_base_decs():
    re, im = load_dictionary(5)
    rows = sorted(set(tuple(int(x) for x in ln.split())
                      for ln in open(os.path.join(DATA, "decs_W5_rank3_exact.txt"))))
    return [[re[:, c] + 1j * im[:, c] for c in cols] for cols in rows], len(rows)


def cz_twists():
    """The 1024 sign vectors of the group generated by the ten CZ_{ij} on
    five qubits, as +-1 vectors on the 32 strings."""
    x = np.arange(32)
    bits = [(x >> (4 - j)) & 1 for j in range(5)]
    pair = [bits[i] * bits[j] for i, j in itertools.combinations(range(5), 2)]
    out = []
    for mask in range(1 << 10):
        e = np.zeros(32, dtype=np.int64)
        for tt, pp in enumerate(pair):
            if (mask >> tt) & 1:
                e += pp
        out.append(1 - 2 * (e % 2))
    return out


def stage_dchain():
    res = {}
    decs, nrows = w5_base_decs()
    res["W5_list"] = nrows
    d62, s = lift_list(decs, 6, 2, 1, "W_5 -> D(6,2), 1024 twists", twists=cz_twists())
    save_decs(os.path.join(DATA, "decs_D6_2_rank3_exact.npz"), d62)
    res["D6_2"] = {"lifts": len(d62), "seconds": round(s, 1)}
    d72, s = lift_list(d62, 7, 2, 0, "D(6,2) -> D(7,2)")
    res["D7_2"] = {"lifts": len(d72), "seconds": round(s, 1)}
    d73, s = lift_list(d62, 7, 3, 1, "D(6,2) -> D(7,3)")
    save_decs(os.path.join(DATA, "decs_D7_3_rank3_exact.npz"), d73)
    res["D7_3"] = {"lifts": len(d73), "seconds": round(s, 1)}
    d84, s = lift_list(d73, 8, 4, 1, "D(7,3) -> D(8,4)")
    save_decs(os.path.join(DATA, "decs_D8_4_rank3_exact.npz"), d84)
    res["D8_4"] = {"lifts": len(d84), "seconds": round(s, 1)}
    d83, s = lift_list(d73, 8, 3, 0, "D(7,3) -> D(8,3)")
    res["D8_3"] = {"lifts": len(d83), "seconds": round(s, 1)}
    d94, s = lift_list(d84, 9, 4, 0, "D(8,4) -> D(9,4)")
    res["D9_4"] = {"lifts": len(d94), "seconds": round(s, 1)}
    return res


def stage_wchain():
    res = {}
    decs, nrows = w5_base_decs()
    w6, s = lift_list(decs, 6, 1, 0, "W_5 -> W_6")
    save_decs(os.path.join(DATA, "decs_D6_1_rank3_exact.npz"), w6)
    res["W6"] = {"lifts": len(w6), "seconds": round(s, 1)}
    w7, s = lift_list(w6, 7, 1, 0, "W_6 -> W_7")
    res["W7"] = {"lifts": len(w7), "seconds": round(s, 1)}
    # controls on the four-qubit complete pair lists
    re, im = load_dictionary(4)
    hasher = Hasher(16)
    pairs, _ = rank2_exact(4, 2, re, im, hasher)
    base = [[re[:, c] + 1j * im[:, c] for c in p] for p in pairs]
    l52, s = lift_list(base, 5, 2, 0, "control D(4,2) -> D(5,2)")
    res["control_D52"] = {"base_pairs": len(pairs), "lifts": len(l52), "seconds": round(s, 1)}
    pairs, _ = rank2_exact(4, 1, re, im, hasher)
    base = [[re[:, c] + 1j * im[:, c] for c in p] for p in pairs]
    l51, s = lift_list(base, 5, 1, 0, "control W_4 -> W_5")
    res["control_W5"] = {"base_pairs": len(pairs), "lifts": len(l51), "seconds": round(s, 1)}
    return res


# ---------------------------------------------------- symmetry of term sets

def stage_sym():
    """Check exactly that the unique rank-3 term sets of D(6,2), D(7,3), and
    D(8,4) are mapped to themselves by every generator of the symmetry
    group, so that uniqueness up to symmetry is uniqueness outright."""
    res = {}
    for name, n, k in (("D6_2", 6, 2), ("D7_3", 7, 3), ("D8_4", 8, 4)):
        decs = load_decs(os.path.join(DATA, f"decs_{name}_rank3_exact.npz"))
        if len(decs) != 1:
            raise AssertionError(f"{name}: {len(decs)} term sets, expected 1")
        terms = decs[0]
        key = dec_key(terms)
        gens = GENS_D + (["X"] if 2 * k == n else []) + (["Z1Krest"] if name == "D6_2" else [])
        ok = {}
        for g in gens:
            if not fixes_target(g, n, k):
                raise AssertionError(f"{g} does not fix D({n},{k})")
            imgs = []
            for v in terms:
                re, im = as_gauss(v[:, None])
                ire, iim = apply_generator(g, re, im, n)
                imgs.append(ire[:, 0] + 1j * iim[:, 0])
            ok[g] = dec_key(imgs) == key
        res[name] = {"generators": gens, "invariant": all(ok.values()), "per_generator": ok,
                     "supports": sorted(int(np.count_nonzero(v)) for v in terms)}
        print(f"{name}: term set invariant under {gens}: {all(ok.values())}", flush=True)
    return res


# ------------------------------------------------------------- witnesses

def tensor_term(t1, t2):
    k1, k2 = t1["k"], t2["k"]
    n1, n2 = len(t1["x0"]), len(t2["x0"])
    W = [row + [0] * n2 for row in t1["W"]] + [[0] * n1 + row for row in t2["W"]]
    Q = [[0] * (k1 + k2) for _ in range(k1 + k2)]
    for i in range(k1):
        for j in range(k1):
            Q[i][j] = t1["Q"][i][j]
    for i in range(k2):
        for j in range(k2):
            Q[k1 + i][k1 + j] = t2["Q"][i][j]
    return {"k": k1 + k2, "x0": list(t1["x0"]) + list(t2["x0"]), "W": W, "Q": Q,
            "l": list(t1["l"]) + list(t2["l"])}


def stage_witnesses():
    import dicke_lib as dl  # noqa: E402  (exact_verify: sympy solve on rebuilt terms)
    with open(os.path.join(DATA, "constructions.json")) as f:
        cons = json.load(f)
    cells = {"W_4": (4, 1), "D(4,2)": (4, 2), "D(5,2)": (5, 2), "W_5_sym": (5, 1),
             "W_5_pairs": (5, 1), "W_6_pairs": (6, 1), "W_7_pairs": (7, 1),
             "W_8_pairs": (8, 1),
             "D(6,2)": (6, 2), "D(6,3)": (6, 3), "D(7,3)": (7, 3), "D(7,2)_6": (7, 2),
             "D(8,3)": (8, 3)}
    res = {}
    for name, (n, k) in cells.items():
        terms, _ = cons[name]
        t0 = time.perf_counter()
        coeffs = dl.exact_verify(terms, n, k)
        secs = time.perf_counter() - t0
        if coeffs is None:
            raise AssertionError(f"{name} failed exact verification")
        res[name] = {"n": n, "k": k, "terms": len(terms), "coeffs": [str(c) for c in coeffs],
                     "seconds": round(secs, 2)}
        print(f"{name}: {len(terms)} terms verified exactly in {secs:.2f} s: {coeffs}", flush=True)
    with open(os.path.join(DATA, "D8_4_rank3.json")) as f:
        d84 = json.load(f)
    t0 = time.perf_counter()
    coeffs = dl.exact_verify(d84["terms"], 8, 4)
    secs = time.perf_counter() - t0
    if coeffs is None:
        raise AssertionError("D(8,4) rank 3 failed exact verification")
    res["D(8,4)_3"] = {"n": 8, "k": 4, "terms": 3, "coeffs": [str(c) for c in coeffs],
                       "seconds": round(secs, 2)}
    print(f"D(8,4) rank 3 verified exactly in {secs:.2f} s: {coeffs}", flush=True)
    # the D(8,2) block witness: |00> D(6,2) + W_2 W_6 + |11> |0^6>, 3 + 3 + 1 terms
    t00 = {"k": 0, "x0": [0, 0], "W": [], "Q": [], "l": []}
    t11 = {"k": 0, "x0": [1, 1], "W": [], "Q": [], "l": []}
    bell = {"k": 1, "x0": [0, 1], "W": [[1, 1]], "Q": [[0]], "l": [0]}
    zero6 = {"k": 0, "x0": [0] * 6, "W": [], "Q": [], "l": []}
    terms82 = [tensor_term(t00, t) for t in cons["D(6,2)"][0]]
    terms82 += [tensor_term(bell, t) for t in cons["W_6_pairs"][0]]
    terms82.append(tensor_term(t11, zero6))
    t0 = time.perf_counter()
    coeffs = dl.exact_verify(terms82, 8, 2)
    secs = time.perf_counter() - t0
    if coeffs is None:
        raise AssertionError("D(8,2) rank 7 failed exact verification")
    with open(os.path.join(DATA, "D8_2_rank7.json"), "w") as f:
        json.dump({"terms": terms82, "coeffs": [str(c) for c in coeffs]}, f, indent=1)
    res["D(8,2)_7"] = {"n": 8, "k": 2, "terms": 7, "coeffs": [str(c) for c in coeffs],
                       "seconds": round(secs, 2)}
    print(f"D(8,2) rank 7 verified exactly in {secs:.2f} s: {coeffs}", flush=True)
    return res


# ------------------------------------------------------------------ extras

def is_symmetric_term(v, n):
    """Exact: the term is fixed up to phase by the transposition of the first
    two qubits and by the cyclic shift, hence by every qubit permutation."""
    re, im = as_gauss(v[:, None])
    key = term_key(v)
    for g in ("swap01", "cycle"):
        ire, iim = apply_generator(g, re, im, n)
        if term_key(ire[:, 0] + 1j * iim[:, 0]) != key:
            return False
    return True


def is_real_term(v, n):
    """Exact: real up to a global phase (l even in the parametrization)."""
    t = term_from_vector(v, 2, n)
    return all(e % 2 == 0 for e in t["l"])


def stage_extras():
    """Identify the unique D(5,2) pair with the Sym pair, count the
    permutation-symmetric and real terms in the W_5 and W_6 lists, and
    check reality across whole orbits (the S^{(x) n} image of a real
    representative is the only image that can fail to be real)."""
    from stabrank_verify import stabilizer_vector
    import sympy as sp
    res = {}
    with open(os.path.join(DATA, "constructions.json")) as f:
        cons = json.load(f)
    r2 = load_results()["rank2"]["D5_2"]["list"]
    re, im = load_dictionary(5)
    pair = {term_key(re[:, c] + 1j * im[:, c]) for c in r2[0]}
    sym = set()
    for term in cons["D(5,2)"][0]:
        col = stabilizer_vector(term, 2, 5) * sp.sqrt(2 ** term["k"])
        sym.add(term_key(np.array([complex(z) for z in col])))
    res["D5_2_pair_is_sym"] = pair == sym
    print(f"D(5,2): unique pair equals the Sym pair: {pair == sym}", flush=True)
    lists = {"W5": (5, w5_base_decs()[0]),
             "W6": (6, load_decs(os.path.join(DATA, "decs_D6_1_rank3_exact.npz"))),
             "D6_2": (6, load_decs(os.path.join(DATA, "decs_D6_2_rank3_exact.npz"))),
             "D7_3": (7, load_decs(os.path.join(DATA, "decs_D7_3_rank3_exact.npz"))),
             "D8_4": (8, load_decs(os.path.join(DATA, "decs_D8_4_rank3_exact.npz")))}
    for name, (n, decs) in lists.items():
        w = weights(n)
        S = 1j ** w
        with_sym_term = sum(any(is_symmetric_term(v, n) for v in d) for d in decs)
        all_sym = sum(all(is_symmetric_term(v, n) for v in d) for d in decs)
        real_rep = sum(all(is_real_term(v, n) for v in d) for d in decs)
        real_orbit = sum(all(is_real_term(v, n) and is_real_term(S * v, n) for v in d)
                         for d in decs)
        supports = {}
        for d in decs:
            key = tuple(sorted(int(np.count_nonzero(v)) for v in d))
            supports[str(key)] = supports.get(str(key), 0) + 1
        res[name] = {"decompositions": len(decs), "with_a_symmetric_term": with_sym_term,
                     "all_terms_symmetric": all_sym, "real_representatives": real_rep,
                     "real_orbits": real_orbit, "supports": supports}
        print(f"{name}: {res[name]}", flush=True)
    return res


# --------------------------------------------------------------------- main

def main():
    _nice()
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    res = load_results()
    if stage in ("dict4", "all"):
        res["dict4"] = stage_dict(4)
    if stage in ("dict5", "all"):
        res["dict5"] = stage_dict(5)
    if stage in ("rank2", "all"):
        res["rank2"] = stage_rank2()
    if stage in ("orbits", "all"):
        res["orbits"] = stage_orbits()
    if stage in ("rank3", "all"):
        a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
        b = int(sys.argv[3]) if len(sys.argv) > 3 else None
        r = stage_rank3(a, b)
        res.setdefault("rank3", {})[f"{r['pivots'][0]}_{r['pivots'][1]}"] = r
    if stage in ("dchain", "all"):
        res["dchain"] = stage_dchain()
    if stage in ("wchain", "all"):
        res["wchain"] = stage_wchain()
    if stage in ("sym", "all"):
        res["sym"] = stage_sym()
    if stage in ("witnesses", "all"):
        res["witnesses"] = stage_witnesses()
    if stage in ("extras", "all"):
        res["extras"] = stage_extras()
    hashes = {}
    for name in sorted(os.listdir(DATA)):
        if name.endswith((".npz", ".json", ".txt")) and not name.startswith("dict_qubit"):
            hashes[name] = sha256(os.path.join(DATA, name))
    res["sha256"] = hashes
    save_results(res)
    print(f"written {OUT}")


if __name__ == "__main__":
    main()
