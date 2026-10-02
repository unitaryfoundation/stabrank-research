#!/usr/bin/env python3
"""Independent exact verification of the block-symmetric spanning certificates.

Reads a certificate JSON from ../spanning_certificates/ (only the fields
``n``, ``profile``, and ``terms`` are used; the stored coefficients and
canonical forms are ignored except for one optional cross-check), expands
every term into an explicit vector in Z[i]^(2^n), and then decides, with
no floating point anywhere,

  1. that every expanded vector is a stabilizer state up to a scalar
     (affine support, and the normalized amplitude on the support is
     i^{L(t)} with L a Z_4-valued quadratic function of the affine
     coordinates whose quadratic part is even, i.e. the canonical form of
     Note 0, equation (canonical)), and
  2. that every Dicke indicator delta_{n,k}, k = 0..n, lies in the Q(i)-span
     of the expanded vectors, together with the Q(i)-rank of the vectors.

The spanning decision is exact Gaussian elimination over Q (after the
standard realification of the Q(i)-linear system) with Python Fractions on
the distinct rows of the augmented matrix, followed by an integer check of
the resulting identity A c = delta on every one of the 2^n coordinates.

Term conventions (from Notes 2b and 2c): the n qubits are split into
consecutive blocks of the sizes in ``profile``; for block j with Hamming
weight w_j, a free block sets z_j = w_j, a tied block requires w_j in
{0, b_j} and sets z_j = w_j / b_j; a freeze entry f_j != -1 requires
w_j = f_j b_j; each parity equation [mask, rhs] requires
sum_{j in mask} z_j = rhs (mod 2); on the support the amplitude is
i^{sum_j a_j z_j + 2 sum_j c_j C(z_j, 2) + 2 sum_{j<l} e_{jl} z_j z_l}
with a = linear, c = quadratic, e = cross.  Which bits form which block is
irrelevant to both decisions (a qubit permutation preserves both
properties), so the first block is taken to be the low bits.

Usage: verify_independent.py CERT.json [CERT.json ...] [--json OUT]
"""

import argparse
import hashlib
import json
import sys
import time
from fractions import Fraction
from math import comb, gcd

import numpy as np

UNITS = {(1, 0): 0, (0, 1): 1, (-1, 0): 2, (0, -1): 3}  # i^k -> (re, im)


# --------------------------------------------------------------------------
# 1. Expansion of a term into an explicit vector in Z[i]^(2^n)
# --------------------------------------------------------------------------

def popcount_table(n):
    x = np.arange(1 << n, dtype=np.int64)
    pc = np.zeros(1 << n, dtype=np.int64)
    for b in range(n):
        pc += (x >> b) & 1
    return pc


