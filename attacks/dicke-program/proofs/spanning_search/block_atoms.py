"""Complete dictionary of block-symmetric stabilizer states for a block profile.

A block profile (b_1, ..., b_t) splits m = sum b_j qubits into consecutive
blocks.  A stabilizer state whose amplitude depends only on the block weights
w_j = |x_{B_j}| is a function on the weight grid W = prod_j {0, ..., b_j}.
Every such state (Notes 2b, 2c, 2d) is given by

  * a mode per block: free (z_j = w_j) or tied (w_j in {0, b_j}, z_j = w_j/b_j);
  * an affine condition on the parity vector (z_j mod 2)_j, written as a list
    of equations [mask, rhs] meaning sum_{j in mask} z_j = rhs (mod 2);
  * a phase i^{sum_j a_j z_j + 2 sum_j c_j C(z_j, 2) + 2 sum_{j<l} e_jl z_j z_l}
    with a_j in Z_4, c_j, e_jl in {0, 1}.

Rays are deduplicated exactly (phase codes normalized at the first support
point).  The enumeration walks the F_2 column space of the phase-feature
matrix restricted to each support, so the cost is proportional to the number
of distinct rays rather than to the number of parameter settings.

Output of ``dictionary(profile, complex_phases)``:
  codes : int8 array (rows x r) with entries in {-1, 0, 1, 2, 3}: -1 outside the
          support, otherwise the exponent k of i^k (so a real dictionary uses
          only 0 and 2);
  terms : list of term dicts in the certificate JSON format of
          proofs/spanning_certificates (keys freeze, modes, parity_equations,
          linear, quadratic, cross);
  rows  : list of weight tuples indexing the grid.
"""
from itertools import combinations, product
from math import comb
import numpy as np


def affine_conditions(t):
    """Every nonempty affine subset of F_2^t, each given by a list of equations."""
    full = frozenset(range(1 << t))
    known = {full: []}
    todo = [full]
    for points in todo:
        for mask in range(1, 1 << t):
            for rhs in (0, 1):
                subset = frozenset(x for x in points if bin(x & mask).count("1") % 2 == rhs)
                if subset and subset not in known:
                    known[subset] = known[points] + [[mask, rhs]]
                    todo.append(subset)
    return list(known.values())


def weight_rows(profile):
    return list(product(*(range(b + 1) for b in profile)))


def row_multiplicities(profile, rows):
    return np.array([np.prod([comb(b, w) for b, w in zip(profile, row)]) for row in rows], dtype=np.int64)


def f2_column_space(F):
    """Basis of the F_2 column space of the 0/1 matrix F (rows x p), returned as
    a list of (column_vector, parameter_vector) pairs, where parameter_vector in
    F_2^p realizes column_vector = F @ parameter_vector (mod 2)."""
    rows, p = F.shape
    basis = []  # (pivot_row, vec, params)
    for c in range(p):
        v = F[:, c].copy()
        prm = np.zeros(p, dtype=np.int8)
        prm[c] = 1
        for piv, bv, bp in basis:
            if v[piv]:
                v ^= bv
                prm ^= bp
        nz = np.flatnonzero(v)
        if len(nz):
            basis.append((int(nz[0]), v, prm))
    return [(v, prm) for _, v, prm in basis]


