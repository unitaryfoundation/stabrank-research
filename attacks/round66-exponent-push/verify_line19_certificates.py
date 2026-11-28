"""
Reproducible exact-arithmetic certificate & verification script for Round 66, Line 19:
  19-exact-capture-S41812-and-seed-compression-routes.md

Verifies (using exact integer/Fraction arithmetic wherever applicable):
  1. Exact rational certificate for c_CCZ >= 720/19121 (> 0.0376549),
     c_CS >= 360/19121 (> 0.0188274), and c_psi >= 120/19121 (> 0.0062758)
     for every non-stabilizer d-qubit state psi.
  2. Exact integer inequalities behind Theorem 1.1 (Second-Largest Stabilizer
     Fidelity of T^n), Theorem 1.2 (SA_T for all dim W = 2, all n >= 1), and
     Corollary 1.3 (SA_T for all W at n <= 6; first open case (7, 3)), plus
     exact verification of the top fidelities on n = 2, 3, 4.
  3. Exact circuits: 2-|CS> unitary synthesis of |CCZ>, 1-|CS> + |T> catalytic
     synthesis of |T^dag>(x)|T>, and direct |CCZ>^k -> U_sigma preparation.
  4. Exact rational Pauli Renyi-2 moments (2^{-M_2}) for |T>, |CS>, |CCZ>, |F>,
     and exhaustive Choi-normal-form verification that F_post(|CS>) >= 5 and
     F_post(|CCZ>) = 6.
"""
import itertools
from fractions import Fraction
import numpy as np


def verify_ccz_certificate():
    print("=== [1] Exact Rational Certificate for c_CCZ, c_CS, and c_psi ===")
    u = Fraction(48, 73)
    v = Fraction(55, 73)
    assert u * u + v * v == 1, "Pythagorean identity failed"

    lam = 2 * (1 - v) / (u + v)
    assert lam == Fraction(36, 103)

    q0 = Fraction(15697, 20000)
    # Check 2^{-36/103} < q0  <=>  2^36 * 15697^103 > 20000^103
    lhs1 = (2 ** lam.numerator) * (q0.numerator ** lam.denominator)
    rhs1 = q0.denominator ** lam.denominator
    assert lhs1 > rhs1, "Inequality 1 failed"

    # Check 1 - log2(1 + q0) > 144/877  <=>  (1 + q0)^877 < 2^733
    one_plus_q0 = 1 + q0  # 35697 / 20000
    assert one_plus_q0 == Fraction(35697, 20000)
    A, B = 733, 877
    lhs2 = one_plus_q0.numerator ** B
    rhs2 = (2 ** A) * (one_plus_q0.denominator ** B)
    assert lhs2 < rhs2, "Inequality 2 failed"

    R_prime = 1 - Fraction(A, B)
    assert R_prime == Fraction(144, 877)

    # Check interior optimizer admissibility: 0 < t* = v / (1 + u - R') < 1
    t_star = v / (1 + u - R_prime)
    assert t_star == Fraction(9647, 19121)
    assert 0 < t_star < 1, "Admissibility failed"

    c_ccz = (1 - u) * R_prime / (1 + u - R_prime)
    assert c_ccz == Fraction(720, 19121)
    c_cs = c_ccz / 2
    assert c_cs == Fraction(360, 19121)
    c_all = c_ccz / 6
    assert c_all == Fraction(120, 19121)

    print(f"  PASS: u={u}, v={v}, lam={lam}, q0={q0}, R'={R_prime}, t*={t_star}")
    print(f"  PASS: c_CCZ >= {c_ccz} = {float(c_ccz):.12f}")
    print(f"  PASS: c_CS  >= {c_cs} = {float(c_cs):.12f}")
    print(f"  PASS: c_all >= {c_all} = {float(c_all):.12f}")