def expand_term(n, profile, term):
    """Return (re, im) int64 arrays of length 2^n for one term."""
    assert sum(profile) == n, (profile, n)
    t = len(profile)
    x = np.arange(1 << n, dtype=np.int64)
    offsets = np.cumsum([0] + list(profile))
    modes = term.get("modes", ["free"] * t)
    freeze = term.get("freeze", [-1] * t)
    linear = term["linear"]
    quadratic = term["quadratic"]
    cross = term["cross"]
    parity = term.get("parity_equations", [])
    assert len(modes) == len(freeze) == len(linear) == len(quadratic) == t
    for mode in modes:
        assert mode in ("free", "tied"), mode

    support = np.ones(1 << n, dtype=bool)
    z = []
    for j in range(t):
        lo, b = offsets[j], profile[j]
        block = (x >> lo) & ((1 << b) - 1)
        w = np.zeros(1 << n, dtype=np.int64)
        for s in range(b):
            w += (block >> s) & 1
        if modes[j] == "tied":
            support &= (w == 0) | (w == b)
            zj = (w == b).astype(np.int64)
        else:
            zj = w
        if freeze[j] != -1:
            assert freeze[j] in (0, 1)
            support &= w == freeze[j] * b
        z.append(zj)
    for mask, rhs in parity:
        assert rhs in (0, 1)
        acc = np.zeros(1 << n, dtype=np.int64)
        for j in range(t):
            if (mask >> j) & 1:
                acc += z[j]
        support &= (acc % 2) == rhs

    expo = np.zeros(1 << n, dtype=np.int64)
    for j in range(t):
        assert linear[j] in (0, 1, 2, 3) and quadratic[j] in (0, 1)
        expo += linear[j] * z[j]
        expo += 2 * quadratic[j] * (z[j] * (z[j] - 1) // 2)
    for j, l, e in cross:
        assert 0 <= j < l < t and e in (0, 1)
        expo += 2 * e * z[j] * z[l]
    expo %= 4

    re = np.where(support, np.where(expo == 0, 1, np.where(expo == 2, -1, 0)), 0)
    im = np.where(support, np.where(expo == 1, 1, np.where(expo == 3, -1, 0)), 0)
    return re.astype(np.int64), im.astype(np.int64)


# --------------------------------------------------------------------------
# 2. Stabilizer test on an explicit vector
# --------------------------------------------------------------------------

def f2_reduced_basis(vectors):
    """Reduced echelon basis (as ints) of the F_2-span of the given ints,
    with the list of pivot bit positions (highest set bit of each basis
    vector, distinct, and no other basis vector has that bit set)."""
    basis = []  # list of (pivot_bit, vector)
    for v in vectors:
        v = int(v)
        for p, b in basis:
            if (v >> p) & 1:
                v ^= b
        if v:
            p = v.bit_length() - 1
            # keep reduced: clear bit p from existing basis vectors
            basis = [(pp, bb ^ v if (bb >> p) & 1 else bb) for pp, bb in basis]
            basis.append((p, v))
    basis.sort()
    return [b for _, b in basis], [p for p, _ in basis]


def is_stabilizer_vector(re, im):
    """Decide whether the vector with integer real and imaginary parts
    (re, im) is a nonzero stabilizer state up to a complex scalar.
    Returns (ok, info)."""
    nz = np.nonzero((re != 0) | (im != 0))[0]
    if len(nz) == 0:
        return False, "zero vector"
    a = int(nz[0])
    ar, ai = int(re[a]), int(im[a])
    norm_a = ar * ar + ai * ai
    # all nonzero entries must have equal squared modulus, and the ratio
    # v(x)/v(a) must be a fourth root of unity
    nr, ni = re[nz], im[nz]
    if not np.all(nr * nr + ni * ni == norm_a):
        return False, "unequal moduli on the support"
    # w = v(x) * conj(v(a)) = norm_a * (v(x)/v(a))
    wr = nr * ar + ni * ai
    wi = ni * ar - nr * ai
    code = np.full(len(nz), -1, dtype=np.int64)
    code[(wr == norm_a) & (wi == 0)] = 0
    code[(wr == 0) & (wi == norm_a)] = 1
    code[(wr == -norm_a) & (wi == 0)] = 2
    code[(wr == 0) & (wi == -norm_a)] = 3
    if np.any(code < 0):
        return False, "amplitude ratio not in {1, i, -1, -i}"
    # affine support: V = supp - a must be an F_2-linear subspace
    V = nz ^ a
    basis, pivots = f2_reduced_basis(V.tolist())
    d = len(basis)
    if len(nz) != (1 << d):
        return False, "support size %d is not 2^rank (rank %d)" % (len(nz), d)
    # every element of V is the xor of the basis vectors selected by its
    # pivot bits; verify that reconstruction (this is the affine test)
    T = np.zeros((len(nz), d), dtype=np.int64)
    recon = np.zeros(len(nz), dtype=np.int64)
    for i, (p, b) in enumerate(zip(pivots, basis)):
        T[:, i] = (V >> p) & 1
        recon ^= T[:, i] * b
    if not np.all(recon == V):
        return False, "support is not an affine subspace"
    # phase: L(t) = code at a ^ (basis combination for t); must equal
    # sum_i l_i t_i + 2 sum_{i<j} q_ij t_i t_j (mod 4)
    L = code  # indexed like nz; L(0) = 0 at x = a
    # lookup from t-vector to L: position of a ^ xor(basis) in nz
    pos = {int(v): k for k, v in enumerate(V.tolist())}
    l = []
    for i in range(d):
        l.append(int(L[pos[basis[i]]]))
    q = {}
    for i in range(d):
        for j in range(i + 1, d):
            dij = (int(L[pos[basis[i] ^ basis[j]]]) - l[i] - l[j]) % 4
            if dij % 2:
                return False, "odd mixed Z_4 term at (%d, %d)" % (i, j)
            q[(i, j)] = dij // 2
    pred = np.zeros(len(nz), dtype=np.int64)
    for i in range(d):
        pred += l[i] * T[:, i]
    for (i, j), qij in q.items():
        pred += 2 * qij * T[:, i] * T[:, j]
    if not np.all(pred % 4 == L):
        return False, "phase is not a Z_4 quadratic form with even quadratic part"
    return True, {"dim": d, "linear": l, "quadratic_pairs": sorted(k for k, v in q.items() if v)}


# --------------------------------------------------------------------------
# 3. Exact spanning test over Q(i)
# --------------------------------------------------------------------------

def rref_fraction(rows, npiv):
    """Row reduce the list of Fraction rows, choosing pivots only in the
    first npiv columns.  Returns (pivot_columns, reduced_rows)."""
    rows = [list(r) for r in rows]
    m = len(rows)
    pivcols = []
    rank = 0
    for c in range(npiv):
        piv = None
        for i in range(rank, m):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        pr = rows[rank]
        inv = 1 / pr[c]
        if inv != 1:
            pr = [v * inv for v in pr]
            rows[rank] = pr
        for i in range(m):
            if i != rank and rows[i][c] != 0:
                f = rows[i][c]
                ri = rows[i]
                rows[i] = [ri[k] - f * pr[k] for k in range(len(ri))]
        pivcols.append(c)
        rank += 1
    return pivcols, rows


def spanning_test(n, vec_re, vec_im):
    """vec_re, vec_im: lists of r int64 arrays.  Returns dict with the
    Q(i)-rank of the r vectors, the spanning verdict per layer, and exact
    coefficients (as Fractions, real and imaginary parts) when spanned."""
    r = len(vec_re)
    N = 1 << n
    AR = np.stack(vec_re, axis=1)  # N x r
    AI = np.stack(vec_im, axis=1)
    pc = popcount_table(n)
    D = np.stack([(pc == k).astype(np.int64) for k in range(n + 1)], axis=1)  # N x (n+1)
    is_real = not np.any(AI)
    if is_real:
        # real system: A c = D over Q
        big = np.concatenate([AR, D], axis=1)
        npiv = r
    else:
        # realified system: [AR -AI; AI AR] [cR; cI] = [D; 0]
        top = np.concatenate([AR, -AI, D], axis=1)
        bot = np.concatenate([AI, AR, np.zeros_like(D)], axis=1)
        big = np.concatenate([top, bot], axis=0)
        npiv = 2 * r
    # distinct rows (removing duplicate rows changes neither the row space
    # of the coefficient block nor consistency of the augmented system)
    uniq = np.unique(big, axis=0)
    rows = [[Fraction(int(v)) for v in row] for row in uniq]
    pivcols, red = rref_fraction(rows, npiv)
    rank_real = len(pivcols)
    # consistency: rows whose first npiv entries are all zero must have zero
    # target entries; check per layer
    layers_ok = []
    for k in range(n + 1):
        ok = True
        for row in red:
            if all(v == 0 for v in row[:npiv]) and row[npiv + k] != 0:
                ok = False
                break
        layers_ok.append(ok)
    if is_real:
        rank = rank_real
    else:
        assert rank_real % 2 == 0, rank_real
        rank = rank_real // 2
    # a particular solution per layer from the RREF: free variables 0
    coeffs = None
    if all(layers_ok):
        sol = [[Fraction(0)] * (n + 1) for _ in range(npiv)]
        for i, c in enumerate(pivcols):
            for k in range(n + 1):
                sol[c][k] = red[i][npiv + k]
        if is_real:
            cR = sol
            cI = [[Fraction(0)] * (n + 1) for _ in range(r)]
        else:
            cR = sol[:r]
            cI = sol[r:]
        coeffs = (cR, cI)
        # full-coordinate integer check of A c = D on all 2^n coordinates
        den = 1
        for mat in (cR, cI):
            for row in mat:
                for v in row:
                    den = den * v.denominator // gcd(den, v.denominator)
        CR = np.array([[int(v * den) for v in row] for row in cR], dtype=object)
        CI = np.array([[int(v * den) for v in row] for row in cI], dtype=object)
        ARo = AR.astype(object)
        AIo = AI.astype(object)
        lhs_re = ARo.dot(CR) - AIo.dot(CI)
        lhs_im = ARo.dot(CI) + AIo.dot(CR)
        full_ok = bool(np.all(lhs_re == D.astype(object) * den) and np.all(lhs_im == 0))
        if not full_ok:
            raise AssertionError("elimination solution fails the full coordinate check")
    return {
        "rank": rank,
        "layers_spanned": layers_ok,
        "all_spanned": all(layers_ok),
        "distinct_rows": int(uniq.shape[0]),
        "coefficients": coeffs,
        "field": "Q" if is_real else "Q(i)",
    }


def check_supplied_coefficients(n, vec_re, vec_im, coeffs):
    """Optional cross-check: do the coefficients stored in the certificate
    satisfy A c = delta?  Exact rational arithmetic; informational only."""
    r = len(vec_re)
    if coeffs is None or len(coeffs) != r:
        return None
    N = 1 << n
    pc = popcount_table(n)
    try:
        C = [[(Fraction(a), Fraction(b)) for a, b in row] for row in coeffs]
    except Exception:
        return None
    den = 1
    for row in C:
        for a, b in row:
            for v in (a, b):
                den = den * v.denominator // gcd(den, v.denominator)
    CR = np.array([[int(a * den) for a, b in row] for row in C], dtype=object)
    CI = np.array([[int(b * den) for a, b in row] for row in C], dtype=object)
    AR = np.stack(vec_re, axis=1).astype(object)
    AI = np.stack(vec_im, axis=1).astype(object)
    D = np.stack([(pc == k).astype(np.int64) for k in range(n + 1)], axis=1).astype(object)
    lhs_re = AR.dot(CR) - AI.dot(CI)
    lhs_im = AR.dot(CI) + AI.dot(CR)
    return bool(np.all(lhs_re == D * den) and np.all(lhs_im == 0))


# --------------------------------------------------------------------------
# driver
# --------------------------------------------------------------------------

def verify_file(path):
    t0 = time.time()
    raw = open(path, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    cert = json.loads(raw)
    n = int(cert["n"])
    profile = [int(b) for b in cert["profile"]]
    terms = cert["terms"]
    r = len(terms)
    vec_re, vec_im = [], []
    stab_ok = 0
    stab_fail = []
    for idx, term in enumerate(terms):
        re, im = expand_term(n, profile, term)
        vec_re.append(re)
        vec_im.append(im)
        ok, info = is_stabilizer_vector(re, im)
        if ok:
            stab_ok += 1
        else:
            stab_fail.append((idx, info))
    span = spanning_test(n, vec_re, vec_im)
    supplied = check_supplied_coefficients(n, vec_re, vec_im, cert.get("coefficients"))
    verdict = (stab_ok == r) and span["all_spanned"]
    out = {
        "file": str(path),
        "sha256": sha,
        "n": n,
        "profile": profile,
        "r": r,
        "stabilizer_checks_passed": stab_ok,
        "stabilizer_failures": stab_fail,
        "rank": span["rank"],
        "field": span["field"],
        "layers_spanned": span["layers_spanned"],
        "all_layers_spanned": span["all_spanned"],
        "distinct_rows": span["distinct_rows"],
        "supplied_coefficients_valid": supplied,
        "verdict": "S(%d) <= %d VERIFIED" % (n, span["rank"]) if verdict else "FAILED",
        "seconds": round(time.time() - t0, 2),
    }
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--json", help="write all results to this JSON file")
    args = ap.parse_args()
    results = []
    for f in args.files:
        res = verify_file(f)
        results.append(res)
        print(json.dumps({k: v for k, v in res.items() if k != "layers_spanned"}), flush=True)
    if args.json:
        with open(args.json, "w") as fh:
            json.dump(results, fh, indent=1)
    bad = [r for r in results if r["verdict"] == "FAILED"]
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