def dictionary(profile, complex_phases=False):
    profile = list(profile)
    t = len(profile)
    rows = weight_rows(profile)
    W = np.array(rows, dtype=np.int64)  # R x t
    R = len(rows)
    pairs = list(combinations(range(t), 2))
    conditions = affine_conditions(t)
    seen = set()
    codes, terms = [], []
    for modes in product(("free", "tied"), repeat=t):
        Z = W.copy()
        allowed = np.ones(R, dtype=bool)
        for j, mode in enumerate(modes):
            if mode == "tied":
                allowed &= (W[:, j] == 0) | (W[:, j] == profile[j])
                Z[:, j] = (W[:, j] == profile[j]).astype(np.int64)
        for eq in conditions:
            support = allowed.copy()
            for mask, rhs in eq:
                acc = np.zeros(R, dtype=np.int64)
                for j in range(t):
                    if (mask >> j) & 1:
                        acc += Z[:, j]
                support &= (acc % 2) == rhs
            idx = np.flatnonzero(support)
            if not len(idx):
                continue
            Zs = Z[idx]
            # F_2 features of the (-1)-phase: z_j, C(z_j,2), z_j z_l
            feats = [Zs[:, j] % 2 for j in range(t)]
            feats += [(Zs[:, j] * (Zs[:, j] - 1) // 2) % 2 for j in range(t)]
            feats += [(Zs[:, j] * Zs[:, l]) % 2 for j, l in pairs]
            F = np.stack(feats, axis=1).astype(np.int8)
            basis = f2_column_space(F)
            d = len(basis)
            # odd linear parts for the complex dictionary: sum_j a_j z_j, a_j in {0,1}
            odd_choices = list(product((0, 1), repeat=t)) if complex_phases else [(0,) * t]
            for sel in product((0, 1), repeat=d):
                sign = np.zeros(len(idx), dtype=np.int8)
                prm = np.zeros(F.shape[1], dtype=np.int8)
                for s, (v, pv) in zip(sel, basis):
                    if s:
                        sign ^= v
                        prm ^= pv
                for odd in odd_choices:
                    phase = 2 * sign.astype(np.int64)
                    for j in range(t):
                        if odd[j]:
                            phase += Zs[:, j]
                    phase %= 4
                    canon = (phase - phase[0]) % 4
                    full = np.full(R, -1, dtype=np.int8)
                    full[idx] = canon
                    key = full.tobytes()
                    if key in seen:
                        continue
                    seen.add(key)
                    full_phase = np.full(R, -1, dtype=np.int8)
                    full_phase[idx] = phase
                    codes.append(full_phase)
                    linear = [int(2 * prm[j] + odd[j]) for j in range(t)]
                    quadratic = [int(prm[t + j]) for j in range(t)]
                    cross = [[j, l, int(prm[2 * t + k])] for k, (j, l) in enumerate(pairs)]
                    terms.append(dict(freeze=[-1] * t, modes=list(modes), parity_equations=[list(e) for e in eq],
                                      linear=linear, quadratic=quadratic, cross=cross))
    return np.array(codes, dtype=np.int8).T, terms, rows


def codes_to_matrix(codes, real=None):
    """Convert phase codes to a numeric matrix (float for real, complex otherwise)."""
    if real is None:
        real = not np.any((codes == 1) | (codes == 3))
    if real:
        A = np.zeros(codes.shape, dtype=np.float64)
        A[codes == 0] = 1
        A[codes == 2] = -1
        return A
    A = np.zeros(codes.shape, dtype=np.complex128)
    for k, val in enumerate((1, 1j, -1, -1j)):
        A[codes == k] = val
    return A


def targets(profile, rows):
    n = sum(profile)
    return np.array([[1.0 if sum(w) == k else 0.0 for k in range(n + 1)] for w in rows])


def term_vector_from_json(profile, term, rows):
    """Re-expand a term dict on the grid (phase codes), independent of the enumeration."""
    t = len(profile)
    W = np.array(rows, dtype=np.int64)
    R = len(rows)
    modes = term.get("modes", ["free"] * t)
    freeze = term.get("freeze", [-1] * t)
    Z = W.copy()
    support = np.ones(R, dtype=bool)
    for j in range(t):
        if modes[j] == "tied":
            support &= (W[:, j] == 0) | (W[:, j] == profile[j])
            Z[:, j] = (W[:, j] == profile[j]).astype(np.int64)
        if freeze[j] != -1:
            support &= W[:, j] == freeze[j] * profile[j]
    for mask, rhs in term.get("parity_equations", []):
        acc = np.zeros(R, dtype=np.int64)
        for j in range(t):
            if (mask >> j) & 1:
                acc += Z[:, j]
        support &= (acc % 2) == rhs
    expo = np.zeros(R, dtype=np.int64)
    for j in range(t):
        expo += term["linear"][j] * Z[:, j] + 2 * term["quadratic"][j] * (Z[:, j] * (Z[:, j] - 1) // 2)
    for j, l, e in term["cross"]:
        expo += 2 * e * Z[:, j] * Z[:, l]
    out = np.full(R, -1, dtype=np.int8)
    out[support] = expo[support] % 4
    return out


if __name__ == "__main__":
    import sys
    import time
    prof = [int(a) for a in sys.argv[1:]] or [5, 2]
    for cx in (False, True):
        t0 = time.time()
        C, T, rows = dictionary(prof, complex_phases=cx)
        print(prof, "complex" if cx else "real", "rays", C.shape[1], "rows", len(rows), "%.1fs" % (time.time() - t0))
        # self-check: re-expansion from the JSON term reproduces every ray
        bad = 0
        for j in range(C.shape[1]):
            v = term_vector_from_json(prof, T[j], rows)
            if not np.array_equal(v, C[:, j]):
                bad += 1
        print("  re-expansion mismatches:", bad)