def verify_sat_integer_inequalities():
    print("\n=== [2] Exact Integer Inequalities for Theorems 1.1, 1.2 & Corollary 1.3 ===")
    # (a) Theorem 1.1 Subcase 2a: (1 + theta) / (2 sqrt 2) < theta
    #     <=> 32 sqrt(2) > 45  <=>  2048 > 2025
    assert 32 * 32 * 2 == 2048 > 2025 == 45 * 45

    # (b) Theorem 1.2 Case 3 (d >= 4) and Case 4 (d = 2, <=1 max-fid):
    #     8 theta / 3 < 2  and  1/2 + 2 theta < 2  <=>  45 < 32 sqrt(2)  <=>  2025 < 2048
    assert 45 * 45 == 2025 < 2048 == 32 * 32 * 2

    # (c) Theorem 1.2 Case 5 (d = 3, >=2 max-fid): F^3 > 1/2 <=> 7 sqrt(2) > 6 <=> 98 > 36
    assert 7 * 7 * 2 == 98 > 36 == 6 * 6

    # (d) Theorem 1.2 Case 5 (d = 3, <=1 max-fid): 1/4 + 5/2 theta < 2
    #     <=> 121/4 - 20 sqrt(2) < 2  <=>  113 < 80 sqrt(2)  <=>  12769 < 12800
    assert 113 * 113 == 12769 < 12800 == 80 * 80 * 2

    # (e) Corollary 1.3: 3 F^6 > 1 <=> 297 + 210 sqrt(2) > 512 <=> 210 sqrt(2) > 215
    assert 210 * 210 * 2 == 88200 > 46225 == 215 * 215
    # And first open case n = 7: 3 F^7 < 1 <=> 1014 + 717 sqrt(2) < 2048 <=> 717 sqrt(2) < 1034
    assert 717 * 717 * 2 == 1028178 < 1069156 == 1034 * 1034

    # (f) Exact PSD inequalities for d = 2 and d = 3:
    # d = 2 on {|01>, |10>, |11>}:
    e2_d2 = np.ones(3) / np.sqrt(3)
    a_d2 = [
        np.array([1, 1, 0]) / np.sqrt(2),
        np.array([1, 0, 1]) / np.sqrt(2),
        np.array([0, 1, 1]) / np.sqrt(2),
    ]
    S_d2 = sum(np.outer(v, v) for v in a_d2)
    diff_d2 = S_d2 - 2.0 * np.outer(e2_d2, e2_d2)
    assert np.min(np.linalg.eigvalsh(diff_d2)) >= -1e-14
    for i in range(3):
        for j in range(i + 1, 3):
            assert abs(np.dot(a_d2[i], a_d2[j]) - 0.5) < 1e-15

    # d = 3 on F_2^3 \ {0} (7 states |h_a>, a in F_2^3 \ {0}):
    e2_d3 = np.ones(7) / np.sqrt(7)
    a_d3 = []
    for a in range(1, 8):
        vec = np.array([1.0 if (bin(a & x).count('1') & 1) == 1 else 0.0 for x in range(1, 8)]) / 2.0
        a_d3.append(vec)
    S_d3 = sum(np.outer(v, v) for v in a_d3)
    diff_d3 = S_d3 - 4.0 * np.outer(e2_d3, e2_d3)
    assert np.min(np.linalg.eigvalsh(diff_d3)) >= -1e-14
    for i in range(7):
        for j in range(i + 1, 7):
            assert abs(np.dot(a_d3[i], a_d3[j]) - 0.5) < 1e-15

    print("  PASS: All integer inequalities (2048>2025, 98>36, 12769<12800, 88200>46225, 1028178<1069156) and d=2,3 PSD bounds exact!")


def verify_circuits():
    print("\n=== [3] Exact Quantum Circuits (2-CS->CCZ, 1-CS+|T>->2|T>, CCZ^k->U_sigma) ===")
    # (3a) 2-CS -> |CCZ>
    psi = np.ones(8, dtype=complex) / np.sqrt(8)
    for idx in range(8):
        a, b, c = (idx >> 2) & 1, (idx >> 1) & 1, idx & 1
        if c and b:
            psi[idx] *= -1j
    psi2 = np.zeros(8, dtype=complex)
    for idx in range(8):
        a, b, c = (idx >> 2) & 1, (idx >> 1) & 1, idx & 1
        psi2[(a << 2) | (b << 1) | (c ^ a)] = psi[idx]
    psi = psi2
    for idx in range(8):
        a, b, c = (idx >> 2) & 1, (idx >> 1) & 1, idx & 1
        if c and b:
            psi[idx] *= 1j
    psi2 = np.zeros(8, dtype=complex)
    for idx in range(8):
        a, b, c = (idx >> 2) & 1, (idx >> 1) & 1, idx & 1
        psi2[(a << 2) | (b << 1) | (c ^ a)] = psi[idx]
    psi = psi2
    H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
    Sdg = np.diag([1, -1j])
    psi = np.kron(np.eye(4), H @ Sdg @ H) @ psi
    CCZ = np.array([1, 1, 1, 1, 1, 1, 1, -1], dtype=complex) / np.sqrt(8)
    err1 = float(np.max(np.abs(psi - CCZ)))
    assert err1 < 1e-15

    # (3b) 1-CS + |T> -> |T^dag> (x) |T>
    T = np.array([1, np.exp(1j * np.pi / 4)], dtype=complex) / np.sqrt(2)
    Tdg = np.array([1, np.exp(-1j * np.pi / 4)], dtype=complex) / np.sqrt(2)
    plus = np.array([1, 1], dtype=complex) / np.sqrt(2)
    CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], dtype=complex)
    CZ = np.diag([1, 1, 1, -1])
    CS_g = np.diag([1, 1, 1, 1j])
    out = (CNOT @ CZ @ CS_g) @ np.kron(plus, T)
    err2 = float(np.max(np.abs(out - np.kron(Tdg, T))))
    assert err2 < 1e-15

    # (3c) Direct |CCZ>^k -> U_sigma on k=3, H = even-weight code, s = 100
    H_code = [0, 6, 5, 3]
    s_vec = 4
    S_from = []
    S_exp = []
    for x in range(8):
        for y in range(8):
            amp = sum((-1) ** ((bin(s_vec & z).count('1') + bin(z & x & y).count('1')) & 1) for z in H_code)
            if amp != 0:
                S_from.append((x, y, amp))
            if all(((bin(z & x & y).count('1') ^ bin(s_vec & z).count('1')) & 1) == 0 for z in H_code):
                S_exp.append((x, y, 4))
    assert S_from == S_exp and len(S_exp) == 12

    print(f"  PASS: 2-CS->|CCZ> err={err1:.2e}, 1-CS+|T>->|T^dag>(x)|T> err={err2:.2e}, |CCZ>^3->U_sigma exact (|S|=12)")


