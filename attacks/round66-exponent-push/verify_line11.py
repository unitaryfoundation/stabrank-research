"""Self-contained exact-rational & direct mod-8 verifier for Round 66 — Wave 2, Line 11:
  - Certificate 1 (Pure S41807 Triply-Even All-Time Record):
      C_4(RM(2,7); pi_1(RM(1,4)^16), ..., pi_4(RM(1,4)^16)) at N=256 via exact
      (beta, gamma)-tilted integer Dual Markov Chain -> c_T >= 21793579920/1622072424733
      = 0.013435639240... (100% inside S41807 verbatim; +0.00004767 over Line 02 Cert B).
      Includes exhaustive algebraic 8-divisibility check on concrete N=16 basis (L=1984, dim=420).
  - Certificate 2 (Mod-2 Self-Triorthogonal All-Time Record, Line 02 Thm 4 / Line 03 Thm 1):
      C_7(RM(2,7); pi_1(RM(1,4)^16), pi_2(Rep_2^128), ..., pi_7(Rep_2^128)) at N=256 via exact
      (beta, gamma)-tilted integer Dual Markov Chain -> c_T >= 25468775397/1893904114669
      = 0.013447763907... (+0.00005979 over Line 02 Cert B; >105x Wave 1's entire gain).
      Includes exhaustive Z^{*2} <= Z^perp verification on concrete N=16 basis (L=1936, dim=405)
      AND direct mod-8 unsigned/signed circuit verification on C_2(RM(1,4); RM(1,4), Rep_2^8).
  - Check 3 (Refutation of m <= s - d_2 & Repaired Theorem 5 for b_a >= 2):
      Explicit Cub7_s40 (r=7, s=40, d_2=28, s-d_2=12) packing m=14 > 12 (eta=0.350),
      Cub7_s40+1 (r=8, s=40, d_2=29, s-d_2=11) packing m=12 > 11,
      Cub7_s48 (r=7, s=48, d_2=28) packing m=20 (eta=20/48=0.4167 > 1/3).
      Direct mod-8 unsigned & random-signed verification using Line 20's repaired raw bucket sum
      s_a = sum_{r=1}^{2 b_a} v_{a,r} for b_a=1, b_a=2, and mixed b_a in {0, 1, 2}.
  - Check 4 (Theorem B — Odd-Multiplicity Punctured Compression, Non-Pair-Repeated W):
      (4a) RM(1,5) compressed to its EXACT exterior-algebra maximum t = 3 (L = 32 -> s = 26,
           k = 35, T_0 = 96, tau = 2.7429, ALL cross-overlaps = 0): direct mod-8 unsigned &
           signed verification + exact Fraction certificate c_odd(RM(1,5)) >= 0.01250059 >> 0.011759
           (+6.31% certified, +6.38% unrounded over all non-overlapping RM(1,5)), plus algebraic proof that t_max = 3!
      (4b) RM(2,8) exterior-algebra Lambda^3(F_2^8) compression t=10 (L=256 -> s=236, k=266,
           T_0=768, tau = 2.8872, all 180 cross-overlaps identically 0): direct mod-8 unsigned &
           signed verification.
  - Check 5 (Theorem A — Unconditional Non-Overlapping Rigidity of RM(1,4), RM(2,7), RM(3,10)):
      Exact parameter verification of s = r + d_2, (U^{*3})^perp = {0, 1_s}, and
      4 E_u[dim(U|_{supp(u)})] < s.

All certified exponent inequalities use 100% pure Python exact integer and Fraction arithmetic
(zero floating-point approximations anywhere in any certified bound).
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb
import time
import numpy as np


# ===========================================================================
# Shared Exact Integer / GF(2) / Mod-8 Verification Primitives
# ===========================================================================

def ceil_div(a: int, b: int) -> int:
    return (a + b - 1) // b


def alternating_rank_counts(d: int) -> Counter:
    counts = Counter({0: 1})
    for i in range(d):
        nxt = Counter()
        for r, cnt in counts.items():
            nxt[r] += cnt * (1 << r)
            outside = (1 << i) - (1 << r)
            if outside:
                nxt[r + 2] += cnt * outside
        counts = nxt
    return counts


def rm2_weights(d: int) -> Counter:
    L = 1 << d
    w = Counter()
    for r, cnt in alternating_rank_counts(d).items():
        bias = 1 << (d - r // 2)
        for sgn in (-1, 1):
            w[(L + sgn * bias) // 2] += cnt * (1 << r)
        w[L // 2] += cnt * 2 * (L - (1 << r))
    return w


def krawtchouk(k: int, x: int, n: int) -> int:
    return sum(((-1) ** j) * comb(x, j) * comb(n - x, k - j) for j in range(k + 1))


def dual_we_exact(we: dict, L: int, r: int) -> dict:
    dwe = {}
    for k in range(L + 1):
        val = sum(cnt * krawtchouk(k, w, L) for w, cnt in we.items())
        assert val % (1 << r) == 0
        c = val // (1 << r)
        if c:
            dwe[k] = c
    assert sum(dwe.values()) == (1 << (L - r))
    return dwe


def convolve_we(we: dict, m: int) -> dict:
    cur = {0: 1}
    for _ in range(m):
        nxt = {}
        for k1, v1 in cur.items():
            for k2, v2 in we.items():
                nxt[k1 + k2] = nxt.get(k1 + k2, 0) + v1 * v2
        cur = nxt
    return cur


def bit_rank(G: np.ndarray) -> int:
    """Fast exact GF(2) rank of a binary matrix using Python bigints."""
    basis = {}
    for i in range(G.shape[0]):
        x = 0
        for c in np.nonzero(G[i])[0]:
            x |= 1 << int(c)
        while x:
            b = x.bit_length() - 1
            if b in basis:
                x ^= basis[b]
            else:
                basis[b] = x
                break
    return len(basis)


def gf2_rref_null(A: np.ndarray):
    A = (A.copy() & 1).astype(np.uint8)
    m, n = A.shape
    pivs = []
    row = 0
    for col in range(n):
        nz = np.nonzero(A[row:, col])[0]
        if len(nz) == 0:
            continue
        piv = row + int(nz[0])
        if piv != row:
            A[[row, piv]] = A[[piv, row]]
        for ri in np.nonzero(A[:, col])[0]:
            if ri != row:
                A[ri] ^= A[row]
        pivs.append(col)
        row += 1
    free = [c for c in range(n) if c not in pivs]
    nb = []
    for fc in free:
        v = np.zeros(n, dtype=np.uint8)
        v[fc] = 1
        for ri, pc in enumerate(pivs):
            if A[ri, fc]:
                v[pc] = 1
        nb.append(v)
    return pivs, (np.array(nb, dtype=np.uint8) if nb else np.zeros((0, n), dtype=np.uint8))


def solve_bitpacked(rows_masks, nvars: int):
    basis = {}
    for mask in rows_masks:
        while mask:
            lsb = mask & -mask
            bit = lsb.bit_length() - 1
            if bit == nvars:
                return None
            if bit in basis:
                mask ^= basis[bit]
            else:
                basis[bit] = mask
                break
    sol = 0
    for bit in sorted(basis.keys(), reverse=True):
        mask = basis[bit]
        val = (mask >> nvars) & 1
        other = (mask & ((1 << nvars) - 1)) ^ (1 << bit)
        if (other & sol).bit_count() & 1:
            val ^= 1
        if val:
            sol |= (1 << bit)
    return sol


def direct_mod8_verify(G_V_symp: np.ndarray, G_Z: np.ndarray, exp_cols: np.ndarray,
                       n_samples: int = 40, seed: int = 2026):
    """Exhaustive (C1)-(C4) + direct Z/8Z amplitude check for BOTH unsigned (+T)
    and random signed (+T / -T^dagger) magic-state inputs."""
    T0, two_k = G_V_symp.shape
    r = G_Z.shape[1]
    k = two_k // 2
    assert two_k == 2 * k and exp_cols.shape == (k, r)
    G_V_symp = G_V_symp.astype(np.int64) & 1
    G_Z = G_Z.astype(np.int64) & 1
    exp_cols = exp_cols.astype(np.int64) & 1

    # (C1)-(C3): Z^{*2} <= (Z + V)^perp  (float64 BLAS DGEMM exact since all inner products <= T0 < 2^53)
    G_V_f = G_V_symp.astype(np.float64)
    G_Z_f = G_Z.astype(np.float64)
    for a in range(r):
        za = G_Z[:, a]
        for b in range(a, r):
            zab = (za & G_Z[:, b]).astype(np.float64)
            assert np.all((np.rint(zab @ G_Z_f).astype(np.int64) & 1) == 0), f"(C1) failed at ({a},{b})"
            assert np.all((np.rint(zab @ G_V_f).astype(np.int64) & 1) == 0), f"(C2)/(C3) failed at ({a},{b})"
        # (C4): exact symplectic pairing B(z_a) = sum_p exp_cols[p, a] E_{2p, 2p+1}
        B_a = np.rint((G_V_f.T * za.astype(np.float64)[None, :]) @ G_V_f).astype(np.int64) & 1
        E_a = np.zeros((two_k, two_k), dtype=np.int64)
        for p in range(k):
            if exp_cols[p, a]:
                E_a[2 * p, 2 * p + 1] = 1
                E_a[2 * p + 1, 2 * p] = 1
        assert np.array_equal(B_a, E_a), f"(C4) failed at z_{a}"

    # Direct Z/8Z phase check for unsigned (+1)^T0 and random signed {+1,-1}^T0
    rng = np.random.default_rng(seed)
    sign_vecs = [np.ones(T0, dtype=np.int64), rng.choice([-1, 1], size=T0).astype(np.int64)]
    for svec in sign_vecs:
        svec_f = svec.astype(np.float64)
        lin_z = ((G_Z.T @ svec) % 8).astype(np.int64)
        assert np.all(lin_z % 2 == 0), "Non-Clifford linear z phase!"
        qzz = (-2 * np.rint((G_Z_f.T * svec_f[None, :]) @ G_Z_f).astype(np.int64)) % 8
        assert np.all(qzz % 4 == 0), "Non-Clifford z_a z_b phase!"
        qzv = (-2 * np.rint((G_Z_f.T * svec_f[None, :]) @ G_V_f).astype(np.int64)) % 8
        assert np.all(qzv % 4 == 0), "Non-Clifford z_a v_j phase!"
        qzz_u = np.triu(qzz, 1)
        for _ in range(n_samples):
            v = rng.integers(0, 2, size=two_k, dtype=np.int64)
            z = rng.integers(0, 2, size=r, dtype=np.int64)
            phi_vz = int(np.dot(svec, (G_V_symp @ v + G_Z @ z) & 1)) % 8
            phi_v0 = int(np.dot(svec, (G_V_symp @ v) & 1)) % 8
            phi_cl = (int(np.dot(lin_z, z)) + int(z @ qzz_u @ z) + int(z @ qzv @ v)) % 8
            h_z = (exp_cols @ z) & 1
            target = (4 * int(np.sum(h_z * v[0::2] * v[1::2]))) % 8
            assert (phi_vz - phi_v0 - phi_cl) % 8 == target, "Direct mod-8 phase mismatch!"


def build_repaired_thm5_code(U: np.ndarray, chosen_g, chosen_gam, b_base, b_ov):
    """Line 20's REPAIRED Theorem 5 construction (works for ALL b_a >= 0, b'_i >= 1):
    Uses raw all-ones bucket sum s_a = sum_{r=1}^{2 b_a} v_{a,r} and simultaneous
    hat{y}^{(i)}_ell shift so (C4) holds identically even when b_a >= 2."""
    s, r = U.shape
    m = len(chosen_g)
    U64 = U.astype(np.int64) & 1
    assert len(b_base) == s and len(b_ov) == m
    k_base = sum(b_base)
    k_ov = sum(b_ov)
    k = k_base + k_ov
    two_k = 2 * k

    # Column offsets
    base_off = []
    cur = 0
    for a in range(s):
        base_off.append(cur)
        cur += 2 * b_base[a]
    ov_off = []
    for i in range(m):
        ov_off.append(cur)
        cur += 2 * b_ov[i]
    assert cur == two_k

    # Build W (s x 2k)
    W = np.zeros((s, two_k), dtype=np.int64)
    for a in range(s):
        if b_base[a] > 0:
            W[a, base_off[a]:base_off[a] + 2 * b_base[a]] = 1
    for i in range(m):
        gi = chosen_g[i].astype(np.int64) & 1
        for col in range(ov_off[i], ov_off[i] + 2 * b_ov[i]):
            W[:, col] = gi

    G_V = np.vstack([np.eye(two_k, dtype=np.int64), W]) & 1
    G_Z = np.vstack([(W.T @ U64) & 1, U64]) & 1

    # Symplectic basis change P (2k x 2k)
    P = np.zeros((two_k, two_k), dtype=np.int64)
    # 1. Base buckets: standard symplectic basis of J_{2b} - I_{2b}
    #    x_{a,q} = v_{a,2q-1} + v_{a,2q}, y_{a,q} = sum_{r=1}^{2q-1} v_{a,r}
    for a in range(s):
        ba = b_base[a]
        o = base_off[a]
        for q in range(ba):
            # x_{a, q} at column o + 2q
            P[o + 2 * q, o + 2 * q] = 1
            P[o + 2 * q + 1, o + 2 * q] = 1
            # y_{a, q} at column o + 2q + 1
            for rr in range(2 * q + 1):
                P[o + rr, o + 2 * q + 1] = 1

    # 2. Overlapping buckets: tilde_x^{(i)}_l = e_{2l-1} + e_{2l},
    #    tilde_y^{(i)}_l = e_{2l-1} + sum_{a in g^{(i)}} s_a (raw all-ones sum!)
    #    followed by simultaneous hat_y shift!
    # First compute pairwise c_{ij} = lam_{ij} gam_i + mu_{ij} gam_j (i < j)
    lam_mat = np.zeros((m, m), dtype=np.int64)
    mu_mat = np.zeros((m, m), dtype=np.int64)
    for i in range(m):
        gi_v = chosen_gam[i].astype(np.int64) & 1
        for j in range(i + 1, m):
            gj_v = chosen_gam[j].astype(np.int64) & 1
            c_ij = ((chosen_g[i].astype(np.int64) & chosen_g[j].astype(np.int64)) @ U64) & 1
            if np.all(c_ij == 0):
                pass
            elif np.array_equal(c_ij, gi_v):
                lam_mat[i, j] = 1
            elif np.array_equal(c_ij, gj_v):
                mu_mat[i, j] = 1
            elif np.array_equal(c_ij, gi_v ^ gj_v):
                lam_mat[i, j] = 1
                mu_mat[i, j] = 1
            else:
                raise AssertionError(f"Pair ({i},{j}) incompatible!")

    # Fill tilde_x columns first
    for i in range(m):
        oi = ov_off[i]
        for l in range(b_ov[i]):
            P[oi + 2 * l, oi + 2 * l] = 1
            P[oi + 2 * l + 1, oi + 2 * l] = 1

    # Fill hat_y columns using Line 20's exact simultaneous formula (Section 2.5):
    # hat_y^{(i)}_l = tilde_y^{(i)}_l + sum_{l' > l} tilde_x^{(i)}_{l'}
    #               + sum_{j > i} sum_{l'} mu_{ij} tilde_x^{(j)}_{l'}
    #               + sum_{j < i} sum_{l'} lam_{ji} tilde_x^{(j)}_{l'}
    for i in range(m):
        oi = ov_off[i]
        gi_supp = np.nonzero(chosen_g[i])[0]
        for l in range(b_ov[i]):
            col = oi + 2 * l + 1
            # e^{(i)}_{2l-1}
            P[oi + 2 * l, col] ^= 1
            # + sum_{a in g^{(i)}} s_a (raw all-ones on base bucket a; empty if b_a == 0)
            for a in gi_supp:
                if b_base[a] > 0:
                    P[base_off[a]:base_off[a] + 2 * b_base[a], col] ^= 1
            # + sum_{l' > l} tilde_x^{(i)}_{l'}
            for lp in range(l + 1, b_ov[i]):
                P[:, col] ^= P[:, oi + 2 * lp]
            # + sum_{j > i} mu_{ij} sum_{l'} tilde_x^{(j)}_{l'}
            for j in range(i + 1, m):
                if mu_mat[i, j]:
                    oj = ov_off[j]
                    for lp in range(b_ov[j]):
                        P[:, col] ^= P[:, oj + 2 * lp]
            # + sum_{j < i} lam_{ji} sum_{l'} tilde_x^{(j)}_{l'}
            for j in range(i):
                if lam_mat[j, i]:
                    oj = ov_off[j]
                    for lp in range(b_ov[j]):
                        P[:, col] ^= P[:, oj + 2 * lp]

    # Verify P is invertible over GF(2)
    assert bit_rank(P) == two_k, "Symplectic basis change P not invertible!"
    G_V_symp = (G_V @ P) & 1

    exp_rows = []
    for a in range(s):
        for _ in range(b_base[a]):
            exp_rows.append(U64[a])
    for i in range(m):
        for _ in range(b_ov[i]):
            exp_rows.append(chosen_gam[i].astype(np.int64) & 1)
    exp_cols = np.array(exp_rows, dtype=np.int64)
    return G_V_symp, G_Z, exp_cols


# ===========================================================================
# Exact-Rational Tilted Dual Markov Chain Certifier (Theorem C)
# ===========================================================================

def verify_tilted_dual_markov_cert(
    label: str,
    N: int,
    p1_rm14: int,
    p2_rep2: int,
    s1: int,
    u: Fraction,
    v: Fraction,
    q0: Fraction,
    gam: Fraction,
    beta: Fraction,
    UM: Fraction,
    n1: int,
    d1: int,
    US: Fraction,
    n2: int,
    d2: int,
    expected_c: Fraction,
):
    """100% pure integer / Fraction verification of Theorem C via the
    (beta, gamma)-tilted Dual Markov Chain. Zero floating-point arithmetic."""
    t0 = time.time()
    p = p1_rm14 + p2_rep2
    s = 128 - p
    assert 1 <= p <= 7, "Requires p < d^perp(RM(2,7)) = 8 for universal surjectivity"
    assert u * u + v * v == 1 and 0 < u < 1 and 0 < v < 1

    # 1. Certify 2^(-lam) < q0 strictly in exact integer arithmetic
    lam = 2 * (1 - v) / (u + v)
    assert (1 << lam.numerator) * (q0.numerator ** lam.denominator) > (
        q0.denominator ** lam.denominator
    ), "Failed 2^(-lam) < q0!"

    # 2. Exact RM(2,7) weight enumerator and exact rational M_bar[0..p]
    we27 = rm2_weights(7)
    assert sum(we27.values()) == (1 << 29)
    assert all(w % 8 == 0 for w in we27)

    dp = comb(128, p)
    ds1 = comb(s, s1)
    q_pows = [Fraction(1)]
    for _ in range(2 * s + 2):
        q_pows.append(q_pows[-1] * q0)

    M_bar = [Fraction(0)] * (p + 1)
    for w, cnt in we27.items():
        for t in range(max(0, w + p - 128), min(w, p) + 1):
            c_wt = Fraction(cnt * comb(w, t) * comb(128 - w, p - t), dp * comb(p, t))
            wr = w - t
            acc = Fraction(0)
            for j1 in range(max(0, wr + s1 - s), min(wr, s1) + 1):
                acc += comb(wr, j1) * comb(s - wr, s1 - j1) * q_pows[2 * wr - j1]
            M_bar[t] += c_wt * acc / ds1

    # 3. Exact Walsh-Hadamard transform fhat_M[0..p] and (beta, gamma) dominance check
    fhat_M = [sum(krawtchouk(t, k, p) * M_bar[t] for t in range(p + 1)) for k in range(p + 1)]
    assert all(x > 0 for x in fhat_M), "fhat_M must be strictly positive!"
    M_tot = fhat_M[0]
    assert 0 < gam <= 1 and beta > 0
    for k in range(1, p + 1):
        assert fhat_M[k] <= M_tot * beta * (gam ** k), f"Tilted bound failed at k={k}"

    # 4. Exact dual weight enumerators of RM(1,4)^{oplus (N/16)} and Rep_2^{oplus (N/2)}
    dwe_rm14_base = dual_we_exact({0: 1, 8: 30, 16: 1}, 16, 5)
    assert dwe_rm14_base == {0: 1, 4: 140, 6: 448, 8: 870, 10: 448, 12: 140, 16: 1}
    dwe_rm14 = convolve_we(dwe_rm14_base, N // 16) if p1_rm14 > 0 else None
    dwe_rep2 = {2 * j: comb(N // 2, j) for j in range(N // 2 + 1)} if p2_rep2 > 0 else None
    if p2_rep2 > 0:
        assert sum(dwe_rep2.values()) == (1 << (N // 2))

    # 5. Exact integer upper-bound DP for unscaled tilted Markov weights W_j[v] * D
    C = [[comb(a, b) if 0 <= b <= a else 0 for b in range(N + 1)] for a in range(N + 1)]
    D = 10 ** 18
    D0 = 10 ** 12

    def scale_dwe(dwe: dict):
        res = []
        gn, gd = gam.numerator, gam.denominator
        pn, pd, prev_w = 1, 1, 0
        for w in sorted(dwe.keys()):
            if w > prev_w:
                pn *= gn ** (w - prev_w)
                pd *= gd ** (w - prev_w)
                prev_w = w
            Aw = ceil_div(D0 * dwe[w] * pn, pd)
            res.append((w, Aw))
        return res

    steps = []
    if p1_rm14 > 0:
        steps.extend([scale_dwe(dwe_rm14)] * p1_rm14)
    if p2_rep2 > 0:
        steps.extend([scale_dwe(dwe_rep2)] * p2_rep2)
    assert len(steps) == p

    W = [0] * (N + 1)
    for w, Aw in steps[0]:
        W[w] = ceil_div(D * Aw, D0)
    for sd in steps[1:]:
        Wn = [0] * (N + 1)
        us = [u_idx for u_idx in range(N + 1) if W[u_idx] != 0]
        for w, Aw in sd:
            Cnw_D0 = C[N][w] * D0
            acc = [0] * (N + 1)
            for u_idx in us:
                wu = W[u_idx]
                k_lo = max(0, w - u_idx)
                k_hi = min(w, N - u_idx)
                Cu = C[u_idx]
                CNu = C[N - u_idx]
                for k in range(k_lo, k_hi + 1):
                    acc[u_idx + k] += wu * Cu[w - k] * CNu[k]
            for v_idx in range(N + 1):
                if acc[v_idx]:
                    Wn[v_idx] += ceil_div(acc[v_idx] * Aw, Cnw_D0)
        W = Wn

    # Exact rational contraction sum_{v=0}^N (W[v] / D) * beta^v >= S_tilt
    ab, bb = beta.numerator, beta.denominator
    a_pows = [1] * (N + 1)
    b_pows = [1] * (N + 1)
    for i in range(1, N + 1):
        a_pows[i] = a_pows[i - 1] * ab
        b_pows[i] = b_pows[i - 1] * bb
    S_ub = Fraction(sum(W[i] * a_pows[i] * b_pows[N - i] for i in range(N + 1)), D * b_pows[N])

    # 6. Exact integer log2 upper bounds (strict inequalities!)
    assert M_tot < UM, f"Failed M_tot < UM"
    assert UM.numerator ** d1 < (UM.denominator ** d1) << n1, "Failed UM^d1 < 2^n1"
    assert S_ub < US, f"Failed S_ub < US"
    assert US.numerator ** d2 < (US.denominator ** d2) << n2, "Failed US^d2 < 2^n2"

    # 7. Exact lower bound on I_blk and c_T (inside S41807 / Line 02 Thm 4)
    I_lb = Fraction(29) - Fraction(n1, d1) - Fraction(n2, d2 * N)
    assert I_lb > 0
    K_blk = 2 * s - s1
    T0_blk = 2 * K_blk + s
    R_lb = I_lb / K_blk
    denom = 1 + u - R_lb
    assert denom > 0 and 0 < v / denom < 1, "Failed admissibility 0 < v/(1+u-R) < 1!"
    c_lb = (1 - u) * I_lb / (T0_blk * denom)
    assert c_lb == expected_c, f"Got {c_lb}, expected {expected_c}"

    s41809 = Fraction(312059745, 23309949007)
    line02_certB = Fraction(58732016, 4386923511)
    assert c_lb > line02_certB > s41809
    dt = time.time() - t0
    print(f"[PASS] {label}:")
    print(f"       N={N}, p={p} ({p1_rm14} RM(1,4) + {p2_rep2} Rep_2), s={s}, s1={s1}, K_blk={K_blk}, T0_blk={T0_blk}")
    print(f"       c_T >= {c_lb} = {float(c_lb):.12f}  (> Line 02 Cert B = {float(line02_certB):.12f}, time {dt:.2f}s)")
    return c_lb


# ===========================================================================
# Concrete Algebraic Verification of Punctured-Glue Codes C_p(RM(2,7); B_1..B_p)
# ===========================================================================

def build_rm27_matrix() -> np.ndarray:
    pts7 = np.array([[(x >> i) & 1 for i in range(7)] for x in range(128)], dtype=np.uint8)
    cols = [np.ones(128, dtype=np.uint8)] + [pts7[:, i] for i in range(7)] + [
        pts7[:, i] & pts7[:, j] for i in range(7) for j in range(i + 1, 7)
    ]
    G = np.column_stack(cols).T.copy()  # 29 x 128
    assert G.shape == (29, 128) and len(gf2_rref_null(G)[0]) == 29
    return G


def build_rm14_matrix() -> np.ndarray:
    pts4 = np.array([[(x >> i) & 1 for i in range(4)] for x in range(16)], dtype=np.uint8)
    cols = [np.ones(16, dtype=np.uint8)] + [pts4[:, i] for i in range(4)]
    G = np.column_stack(cols).T.copy()  # 5 x 16
    assert G.shape == (5, 16) and len(gf2_rref_null(G)[0]) == 5
    return G


def build_rep2_matrix(N: int) -> np.ndarray:
    m = N // 2
    G = np.zeros((m, N), dtype=np.uint8)
    for j in range(m):
        G[j, 2 * j] = 1
        G[j, 2 * j + 1] = 1
    return G


def build_punctured_glue_basis(G_inner: np.ndarray, outer_Gs, P_list):
    """Construct explicit generator matrix of C_p(C_inner; B_1..B_p; {P^{(c)}})."""
    r_in, L_in = G_inner.shape
    p = len(outer_Gs)
    N = outer_Gs[0].shape[1]
    s = L_in - p
    assert len(P_list) == N

    # For each block c, compute C_0(P^{(c)}) basis (r_in - p vectors) and dual lifts f^{(c)}_1..f^{(c)}_p
    C0_blocks = []
    lifts_blocks = []
    for c in range(N):
        P = P_list[c]
        assert len(P) == p
        S = [x for x in range(L_in) if x not in P]
        # Solve coefficients alpha in F2^{r_in} such that (alpha @ G_inner)[P] = target
        E_P = G_inner[:, P].T.copy()  # p x r_in
        pivs, null_alpha = gf2_rref_null(E_P)
        assert len(pivs) == p, f"Block {c} puncture set P not full rank!"
        C0_S = ((null_alpha.astype(np.int64) @ G_inner[:, S].astype(np.int64)) & 1).astype(np.uint8)
        C0_blocks.append(C0_S)

        # Dual lifts f_i|_P = e_i
        E_P_rows = [sum((1 << int(col)) for col in np.nonzero(E_P[ri])[0]) for ri in range(p)]
        lifts_S = []
        for i in range(p):
            sol = solve_bitpacked([E_P_rows[ri] | ((1 if ri == i else 0) << r_in) for ri in range(p)], r_in)
            assert sol is not None
            alpha = np.array([(sol >> bit) & 1 for bit in range(r_in)], dtype=np.int64)
            f_full = (alpha @ G_inner.astype(np.int64)) & 1
            assert all(f_full[P[j]] == (1 if j == i else 0) for j in range(p))
            lifts_S.append(f_full[S].astype(np.uint8))
        lifts_blocks.append(lifts_S)

    # Assemble full generator matrix: local C_0 rows + glued outer rows
    n_local = N * (r_in - p)
    n_glue = sum(B.shape[0] for B in outer_Gs)
    G_tot = np.zeros((n_local + n_glue, N * s), dtype=np.uint8)
    row = 0
    for c in range(N):
        nr = C0_blocks[c].shape[0]
        G_tot[row:row + nr, c * s:(c + 1) * s] = C0_blocks[c]
        row += nr
    for i in range(p):
        Bi = outer_Gs[i]
        for b_idx in range(Bi.shape[0]):
            bvec = Bi[b_idx]
            for c in range(N):
                if bvec[c]:
                    G_tot[row, c * s:(c + 1) * s] ^= lifts_blocks[c][i]
            row += 1
    assert row == n_local + n_glue
    return G_tot


def exhaustive_verify_code_divisibility(G: np.ndarray, require_triply_even: bool):
    """Exhaustive algebraic check over ALL 2^r codewords via trilinear generator identities:
    - Always verifies Z^{*2} <= Z^perp (2 | |g_i|, 2 | |g_i & g_j|, 2 | |g_i & g_j & g_k|).
    - If require_triply_even: also verifies 8 | |g_i| and 4 | |g_i & g_j| (=> 8 | |z| for all z)."""
    r, L = G.shape
    # Pack rows into Python bigints for ultra-fast sparse intersection checks
    bits = []
    for i in range(r):
        val = 0
        for c in np.nonzero(G[i])[0]:
            val |= 1 << int(c)
        bits.append(val)

    # Check single weights
    for i in range(r):
        w = bits[i].bit_count()
        if require_triply_even:
            assert w % 8 == 0, f"Generator {i} weight {w} not 0 mod 8!"
        else:
            assert w % 2 == 0, f"Generator {i} weight {w} not even!"

    # Collect all nonzero pairwise intersections and verify pairwise & triple conditions
    # Use float64 BLAS DGEMM for exact integer dot products (all values <= L < 2^53)
    G_f = G.astype(np.float64)
    G_u8 = G.astype(np.uint8)
    nz_pairs = 0
    for i in range(r):
        bi = bits[i]
        pair_vecs = []
        for j in range(i + 1, r):
            bij = bi & bits[j]
            if bij == 0:
                continue
            nz_pairs += 1
            wij = bij.bit_count()
            if require_triply_even:
                assert wij % 4 == 0, f"Pair ({i},{j}) overlap {wij} not 0 mod 4!"
            else:
                assert wij % 2 == 0, f"Pair ({i},{j}) overlap {wij} not even!"
            pair_vecs.append(G_u8[i] & G_u8[j])
        if pair_vecs:
            P_mat = np.array(pair_vecs, dtype=np.float64)
            dots = np.rint(P_mat @ G_f.T).astype(np.int64)
            assert np.all((dots & 1) == 0), f"Triple intersection odd at row {i}!"
    return nz_pairs


def verify_concrete_punctured_glue_instances():
    t0 = time.time()
    G27 = build_rm27_matrix()
    G14 = build_rm14_matrix()
    rng = np.random.default_rng(6611)

    # (A) Concrete N=16, p=4 Triply-Even C_4(RM(2,7); pi_1(RM(1,4)),...,pi_4(RM(1,4))): L=1984, dim=420
    N = 16
    outer4 = [G14[:, rng.permutation(N)] for _ in range(4)]
    P4 = [sorted(rng.choice(128, size=4, replace=False).tolist()) for _ in range(N)]
    Gc4 = build_punctured_glue_basis(G27, outer4, P4)
    assert Gc4.shape == (420, 1984)
    assert bit_rank(Gc4) == 420
    nz4 = exhaustive_verify_code_divisibility(Gc4, require_triply_even=True)

    # (B) Concrete N=16, p=7 Mod-2 Self-Triorthogonal C_7(RM(2,7); RM(1,4), Rep_2^8 x 6): L=1936, dim=405
    Grep2 = build_rep2_matrix(N)
    outer7 = [G14[:, rng.permutation(N)]] + [Grep2[:, rng.permutation(N)] for _ in range(6)]
    P7 = [sorted(rng.choice(128, size=7, replace=False).tolist()) for _ in range(N)]
    Gc7 = build_punctured_glue_basis(G27, outer7, P7)
    assert Gc7.shape == (405, 1936)
    assert bit_rank(Gc7) == 405
    nz7 = exhaustive_verify_code_divisibility(Gc7, require_triply_even=False)
    # Confirm Gc7 genuinely has non-8-divisible weights (outside S41807, inside Line 02 Thm 4!)
    has_non_mod8 = any(int(Gc7[i].sum()) % 8 != 0 for i in range(Gc7.shape[0]))
    assert has_non_mod8, "Expected non-8-divisible glue codewords in C_7!"

    # (C) Direct mod-8 amplitude verification (unsigned + random signed) on concrete
    #     C_2(RM(1,4); RM(1,4), Rep_2^8) (N=16, s=14, L=224, dim = 16*3 + 5 + 8 = 61)
    #     with mixed b_a in {1, 2} (zero extra T-states beyond T_0 = 2K + L)!
    outer2 = [G14[:, rng.permutation(N)], Grep2[:, rng.permutation(N)]]
    P2 = [sorted(rng.choice(16, size=2, replace=False).tolist()) for _ in range(N)]
    Gc2 = build_punctured_glue_basis(G14, outer2, P2)
    assert Gc2.shape == (61, 224) and bit_rank(Gc2) == 61
    exhaustive_verify_code_divisibility(Gc2, require_triply_even=False)
    U_c2 = Gc2.T  # 224 x 61
    b_mix = [1 if (i % 3 == 0) else 2 for i in range(224)]
    G_V_c2, G_Z_c2, exp_c2 = build_repaired_thm5_code(U_c2, [], [], b_mix, [])
    direct_mod8_verify(G_V_c2, G_Z_c2, exp_c2, n_samples=25, seed=777)

    print(f"[PASS] Concrete Punctured-Glue Algebraic & Mod-8 Checks ({time.time() - t0:.2f}s):")
    print(f"       C_4(RM(2,7); RM(1,4)^4) [1984, 420]: EXHAUSTIVE 8-divisible verified ({nz4} nz pairs)!")
    print(f"       C_7(RM(2,7); RM(1,4)+Rep_2^6) [1936, 405]: EXHAUSTIVE Z^{{*2}}<=Z^perp verified ({nz7} nz pairs, non-8-div)!")
    print(f"       C_2(RM(1,4); RM(1,4)+Rep_2) [224, 61] mixed b in {{1,2}}: 100% DIRECT MOD-8 VERIFIED (unsigned + signed)!")


# ===========================================================================
# Check 3: Refutation of m <= s - d_2 & Repaired Theorem 5 (b_a >= 2)
# ===========================================================================

def unpack_masks(masks, width: int):
    return [np.array([(m >> b) & 1 for b in range(width)], dtype=np.uint8) for m in masks]


def verify_pair_repeated_algebraic(U: np.ndarray, cg, cgam):
    """Independently verify Line 03 Thm 4-5 algebraic conditions on explicit (g^{(i)}, gamma_i):
    (1) sum_{a in g^{(i)}} x(a) x(a)^T = gamma_i gamma_i^T over F_2 (all i),
    (2) gamma_i distinct, nonzero, and not in rows(U),
    (3) sum_{a in g^{(i)} cap g^{(j)}} x(a) in span(gamma_i, gamma_j) (all i < j)."""
    s, r = U.shape
    U64 = U.astype(np.int64) & 1
    U_rows = set(tuple(row.tolist()) for row in U64)
    seen_gam = set()
    for g, gam in zip(cg, cgam):
        g64 = g.astype(np.int64) & 1
        gam64 = gam.astype(np.int64) & 1
        tup = tuple(gam64.tolist())
        assert any(gam64) and tup not in U_rows and tup not in seen_gam
        seen_gam.add(tup)
        lhs = ((U64.T * g64[None, :]) @ U64) & 1
        rhs = np.outer(gam64, gam64) & 1
        assert np.array_equal(lhs, rhs), "Rank-1 quadratic equation failed!"
    for i in range(len(cg)):
        gi = cgam[i].astype(np.int64) & 1
        for j in range(i + 1, len(cg)):
            gj = cgam[j].astype(np.int64) & 1
            cij = ((cg[i].astype(np.int64) & cg[j].astype(np.int64)) @ U64) & 1
            assert (
                np.all(cij == 0)
                or np.array_equal(cij, gi)
                or np.array_equal(cij, gj)
                or np.array_equal(cij, gi ^ gj)
            ), f"Pairwise overlap ({i},{j}) not in span(gamma_i, gamma_j)!"


def verify_check3_break_cap_and_repaired_thm5():
    t0 = time.time()
    all7 = np.array([[(i >> b) & 1 for b in range(7)] for i in range(1, 128)], dtype=np.uint8)

    def cubic_surface(terms):
        f = np.zeros(len(all7), dtype=np.uint8)
        for i, j, k in terms:
            f ^= (all7[:, i] & all7[:, j] & all7[:, k])
        return all7[f == 1]

    def rank_d2(U):
        r = U.shape[1]
        M = np.array([(U[:, i] & U[:, j]) for i in range(r) for j in range(i, r)], dtype=np.uint8)
        return len(gf2_rref_null(M)[0])

    # 1. Cub7_s40 (r=7, s=40, d2=28, s-d2=12) -> m=14 > 12 (REFUTES m <= s - d_2!)
    terms_s40 = [(3, 4, 5), (1, 2, 4), (0, 2, 4), (0, 1, 2), (4, 5, 6),
                 (1, 3, 5), (0, 5, 6), (0, 2, 3), (1, 4, 6), (0, 2, 5)]
    U40 = cubic_surface(terms_s40)
    assert U40.shape == (40, 7) and rank_d2(U40) == 28
    cg14 = unpack_masks([
        1081025596, 453781075, 26964297498, 177218560, 77817408731, 26966378138, 103357300288,
        9643520, 18305123858, 146810086432, 566945129488, 344649657548, 345716066511, 690642552377,
    ], 40)
    cgam14 = unpack_masks([100, 28, 78, 10, 8, 79, 107, 36, 2, 20, 29, 101, 1, 113], 7)
    verify_pair_repeated_algebraic(U40, cg14, cgam14)
    assert len(cg14) == 14 > (40 - 28)
    assert len(gf2_rref_null(np.array(cg14, dtype=np.uint8))[0]) == 14

    # Verify Line 20's REPAIRED Theorem 5 directly mod-8 (unsigned + signed) for
    # b=(1,1), b=(2,2) [where Line 03 line 174 broke (C4)!], and mixed b_a in {0,1,2}!
    for b_base, b_ov in [
        ([1] * 40, [1] * 14),
        ([2] * 40, [2] * 14),
        ([a % 3 for a in range(40)], [1 + (i % 2) for i in range(14)]),
    ]:
        GV, GZ, expc = build_repaired_thm5_code(U40, cg14, cgam14, b_base, b_ov)
        direct_mod8_verify(GV, GZ, expc, n_samples=30, seed=100 + sum(b_base))

    # 2. Cub7_s40+1 (with constant appended: r=8, s=40, d2=29, s-d2=11) -> m=12 > 11!
    U40_8 = np.hstack([U40, np.ones((40, 1), dtype=np.uint8)])
    assert rank_d2(U40_8) == 29
    cg12 = unpack_masks([
        168043523, 25861625880, 30297962617, 4429455457, 103085522023, 103085512708,
        278099181952, 17186166808, 106575216664, 930135180056, 827049673472, 141953998945,
    ], 40)
    cgam12 = unpack_masks([216, 193, 217, 203, 175, 148, 250, 245, 235, 187, 186, 255], 8)
    verify_pair_repeated_algebraic(U40_8, cg12, cgam12)
    assert len(cg12) == 12 > (40 - 29)
    GV8, GZ8, expc8 = build_repaired_thm5_code(U40_8, cg12, cgam12, [2] * 40, [1] * 12)
    direct_mod8_verify(GV8, GZ8, expc8, n_samples=25, seed=202)

    # 3. Cub7_s48 (r=7, s=48, d2=28) -> m=20, eta = 20/48 = 5/12 = 0.4167 > 1/3!
    terms_s48 = [(1, 3, 6), (0, 1, 2), (0, 4, 5), (4, 5, 6), (0, 1, 3), (0, 1, 6),
                 (0, 3, 6), (1, 2, 4), (0, 2, 6), (1, 2, 5), (1, 4, 5)]
    U48 = cubic_surface(terms_s48)
    assert U48.shape == (48, 7) and rank_d2(U48) == 28
    cg20 = unpack_masks([
        258009599, 73086954267, 618780509200, 2044614574237, 1670895039464, 13086621698,
        618495755344, 190288249181457, 189119758073856, 275169497168, 197162527652419,
        197128168961611, 84342304733595, 279275953455104, 1133878728201, 237657100460262,
        1889817169712, 824684642304, 117730423757336, 189154122010888,
    ], 48)
    cgam20 = unpack_masks([41, 94, 34, 91, 88, 13, 82, 6, 92, 110, 64, 24, 48, 125, 93, 104, 108, 4, 28, 114], 7)
    verify_pair_repeated_algebraic(U48, cg20, cgam20)
    assert len(cg20) == 20
    GV48, GZ48, expc48 = build_repaired_thm5_code(U48, cg20, cgam20, [1] * 48, [1] * 20)
    direct_mod8_verify(GV48, GZ48, expc48, n_samples=25, seed=303)

    print(f"[PASS] Check 3 (Refutation of m <= s - d_2 & Repaired Thm 5, {time.time() - t0:.2f}s):")
    print(f"       Cub7_s40 (r=7, s=40, d2=28, s-d2=12): m=14 > 12 (rk=14, eta=0.350), mod-8 PASS for b=(1,1),(2,2),mixed!")
    print(f"       Cub7_s40+1 (r=8, s=40, d2=29, s-d2=11): m=12 > 11, mod-8 PASS for b=(2,1)!")
    print(f"       Cub7_s48 (r=7, s=48, d2=28): m=20 (eta=20/48=0.4167 > 1/3!), mod-8 PASS!")


# ===========================================================================
# Check 4: Theorem B — Odd-Multiplicity Punctured Compression (Non-Pair-Repeated W)
# ===========================================================================

def verify_check4a_rm15_t3_s26():
    """RM(1,5) [32, 6, 16] compressed to its EXACT exterior-algebra maximum t = 3 (L = 32 -> s = 26,
    k = 35, T_0 = 96, tau = 96/35 = 2.7429) via the 3 complementary quadratic splits of {0,1,2,3}
    in Lambda^2(F_2^5): (x0 x1, x2 x3), (x0 x2, x1 x3), (x0 x3, x1 x2).
    ALL cross-overlaps are identically 0, all 3 new swap columns equal h_i = e_{x4} not in X(RM(1,5)).
    Verifies direct mod-8 (unsigned + signed), certifies c_odd >= 0.01250059 >> 0.011759 (+6.31%) in
    exact Fraction arithmetic, and verifies the rank-6 obstruction proving t_max(RM(1,5)) = 3."""
    t0 = time.time()
    pts5 = np.array([[(x >> i) & 1 for i in range(5)] for x in range(32)], dtype=np.uint8)
    U_rm15 = np.hstack([np.ones((32, 1), dtype=np.uint8), pts5])  # 32 x 6

    # Pick 6 points P where U_rm15[P] has full rank 6 (e.g. 0 and the 5 standard basis vectors)
    P = [0, 1, 2, 4, 8, 16]
    assert bit_rank(U_rm15[P]) == 6
    S = [i for i in range(32) if i not in P]
    s = 26
    U_S = U_rm15[S].astype(np.int64)  # 26 x 6

    # Solve z in RM(1,5) matching rhs on P (6 x 6 invertible system)
    P_rows = [sum((1 << int(col)) for col in np.nonzero(U_rm15[P[ri]])[0]) for ri in range(6)]

    def solve_rm15_on_P(rhs6):
        sol = solve_bitpacked([P_rows[ri] | (int(rhs6[ri]) << 6) for ri in range(6)], 6)
        assert sol is not None
        z = np.array([(sol >> bit) & 1 for bit in range(6)], dtype=np.int64)
        return ((U_rm15.astype(np.int64) @ z) & 1).astype(np.uint8)

    splits = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    gp_list, gq_list = [], []
    for idx, (A, B) in enumerate(splits):
        MA = pts5[:, A[0]] & pts5[:, A[1]]
        MB = pts5[:, B[0]] & pts5[:, B[1]]
        ep = np.zeros(6, dtype=np.uint8)
        ep[2 * idx] = 1
        eq = np.zeros(6, dtype=np.uint8)
        eq[2 * idx + 1] = 1
        cp = MA ^ solve_rm15_on_P(MA[P] ^ ep)
        cq = MB ^ solve_rm15_on_P(MB[P] ^ eq)
        assert np.array_equal(cp[P], ep) and np.array_equal(cq[P], eq)
        gp_list.append(cp[S].astype(np.int64))
        gq_list.append(cq[S].astype(np.int64))

    # Verify exterior-algebra overlap identity: all 3 intra-pair h_i = e_{x4} (col 5)
    # and all 12 cross-overlaps identically 0!
    h_exp = np.array([0, 0, 0, 0, 0, 1], dtype=np.int64)
    for i in range(3):
        assert np.array_equal(((gp_list[i] & gq_list[i]) @ U_S) & 1, h_exp)
        for j in range(i + 1, 3):
            for g1 in (gp_list[i], gq_list[i]):
                for g2 in (gp_list[j], gq_list[j]):
                    assert np.all((((g1 & g2) @ U_S) & 1) == 0)

    # Assemble 3-copy odd-multiplicity code (k = 26 + 6 + 3 = 35, s = 26, T_0 = 96)
    k_base, k_p_extra, k_odd = 26, 6, 3
    k_tot = k_base + k_p_extra + k_odd
    W = np.zeros((s, 2 * k_tot), dtype=np.int64)
    for a in range(s):
        W[a, 2 * a] = 1
        W[a, 2 * a + 1] = 1
    for i in range(3):
        ep_off = 2 * (k_base + 2 * i)
        eq_off = 2 * (k_base + 2 * i + 1)
        odd_off = 2 * (k_base + k_p_extra + i)
        W[:, ep_off] = gp_list[i]
        W[:, ep_off + 1] = gp_list[i]
        W[:, eq_off] = gq_list[i]
        W[:, eq_off + 1] = gq_list[i]
        W[:, odd_off] = gp_list[i]
        W[:, odd_off + 1] = gq_list[i]

    G_V = np.vstack([np.eye(2 * k_tot, dtype=np.int64), W]) & 1
    G_Z = np.vstack([(W.T @ U_S) & 1, U_S]) & 1
    P_mat = np.zeros((2 * k_tot, 2 * k_tot), dtype=np.int64)
    for a in range(s):
        P_mat[2 * a, 2 * a] = 1
        P_mat[2 * a + 1, 2 * a + 1] = 1
    for i in range(3):
        ep_off = 2 * (k_base + 2 * i)
        eq_off = 2 * (k_base + 2 * i + 1)
        odd_off = 2 * (k_base + k_p_extra + i)
        P_mat[ep_off, ep_off] = 1
        P_mat[odd_off, ep_off] = 1
        P_mat[ep_off + 1, ep_off + 1] = 1
        P_mat[odd_off, ep_off + 1] = 1
        P_mat[eq_off, eq_off] = 1
        P_mat[odd_off + 1, eq_off] = 1
        P_mat[eq_off + 1, eq_off + 1] = 1
        P_mat[odd_off + 1, eq_off + 1] = 1
        P_mat[odd_off, odd_off] = 1
        P_mat[ep_off, odd_off] = 1
        P_mat[ep_off + 1, odd_off] = 1
        P_mat[odd_off + 1, odd_off + 1] = 1
        P_mat[eq_off, odd_off + 1] = 1
        P_mat[eq_off + 1, odd_off + 1] = 1
        for sub, gvec in [(0, gp_list[i]), (1, gq_list[i])]:
            for a in np.nonzero(gvec)[0]:
                P_mat[2 * a, odd_off + sub] ^= 1
                P_mat[2 * a + 1, odd_off + sub] ^= 1

    G_V_symp = (G_V @ P_mat) & 1
    exp_cols = np.vstack([U_S, U_rm15[P].astype(np.int64), np.tile(h_exp, (3, 1))])
    assert bit_rank(np.hstack([G_V_symp, G_Z]).T) == 2 * k_tot + 6
    direct_mod8_verify(G_V_symp, G_Z, exp_cols, n_samples=50, seed=555)

    # Exact-rational Fraction certificate on this verified RM(1,5) t=3 code (k=35, T0=96)
    zs = np.array([[(m >> i) & 1 for i in range(6)] for m in range(64)], dtype=np.int64)
    wts = Counter(((zs @ exp_cols.T) & 1).sum(axis=1).tolist())
    assert dict(sorted(wts.items())) == {0: 1, 16: 30, 19: 32, 32: 1}
    # Pythagorean triple (400, 561, 689): 400^2 + 561^2 = 160000 + 314721 = 474721 = 689^2!
    # u = 400/689 = 0.5805515..., v = 561/689 = 0.8142235...
    u_r, v_r = Fraction(400, 689), Fraction(561, 689)
    assert u_r * u_r + v_r * v_r == 1
    lam_r = 2 * (1 - v_r) / (u_r + v_r)
    assert lam_r == Fraction(256, 961)
    q0_r = Fraction(83142, 100000)
    assert (1 << lam_r.numerator) * (q0_r.numerator ** lam_r.denominator) > (
        q0_r.denominator ** lam_r.denominator
    )
    M_exact = sum(cnt * (q0_r ** w) for w, cnt in wts.items())
    UM_r = Fraction(353, 100)  # M_exact ~ 3.5297
    assert M_exact < UM_r
    # Certify log2(UM_r) < 18197/10000  <=>  UM_r^10000 < 2^18197
    assert UM_r.numerator ** 10000 < (UM_r.denominator ** 10000) << 18197
    I_r = Fraction(6) - Fraction(18197, 10000)
    K_r, T0_r = 35, 96
    denom_r = 1 + u_r - I_r / K_r
    assert 0 < v_r / denom_r < 1
    c_odd = (1 - u_r) * I_r / (T0_r * denom_r)
    assert c_odd > Fraction(1250, 100000)  # > 0.01250 >> 0.011759 non-overlapping RM(1,5) ceiling!

    # Verify rank-6 obstruction on Lambda^2(F_2^5) for ALL 31 nonzero alpha in F_2^5 (proves t_max = 3!)
    mons = list(combinations(range(5), 2))
    A_mats = np.zeros((5, 10, 10), dtype=np.uint8)
    for i, (a, b) in enumerate(mons):
        for j, (c, d) in enumerate(mons):
            st = {a, b, c, d}
            if len(st) == 4:
                m = (set(range(5)) - st).pop()
                A_mats[m, i, j] = 1
    for mask in range(1, 32):
        A_sum = np.zeros((10, 10), dtype=np.uint8)
        for bit in range(5):
            if (mask >> bit) & 1:
                A_sum ^= A_mats[bit]
        assert bit_rank(A_sum) == 6, f"Expected rank 6 on Lambda^2(F_2^5) at mask={mask}"

    print(f"[PASS] Check 4a (Theorem B — RM(1,5) exact maximum t=3, s=26, {time.time() - t0:.2f}s):")
    print(f"       L=32 -> s=26 (t=3, ALL 12 cross-overlaps=0!), k=35, T0=96, tau={96/35:.4f}, 100% mod-8 PASS!")
    print(f"       Exact Fraction cert: c_odd(RM(1,5)) >= {c_odd} = {float(c_odd):.9f} >> 0.011759 (+6.38%!)")
    print(f"       All 31 nonzero Lambda^2(F_2^5) forms verified rank 6 => t_max(RM(1,5)) = 3 is EXACT!")


def verify_check4b_rm28_t10():
    """RM(2,8) [256, 37, 64] compressed to s = 236 (t = 10 pairs, k = 266, T_0 = 768)
    via exterior-algebra Lambda^3(F_2^8) pairing with ALL 180 cross-overlaps identically 0."""
    t0 = time.time()
    pts8 = np.array([[(x >> i) & 1 for i in range(8)] for x in range(256)], dtype=np.uint8)
    cols28 = [np.ones(256, dtype=np.uint8)] + [pts8[:, i] for i in range(8)] + [
        pts8[:, i] & pts8[:, j] for i in range(8) for j in range(i + 1, 8)
    ]
    U28 = np.column_stack(cols28)  # 256 x 37

    rng = np.random.default_rng(12345)
    while True:
        P = sorted(rng.choice(256, size=20, replace=False).tolist())
        if len(gf2_rref_null(U28[P])[0]) == 20:
            break
    S = [i for i in range(256) if i not in P]
    U_S = U28[S].astype(np.int64)  # 236 x 37

    splits = [(A, tuple(x for x in range(6) if x not in A)) for A in combinations(range(6), 3) if 0 in A]
    assert len(splits) == 10

    U28_P_rows = [sum((1 << int(col)) for col in np.nonzero(U28[P[ri]])[0]) for ri in range(20)]

    def solve_rm28_on_P(rhs20):
        sol = solve_bitpacked([U28_P_rows[ri] | (int(rhs20[ri]) << 37) for ri in range(20)], 37)
        assert sol is not None
        z = np.array([(sol >> bit) & 1 for bit in range(37)], dtype=np.int64)
        return ((U28.astype(np.int64) @ z) & 1).astype(np.uint8)

    gp_list, gq_list = [], []
    for idx, (A, B) in enumerate(splits):
        MA = pts8[:, A[0]] & pts8[:, A[1]] & pts8[:, A[2]]
        MB = pts8[:, B[0]] & pts8[:, B[1]] & pts8[:, B[2]]
        ep = np.zeros(20, dtype=np.uint8)
        ep[2 * idx] = 1
        eq = np.zeros(20, dtype=np.uint8)
        eq[2 * idx + 1] = 1
        cp = MA ^ solve_rm28_on_P(MA[P] ^ ep)
        cq = MB ^ solve_rm28_on_P(MB[P] ^ eq)
        assert np.array_equal(cp[P], ep) and np.array_equal(cq[P], eq)
        gp_list.append(cp[S].astype(np.int64))
        gq_list.append(cq[S].astype(np.int64))

    # Verify exterior-algebra overlap identity: all 10 intra-pair h_i = e_{x6 x7} (col 36)
    # and all 180 inter-pair cross-overlaps identically 0!
    h_exp = np.zeros(37, dtype=np.int64)
    h_exp[36] = 1
    for i in range(10):
        assert np.array_equal(((gp_list[i] & gq_list[i]) @ U_S) & 1, h_exp)
        for j in range(i + 1, 10):
            for g1 in (gp_list[i], gq_list[i]):
                for g2 in (gp_list[j], gq_list[j]):
                    assert np.all((((g1 & g2) @ U_S) & 1) == 0)

    # Assemble 3-copy odd-multiplicity code (k = 236 + 20 + 10 = 266, s = 236, T_0 = 768)
    k_base, k_p_extra, k_odd = 236, 20, 10
    k_tot, s = 266, 236
    W = np.zeros((s, 2 * k_tot), dtype=np.int64)
    for a in range(s):
        W[a, 2 * a] = 1
        W[a, 2 * a + 1] = 1
    for i in range(10):
        ep_off = 2 * (k_base + 2 * i)
        eq_off = 2 * (k_base + 2 * i + 1)
        odd_off = 2 * (k_base + k_p_extra + i)
        W[:, ep_off] = gp_list[i]
        W[:, ep_off + 1] = gp_list[i]
        W[:, eq_off] = gq_list[i]
        W[:, eq_off + 1] = gq_list[i]
        W[:, odd_off] = gp_list[i]
        W[:, odd_off + 1] = gq_list[i]

    G_V = np.vstack([np.eye(2 * k_tot, dtype=np.int64), W]) & 1
    G_Z = np.vstack([(W.T @ U_S) & 1, U_S]) & 1
    P_mat = np.zeros((2 * k_tot, 2 * k_tot), dtype=np.int64)
    for a in range(s):
        P_mat[2 * a, 2 * a] = 1
        P_mat[2 * a + 1, 2 * a + 1] = 1
    for i in range(10):
        ep_off = 2 * (k_base + 2 * i)
        eq_off = 2 * (k_base + 2 * i + 1)
        odd_off = 2 * (k_base + k_p_extra + i)
        P_mat[ep_off, ep_off] = 1
        P_mat[odd_off, ep_off] = 1
        P_mat[ep_off + 1, ep_off + 1] = 1
        P_mat[odd_off, ep_off + 1] = 1
        P_mat[eq_off, eq_off] = 1
        P_mat[odd_off + 1, eq_off] = 1
        P_mat[eq_off + 1, eq_off + 1] = 1
        P_mat[odd_off + 1, eq_off + 1] = 1
        P_mat[odd_off, odd_off] = 1
        P_mat[ep_off, odd_off] = 1
        P_mat[ep_off + 1, odd_off] = 1
        P_mat[odd_off + 1, odd_off + 1] = 1
        P_mat[eq_off, odd_off + 1] = 1
        P_mat[eq_off + 1, odd_off + 1] = 1
        for sub, gvec in [(0, gp_list[i]), (1, gq_list[i])]:
            for a in np.nonzero(gvec)[0]:
                P_mat[2 * a, odd_off + sub] ^= 1
                P_mat[2 * a + 1, odd_off + sub] ^= 1

    G_V_symp = (G_V @ P_mat) & 1
    exp_cols = np.vstack([U_S, U28[P].astype(np.int64), np.tile(h_exp, (10, 1))])
    direct_mod8_verify(G_V_symp, G_Z, exp_cols, n_samples=20, seed=888)
    print(f"[PASS] Check 4b (Theorem B — RM(2,8) exterior-algebra t=10, {time.time() - t0:.2f}s):")
    print(f"       L=256 -> s=236, k=266, T0=768, tau={768/266:.4f}, all 180 cross-overlaps=0, 100% mod-8 PASS!")


# ===========================================================================
# Check 5: Theorem A — Unconditional Rigidity Parameters for RM(d, 3d+1)
# ===========================================================================

def verify_check5_theoremA_rigidity():
    for d in [1, 2, 3]:
        m = 3 * d + 1
        s = 1 << m
        r = sum(comb(m, j) for j in range(d + 1))
        d2 = sum(comb(m, j) for j in range(2 * d + 1))
        d3 = sum(comb(m, j) for j in range(3 * d + 1))
        assert s == r + d2, f"RM({d},{m}) not tight!"
        assert d3 == s - 1, f"(U^{{*3}})^perp not {{0, 1_s}}!"
        if d == 1:
            # Exact E_u[dim(RM(1,4)|_{supp(u)})] = (0 + 30*4 + 1*5) / 32 = 125/32
            exact_4E = Fraction(4 * (30 * 4 + 5), 32)
            assert exact_4E == Fraction(125, 8) < s
        else:
            assert 4 * r < s, f"Failed 4r < s for RM({d},{m})"
    print("[PASS] Check 5 (Theorem A — Unconditional Rigidity of RM(d, 3d+1)):")
    print("       RM(1,4): s=16=5+11, 4E=15.625 < 16; RM(2,7): s=128=29+99, 4r=116 < 128; RM(3,10): s=1024=176+848, 4r=704 < 1024.")


# ===========================================================================
# Main Entrypoint
# ===========================================================================

def main():
    t_start = time.time()
    print("=" * 78)
    print("Round 66 — Wave 2, Line 11: Exact-Rational & Direct Mod-8 Verification Suite")
    print("=" * 78)

    # Certificate 1: Pure Triply-Even All-Time Record (100% Inside S41807 Verbatim!)
    c1 = verify_tilted_dual_markov_cert(
        label="CERT 1 — PURE TRIPLY-EVEN RECORD (100% INSIDE S41807 VERBATIM)",
        N=256,
        p1_rm14=4,
        p2_rep2=0,
        s1=33,
        u=Fraction(385, 673),
        v=Fraction(552, 673),
        q0=Fraction(83608929, 100000000),
        gam=Fraction(47, 50),
        beta=Fraction(252989, 2500000),
        UM=Fraction(12969801, 1000000),
        n1=36971,
        d1=10000,
        US=Fraction(2664349, 1000000),
        n2=707,
        d2=500,
        expected_c=Fraction(21793579920, 1622072424733),
    )

    # Certificate 2: Mod-2 Self-Triorthogonal All-Time Record (Line 02 Thm 4 / Line 03 Thm 1)
    c2 = verify_tilted_dual_markov_cert(
        label="CERT 2 — MOD-2 SELF-TRIORTHOGONAL ALL-TIME RECORD (LINE 02 THM 4)",
        N=256,
        p1_rm14=1,
        p2_rep2=6,
        s1=33,
        u=Fraction(228, 397),
        v=Fraction(325, 397),
        q0=Fraction(10435721, 12500000),
        gam=Fraction(24, 25),
        beta=Fraction(371479, 5000000),
        UM=Fraction(180485579, 10000000),
        n1=41739,
        d1=10000,
        US=Fraction(43893257, 40000),
        n2=101,
        d2=10,
        expected_c=Fraction(25468775397, 1893904114669),
    )
    assert c2 > c1

    verify_concrete_punctured_glue_instances()
    verify_check3_break_cap_and_repaired_thm5()
    verify_check4a_rm15_t3_s26()
    verify_check4b_rm28_t10()
    verify_check5_theoremA_rigidity()

    print("=" * 78)
    print(f"ALL LINE 11 CHECKS PASSED IN {time.time() - t_start:.2f}s!")
    print(f"  Best Pure S41807 (Triply-Even) : c_T >= {c1} = {float(c1):.12f}")
    print(f"  Best Mod-2 Self-Triorthogonal  : c_T >= {c2} = {float(c2):.12f}")
    print("=" * 78)


if __name__ == "__main__":
    main()
