#!/usr/bin/env python3
"""Independent exact verification of the S0332 spanning certificates.

Written 2026-12-02 for the referee of card S0332 from the definitions in
S0001 (stabilizer states) and S0300 (spanning number, Sym_m) and from the
field layout of the certificate files alone. No code under
attacks/dicke-program/proofs/ is imported or read.

For each certificate (m, r) the script
  1. expands every entry of `terms` to an integer vector in Z[i]^(2^m)
     from the block conventions documented in expand_term, and checks it
     against the explicit `canonical_stabilizers` entry of the same file;
  2. tests that each vector is a stabilizer state, by the normal form
     "affine support, amplitude i^(l.t) (-1)^(q(t)) with l in Z_4^d and q
     quadratic over F_2 in the coset coordinates t", which is necessary and
     sufficient, and records whether the entries are real;
  3. row-reduces the r vectors over Q (exact Fractions) to get their rank
     and an exact solution c^(k) with sum_j c_j^(k) v_j = delta_{m,k} for
     every layer k = 0..m, and re-checks each identity on all 2^m
     coordinates in integer arithmetic after clearing denominators.
Planted negative controls exercise each test. Exit code 0 only if every
certificate passes and every control behaves.
"""
import hashlib
import json
import sys
import time
from fractions import Fraction
from math import comb, gcd, log2
from pathlib import Path

import numpy as np

CERT_DIR = Path("attacks/dicke-program/proofs/spanning_certificates")
CERTS = [(7, 12), (8, 15), (9, 18), (10, 24), (11, 36), (12, 45), (13, 54), (14, 81)]
PHASE = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}  # i^e as (re, im)


# ---------------------------------------------------------------- expansion
def bits_table(m):
    x = np.arange(1 << m, dtype=np.int64)
    return (x[:, None] >> np.arange(m)) & 1  # shape (2^m, m), bit b of x