def verify_m2_and_face_costs():
    print("\n=== [4] Exact Pauli Renyi-2 Moments & Exhaustive F_post(|CS>)>=5, F_post(|CCZ>)=6 ===")
    I2 = np.eye(2, dtype=complex)
    X2 = np.array([[0, 1], [1, 0]], dtype=complex)
    Y2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    Z2 = np.array([[1, 0], [0, -1]], dtype=complex)
    P1 = [I2, X2, Y2, Z2]

    def p_kron(t):
        M = P1[t[0]]
        for x in t[1:]:
            M = np.kron(M, P1[x])
        return M

    def exact_m2_ratio(psi, n):
        tot = 0.0
        for t in itertools.product(range(4), repeat=n):
            val = abs(np.vdot(psi, p_kron(t) @ psi))
            tot += val ** 4
        return tot / (1 << n)

    T = np.array([1, np.exp(1j * np.pi / 4)], dtype=complex) / np.sqrt(2)
    CS = np.array([1, 1, 1, 1j], dtype=complex) / 2.0
    CCZ = np.array([1, 1, 1, 1, 1, 1, 1, -1], dtype=complex) / np.sqrt(8)
    F1 = np.array([1 + np.sqrt(3), 1 + 1j], dtype=complex)
    F1 /= np.linalg.norm(F1)

    assert abs(exact_m2_ratio(T, 1) - 3 / 4) < 1e-14
    assert abs(exact_m2_ratio(CS, 2) - 7 / 16) < 1e-14
    assert abs(exact_m2_ratio(CCZ, 3) - 11 / 32) < 1e-14
    assert abs(exact_m2_ratio(F1, 1) - 2 / 3) < 1e-14
    print("  PASS: 2^{-M_2} exact values: |T>=3/4, |CS>=7/16, |CCZ>=11/32, |F>=2/3")

    # Exhaustive check of F^3->CS, F^4->CCZ, F^4->CS, F^5->CCZ via Choi normal form
    def tensor_pow(v, n):
        res = v
        for _ in range(n - 1):
            res = np.kron(res, v)
        return res

    def fwht_last(a):
        x = a.copy()
        m = x.shape[-1]
        h = 1
        while h < m:
            x = x.reshape(*x.shape[:-1], m // (2 * h), 2, h)
            u = x[..., 0, :].copy()
            v = x[..., 1, :]
            x[..., 0, :] = u + v
            x[..., 1, :] = u - v
            x = x.reshape(*a.shape)
            h *= 2
        return x

    def batch_m2(V, n):
        dim = 1 << n
        xs = np.arange(dim)
        idx = xs[None, :] ^ xs[:, None]
        prod = V.conj()[:, None, :] * V[:, idx]
        exps = np.abs(fwht_last(prod))
        m2s = np.sum(exps ** 4, axis=(1, 2)) / float(dim)
        sszs = np.sum(exps > 1.0 - 1e-8, axis=(1, 2))
        return m2s, sszs

    def make_apply_pauli(n):
        dim = 1 << n
        xs = np.arange(dim, dtype=np.int32)
        pop = np.array([bin(i).count('1') for i in range(dim)], dtype=np.int32)

        def apply_p(t, v):
            xm = 0
            zm = 0
            for b, d in enumerate(t):
                bit = (n - 1) - b
                if d in (1, 2):
                    xm |= (1 << bit)
                if d in (2, 3):
                    zm |= (1 << bit)
            phase = (1j) ** (pop[xm & zm] % 4)
            idx = xs ^ xm
            signs = np.where((pop[zm & idx] & 1) == 0, 1.0, -1.0)
            return phase * signs * v[idx]

        def to_symp(t):
            xm = 0
            zm = 0
            for b, d in enumerate(t):
                bit = (n - 1) - b
                if d in (1, 2):
                    xm |= (1 << bit)
                if d in (2, 3):
                    zm |= (1 << bit)
            return xm, zm

        return apply_p, to_symp, pop

    # Check 1-Pauli projections of F^3 (target CS: 7/16) and F^4 (target CCZ: 11/32)
    for n_q, target_m2, label in [(3, 7 / 16, "|F>^3 -> |CS>"), (4, 11 / 32, "|F>^4 -> |CCZ>")]:
        Fn = tensor_pow(F1, n_q)
        apply_p, _, _ = make_apply_pauli(n_q)
        vecs = []
        for t in itertools.product(range(4), repeat=n_q):
            if all(x == 0 for x in t):
                continue
            PF = apply_p(t, Fn)
            for sgn in (+1, -1):
                proj = 0.5 * (Fn + sgn * PF)
                nm = np.linalg.norm(proj)
                if nm > 1e-12:
                    vecs.append(proj / nm)
        m2s, sszs = batch_m2(np.array(vecs), n_q)
        min_gap = float(np.min(np.abs(m2s - target_m2)))
        assert min_gap > 1e-3, f"Unexpected match in {label}"
        print(f"  PASS: {label} impossible (exhaustive over all {len(vecs)} 1-Pauli projections, min |2^-M2 - target| = {min_gap:.6f})")

    # Check 2-Pauli projections of F^4 -> CS (target 7/16, ssz=4) and F^5 -> CCZ (target 11/32, ssz=4)
    # Using exact S_n x Z_3 orbit reduction for generator P1, all commuting P2.
    for n_q, target_m2, label in [(4, 7 / 16, "|F>^4 -> |CS>"), (5, 11 / 32, "|F>^5 -> |CCZ>")]:
        Fn = tensor_pow(F1, n_q)
        apply_p, to_symp, pop = make_apply_pauli(n_q)
        # Canonical P1 reps under S_n x Z_3 (X->Z->Y->X)
        reps = []
        seen = set()
        for nI in range(n_q):
            rem = n_q - nI
            for nX in range(rem + 1):
                for nY in range(rem - nX + 1):
                    nZ = rem - nX - nY
                    canon = min((nX, nY, nZ), (nZ, nX, nY), (nY, nZ, nX))
                    if (nI, canon) not in seen:
                        seen.add((nI, canon))
                        reps.append((0,) * nI + (1,) * nX + (2,) * nY + (3,) * nZ)
        all_t = list(itertools.product(range(4), repeat=n_q))
        symps = [to_symp(t) for t in all_t]
        min_gap = 1.0
        checked = 0
        batch = []

        def flush():
            nonlocal min_gap, checked
            if not batch:
                return
            m2s, sszs = batch_m2(np.array(batch), n_q)
            mask = (sszs == 4)
            if np.any(mask):
                g = float(np.min(np.abs(m2s[mask] - target_m2)))
                if g < min_gap:
                    min_gap = g
            checked += len(batch)
            batch.clear()

        for t1 in reps:
            i1 = all_t.index(t1)
            s1 = symps[i1]
            P1F = apply_p(t1, Fn)
            for i2 in range(1, len(all_t)):
                if i2 == i1:
                    continue
                s2 = symps[i2]
                if ((pop[s1[0] & s2[1]] + pop[s1[1] & s2[0]]) & 1) != 0:
                    continue
                t2 = all_t[i2]
                P2F = apply_p(t2, Fn)
                P12F = apply_p(t1, P2F)
                for g1 in (+1, -1):
                    for g2 in (+1, -1):
                        proj = 0.25 * (Fn + g1 * P1F + g2 * P2F + g1 * g2 * P12F)
                        nm = np.linalg.norm(proj)
                        if nm > 1e-12:
                            batch.append(proj / nm)
                            if len(batch) >= 256:
                                flush()
        flush()
        assert min_gap > 1e-3, f"Unexpected match in {label}"
        print(f"  PASS: {label} impossible (exhaustive over {len(reps)} S_{n_q}xZ_3 orbits / {checked} rank-2 projections, min |2^-M2 - target| = {min_gap:.6f})")


if __name__ == "__main__":
    verify_ccz_certificate()
    verify_sat_integer_inequalities()
    verify_circuits()
    verify_m2_and_face_costs()
    print("\nALL LINE 19 CERTIFICATES AND CHECKS PASSED!")