def expand_term(term, profile, m):
    """Integer (re, im) arrays of length 2^m for one certificate term.

    Conventions (the family of Note 2d of the Dicke series, confirmed
    below against the explicit canonical descriptors stored in the same
    files): qubit b is bit b of the basis index, block 0 occupies the
    lowest bits, blocks are consecutive with sizes `profile`. For x in
    F_2^m let w_j be the Hamming weight of block j. A free block sets
    z_j = w_j; a tied block requires w_j in {0, b_j} and sets z_j = w_j/b_j,
    its common bit. x is in the support iff every tied block is constant,
    every frozen block (freeze[j] in {0, 1}) is constant with that value,
    and every parity equation (J, eps), J a bit mask over blocks, holds:
    sum_{j in J} z_j = eps (mod 2). The amplitude on the support is
        i^(sum_j l_j z_j) (-1)^(sum_j q_j C(z_j, 2)) (-1)^(sum c z_j z_k)
    with per-block l_j in Z_4 (0 or 2 in the real certificates), q_j in
    {0, 1}, and cross entries [j, k, c]. Using w_j instead of z_j in the
    phase changes the vector exactly on tied blocks of even size (and the
    q_j term on tied blocks of size 2 or 3 mod 4); the first draft of this
    script did so and disagreed with 25 canonical descriptors.
    """
    B = len(profile)
    assert sum(profile) == m, (profile, m)
    bits = bits_table(m)
    w = []
    start = 0
    for b in profile:
        w.append(bits[:, start:start + b].sum(axis=1))
        start += b
    w = np.stack(w, axis=1)  # (2^m, B)
    ok = np.ones(1 << m, dtype=bool)
    z = np.zeros((1 << m, B), dtype=np.int64)
    for j in range(B):
        mode = term["modes"][j]
        fz = term["freeze"][j]
        if mode == "free":
            z[:, j] = w[:, j]
        elif mode == "tied":
            ok &= (w[:, j] == 0) | (w[:, j] == profile[j])
            z[:, j] = (w[:, j] == profile[j]).astype(np.int64)
        else:
            raise ValueError("unknown mode %r" % mode)
        if fz in (0, 1):
            ok &= w[:, j] == fz * profile[j]
        elif fz != -1:
            raise ValueError("unknown freeze %r" % fz)
    for J, eps in term["parity_equations"]:
        s = np.zeros(1 << m, dtype=np.int64)
        for j in range(B):
            if (J >> j) & 1:
                s += z[:, j]
        ok &= (s % 2) == eps
    e = np.zeros(1 << m, dtype=np.int64)
    for j in range(B):
        e += term["linear"][j] * z[:, j]
        if term["quadratic"][j]:
            e += 2 * (z[:, j] * (z[:, j] - 1) // 2)
    for j, k, c in term["cross"]:
        if c:
            e += 2 * z[:, j] * z[:, k]
    e %= 4
    re = np.where(ok, np.select([e == 0, e == 2], [1, -1], 0), 0).astype(np.int64)
    im = np.where(ok, np.select([e == 1, e == 3], [1, -1], 0), 0).astype(np.int64)
    return re, im


def expand_canonical(desc, m):
    """(re, im) from an explicit descriptor: offset, F_2 basis (bit masks),
    global_phase and linear in Z_4 per basis direction, quadratic_pairs."""
    basis = list(desc["basis"])
    d = len(basis)
    re = np.zeros(1 << m, dtype=np.int64)
    im = np.zeros(1 << m, dtype=np.int64)
    for t in range(1 << d):
        x = desc["offset"]
        e = desc["global_phase"]
        for i in range(d):
            if (t >> i) & 1:
                x ^= basis[i]
                e += desc["linear"][i]
        for i, j in desc["quadratic_pairs"]:
            if (t >> i) & 1 and (t >> j) & 1:
                e += 2
        assert re[x] == 0 and im[x] == 0, "basis not independent"
        re[x], im[x] = PHASE[e % 4]
    return re, im


def same_ray(a, b):
    """True iff b = u a for a unit u in {1, i, -1, -i} (integer vectors)."""
    (ra, ia), (rb, ib) = a, b
    for u in range(4):
        ur, ui = PHASE[u]
        if np.array_equal(rb, ur * ra - ui * ia) and np.array_equal(ib, ur * ia + ui * ra):
            return True
    return False


# ----------------------------------------------------------- stabilizer test
def f2_basis(vectors):
    """Reduced echelon basis (list of ints, distinct leading bits) of the
    span of the given ints over F_2."""
    basis = []  # pairs (leading bit, vector)
    for v in vectors:
        for lb, bv in basis:
            if (v >> lb) & 1:
                v ^= bv
        if v:
            lb = v.bit_length() - 1
            # keep the basis reduced: clear bit lb from the others
            basis = [(l2, b2 ^ v if (b2 >> lb) & 1 else b2) for l2, b2 in basis]
            basis.append((lb, v))
    basis.sort()
    return basis


def stabilizer_test(re, im):
    """Return (is_stabilizer, is_real, d) for an integer vector in Z[i]^(2^m).

    Necessary and sufficient test: nonzero entries of one modulus differing
    by fourth roots of unity, support an affine subspace x0 + V with
    dim V = d, and, in coordinates t of a reduced basis of V, the phase
    exponent f(t) in Z_4 (relative to x0) equal to l.t + 2 q(t) with
    l in Z_4^d and q a quadratic form over F_2. Every such vector is the
    image of |+>^d under S^l, CZ, Z, CNOT, and X gates, and every
    stabilizer state has this form (Dehaene and De Moor normal form).
    """
    supp = np.flatnonzero((re != 0) | (im != 0))
    if len(supp) == 0:
        return False, False, -1
    r0, i0 = int(re[supp[0]]), int(im[supp[0]])
    mod0 = r0 * r0 + i0 * i0
    # phase exponent of every support entry relative to entry 0
    rot = {}
    for u in range(4):
        ur, ui = PHASE[u]
        rot[(ur * r0 - ui * i0, ur * i0 + ui * r0)] = u
    f = {}
    x0 = int(supp[0])
    for x in supp:
        key = (int(re[x]), int(im[x]))
        if key not in rot:
            return False, False, -1  # unequal modulus or non-unit ratio
        f[int(x) ^ x0] = rot[key]
    basis = f2_basis(list(f.keys()))
    d = len(basis)
    if len(supp) != (1 << d):
        return False, False, -1  # support is not an affine subspace
    lead = [lb for lb, _ in basis]
    vecs = [bv for _, bv in basis]

    def coords(v):
        return [(v >> lb) & 1 for lb in lead]

    def vec_of(tbits):
        v = 0
        for ti, bv in zip(tbits, vecs):
            if ti:
                v ^= bv
        return v

    # read off l and q from the values on e_i and e_i + e_j
    l = [f[vecs[i]] % 4 for i in range(d)]
    q = {}
    for i in range(d):
        for j in range(i + 1, d):
            s = (f[vecs[i] ^ vecs[j]] - l[i] - l[j]) % 4
            if s % 2:
                return False, False, d  # odd mixed term: not a Z_4 quadratic form
            q[(i, j)] = s // 2
    for v, fv in f.items():
        t = coords(v)
        assert vec_of(t) == v
        e = sum(l[i] * t[i] for i in range(d))
        e += 2 * sum(q[(i, j)] for (i, j) in q if t[i] and t[j])
        if e % 4 != fv:
            return False, False, d  # degree above two
    is_real = bool(np.all(im == 0))
    return True, is_real, d


# -------------------------------------------------------------- linear algebra
def rref_fraction(rows, ncols_a):
    """Row-reduce integer rows [a | d] over Q with pivots restricted to the
    first ncols_a columns. Returns (pivot_cols, reduced rows as Fractions)."""
    R = [[Fraction(v) for v in row] for row in rows]
    pivots = []
    prow = 0
    for col in range(ncols_a):
        sel = None
        for i in range(prow, len(R)):
            if R[i][col] != 0:
                sel = i
                break
        if sel is None:
            continue
        R[prow], R[sel] = R[sel], R[prow]
        pv = R[prow][col]
        R[prow] = [v / pv for v in R[prow]]
        for i in range(len(R)):
            if i != prow and R[i][col] != 0:
                fac = R[i][col]
                R[i] = [a - fac * b for a, b in zip(R[i], R[prow])]
        pivots.append(col)
        prow += 1
    return pivots, R


def spanning_test(vectors, m, label):
    """vectors: list of integer arrays (real). Returns dict of results and
    verifies every spanning identity on all 2^m coordinates."""
    r = len(vectors)
    A = np.stack(vectors, axis=1)  # (2^m, r)
    weight = bits_table(m).sum(axis=1)
    D = np.stack([(weight == k).astype(np.int64) for k in range(m + 1)], axis=1)
    M = np.concatenate([A, D], axis=1)
    distinct = {tuple(int(v) for v in row) for row in M}
    rows = sorted(distinct)
    pivots, R = rref_fraction(rows, r)
    rank = len(pivots)
    spanned = []
    max_den = 0
    for k in range(m + 1):
        col = r + k
        # rows with zero A-part must have zero entry in column col
        ok = all(any(row[c] != 0 for c in range(r)) or row[col] == 0 for row in R)
        if not ok or rank != r:
            spanned.append(False)
            continue
        c = [Fraction(0)] * r
        for i, pc in enumerate(pivots):
            c[pc] = R[i][col]
        L = 1
        for v in c:
            L = L * v.denominator // gcd(L, v.denominator)
        N = np.array([int(v * L) for v in c], dtype=object)
        lhs = A.astype(object).dot(N)
        rhs = D[:, k].astype(object) * L
        exact = bool(np.all(lhs == rhs))
        spanned.append(exact)
        max_den = max(max_den, L)
    return {"rank": rank, "r": r, "distinct_rows": len(rows), "spanned": spanned,
            "all_spanned": all(spanned), "max_den": max_den}


# ---------------------------------------------------------------- controls
def controls():
    out = []
    m = 3
    bt = bits_table(m)
    # C1 cubic phase on three qubits: not a stabilizer state
    re = np.where(bt[:, 0] * bt[:, 1] * bt[:, 2] == 1, -1, 1).astype(np.int64)
    ok, _, _ = stabilizer_test(re, np.zeros_like(re))
    out.append(("C1 cubic phase rejected", not ok))
    # C2 Dicke layer delta_{7,1}: support not affine
    m = 7
    w = bits_table(m).sum(axis=1)
    re = (w == 1).astype(np.int64)
    ok, _, _ = stabilizer_test(re, np.zeros_like(re))
    out.append(("C2 Dicke layer rejected", not ok))
    # C3 odd mixed Z_4 term i^(t0 t1) on two qubits: not a stabilizer state
    m = 2
    bt = bits_table(m)
    e = (bt[:, 0] * bt[:, 1]) % 4
    re = np.array([PHASE[int(v)][0] for v in e], dtype=np.int64)
    im = np.array([PHASE[int(v)][1] for v in e], dtype=np.int64)
    ok, _, _ = stabilizer_test(re, im)
    out.append(("C3 odd mixed term rejected", not ok))
    # C4 accepted: graph state with an S phase, complex, on three qubits
    m = 3
    bt = bits_table(m)
    e = (bt[:, 0] + 2 * bt[:, 0] * bt[:, 1] + 2 * bt[:, 1] * bt[:, 2]) % 4
    re = np.array([PHASE[int(v)][0] for v in e], dtype=np.int64)
    im = np.array([PHASE[int(v)][1] for v in e], dtype=np.int64)
    ok, real, d = stabilizer_test(re, im)
    out.append(("C4 S-phased graph state accepted, flagged complex", ok and not real and d == 3))
    # C5 accepted: GHZ on four qubits scaled by -2 (affine support of dim 1)
    m = 4
    re = np.zeros(1 << m, dtype=np.int64)
    re[0] = -2
    re[15] = -2
    ok, real, d = stabilizer_test(re, np.zeros_like(re))
    out.append(("C5 scaled GHZ accepted, real, dim 1", ok and real and d == 1))
    # C6 accepted: unequal magnitudes rejected
    re[15] = -1
    ok, _, _ = stabilizer_test(re, np.zeros_like(re))
    out.append(("C6 unequal magnitudes rejected", not ok))
    return out


def spanning_controls(vectors7):
    out = []
    res = spanning_test(vectors7[1:], 7, "drop")
    out.append(("C7 dropping vector 0 of the m=7 list breaks spanning", not res["all_spanned"]))
    res = spanning_test(vectors7[:-1] + [vectors7[0]], 7, "dup")
    out.append(("C8 duplicating a vector drops the rank below 12", res["rank"] == 11))
    bad = vectors7[0].copy()
    bad[5] = -bad[5] if bad[5] else 1  # flip or set one entry
    res = spanning_test([bad] + vectors7[1:], 7, "flip")
    out.append(("C9 altering one entry of vector 0 breaks spanning", not res["all_spanned"]))
    return out


# -------------------------------------------------------------------- main
def main():
    t_all = time.time()
    all_ok = True
    print("S0332 independent verification, %s" % time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    print("certificate directory: %s" % CERT_DIR)
    results = []
    vectors7 = None
    for m, r in CERTS:
        t0 = time.time()
        path = CERT_DIR / ("certificate_m%d_r%d_real.json" % (m, r))
        raw = path.read_bytes()
        sha = hashlib.sha256(raw).hexdigest()
        cert = json.loads(raw)
        assert cert["n"] == m, (cert["n"], m)
        profile = cert["profile"]
        terms = cert["terms"]
        canon = cert.get("canonical_stabilizers")
        assert len(terms) == r, (len(terms), r)
        vectors = []
        n_stab = n_real = n_match = 0
        dims = []
        for idx, term in enumerate(terms):
            re, im = expand_term(term, profile, m)
            ok, real, d = stabilizer_test(re, im)
            n_stab += ok
            n_real += real
            dims.append(d)
            if canon is not None:
                cre, cim = expand_canonical(canon[idx], m)
                n_match += same_ray((re, im), (cre, cim))
            if not real:
                print("  certificate m=%d term %d is not real" % (m, idx))
            vectors.append(re)
        span = spanning_test(vectors, m, "m%d" % m)
        passed = (n_stab == r and n_real == r and span["rank"] == r and span["all_spanned"]
                  and (canon is None or n_match == r) and sum(profile) == m)
        all_ok &= passed
        dt = time.time() - t0
        print("m=%2d r=%2d profile=%-10s stabilizer %d/%d real %d/%d canonical-match %s "
              "rank %d distinct-rows %d layers %d/%d max-denominator %d dims %s %.2fs %s"
              % (m, r, str(tuple(profile)), n_stab, r, n_real, r,
                 ("%d/%d" % (n_match, r)) if canon is not None else "n/a",
                 span["rank"], span["distinct_rows"], sum(span["spanned"]), m + 1,
                 span["max_den"], sorted(set(dims)), dt, "PASS" if passed else "FAIL"))
        print("      sha256 %s" % sha)
        results.append((m, r, passed))
        if m == 7:
            vectors7 = vectors
    print("controls:")
    ctrl_ok = True
    for name, ok in controls() + spanning_controls(vectors7):
        ctrl_ok &= ok
        print("  %-60s %s" % (name, "ok" if ok else "FAILED"))
    print("consequence: log2(54)/13 = %.5f (S(13) <= 54 with c_sym = inf_m log2 S(m)/m, S0300)"
          % (log2(54) / 13))
    verdict = all_ok and ctrl_ok
    print("VERDICT: %s (%.1fs)" % ("all eight certificates verified, controls behave" if verdict
                                   else "FAILURE, see above", time.time() - t_all))
    sys.exit(0 if verdict else 1)


if __name__ == "__main__":
    main()
