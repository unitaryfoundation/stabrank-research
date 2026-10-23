"""
Check for d = 2, 3 whether in ALL cases where l4 = l2 ^ l3 and q4 = q2 ^ q3 (with s1=1)
and min_x v_pi(S4(x)) == 3, we have varpi^{-1} S4 in L_S(V_4)!
"""
import itertools
import numpy as np

def v_pi(z):
    re, im = int(round(z.real)), int(round(z.imag))
    if re == 0 and im == 0:
        return 999
    v = 0
    while (re + im) % 2 == 0:
        re, im = (re + im) // 2, (im - re) // 2
        v += 1
    return v

def main():
    d = 2
    pts = np.array(list(itertools.product([0, 1], repeat=d)), dtype=int)
    lin_forms = [(pts @ np.array(c)) % 2 for c in itertools.product([0, 1], repeat=d)]
    quad_monomials = [pts[:, i] for i in range(d)] + [
        pts[:, i] * pts[:, j] for i in range(d) for j in range(i + 1, d)
    ]
    quad_monomials = np.array(quad_monomials, dtype=int)
    quad_forms = [(np.array(c) @ quad_monomials) % 2 for c in itertools.product([0, 1], repeat=len(quad_monomials))]

    # Enumerate ALL stabilizer states on F_2^d (full support and subflat support)
    all_stab = []
    # A subflat is defined by k linear equations; for d=2, any non-empty affine flat has size 1, 2, or 4.
    for size in [1, 2, 4]:
        for subset in itertools.combinations(range(4), size):
            # For d=2, every subset of size 1, 2, 4 is an affine flat!
            for u_vals in itertools.product(range(4), repeat=size):
                vec = np.zeros(4, dtype=complex)
                for idx, uv in zip(subset, u_vals):
                    vec[idx] = 1j ** uv
                all_stab.append(vec)
    all_stab = np.array(all_stab, dtype=complex)

    n_lin = len(lin_forms)
    n_quad = len(quad_forms)
    count_m3 = 0
    in_LS_m3 = 0
    for l2_i in range(n_lin):
        for l3_i in range(l2_i, n_lin):
            l2 = lin_forms[l2_i]
            l3 = lin_forms[l3_i]
            l4 = l2 ^ l3
            for q2_i in range(n_quad):
                for q3_i in range(n_quad):
                    q2 = quad_forms[q2_i]
                    q3 = quad_forms[q3_i]
                    q4 = q2 ^ q3
                    s1 = np.ones(1 << d, dtype=complex)
                    s2 = (1j ** l2) * ((-1) ** q2)
                    s3 = (1j ** l3) * ((-1) ** q3)
                    s4 = (1j ** l4) * ((-1) ** q4)
                    S4 = s1 - s2 - s3 + s4
                    min_v = min(v_pi(z) for z in S4)
                    mat = np.column_stack([s1, s2, s3, s4])
                    rk = np.linalg.matrix_rank(mat)
                    if rk == 4 and min_v == 3:
                        count_m3 += 1
                        # Wait: at d=2, rk=4 means V_4 = C^4!
                        # Let's check at d=3 where V_4 is a proper 4D subspace of C^8!
    print(f"d=2: count_m3={count_m3}")

    # Now check d = 3!
    d = 3
    pts = np.array(list(itertools.product([0, 1], repeat=d)), dtype=int)
    lin_forms = [(pts @ np.array(c)) % 2 for c in itertools.product([0, 1], repeat=d)]
    quad_monomials = [pts[:, i] for i in range(d)] + [
        pts[:, i] * pts[:, j] for i in range(d) for j in range(i + 1, d)
    ]
    quad_monomials = np.array(quad_monomials, dtype=int)
    quad_forms = [(np.array(c) @ quad_monomials) % 2 for c in itertools.product([0, 1], repeat=len(quad_monomials))]

    # Sample or check distinct (l2, l3, q2, q3) at d=3 and see how many stabilizer states lie in V_4!
    # Wait: when does V_4 = span(1, s2, s3, s4) with l4=l2^l3, q4=q2^q3 contain extra stabilizer states?
    # Notice: on the hyperplane H_0 = {l2 = 0} (if l2 != 0):
    # s2|_{H_0} = (-1)^{q2}, s3|_{H_0} = i^{l3}(-1)^{q3}, s4|_{H_0} = i^{l3}(-1)^{q2^q3} = s2|_{H_0} s3|_{H_0}!
    # And what about on H_1 = {l2 = 1}?
    # s2|_{H_1} = i(-1)^{q2}, s3|_{H_1} = i^{l3}(-1)^{q3}, s4|_{H_1} = i^{1^l3}(-1)^{q2^q3}!
    # Wait: look at S4(x) = 1 - s2(x) - s3(x) + s4(x)!
    # Can S4(x) / (1+i) be written in L_S(V_4), or what is e_B(V_4) and a_max(V_4)?
    for l2_i in [0, 1]:
        for l3_i in [1, 2]:
            l2 = lin_forms[l2_i]
            l3 = lin_forms[l3_i]
            l4 = l2 ^ l3
            for q2_i in range(min(20, len(quad_forms))):
                for q3_i in range(q2_i + 1, min(20, len(quad_forms))):
                    q2 = quad_forms[q2_i]
                    q3 = quad_forms[q3_i]
                    q4 = q2 ^ q3
                    s1 = np.ones(8, dtype=complex)
                    s2 = (1j ** l2) * ((-1) ** q2)
                    s3 = (1j ** l3) * ((-1) ** q3)
                    s4 = (1j ** l4) * ((-1) ** q4)
                    S4 = s1 - s2 - s3 + s4
                    min_v = min(v_pi(z) for z in S4)
                    mat = np.column_stack([s1, s2, s3, s4])
                    if np.linalg.matrix_rank(mat) == 4 and min_v == 3:
                        print(f"Example d=3 min_v=3: l2_i={l2_i}, l3_i={l3_i}, q2_i={q2_i}, q3_i={q3_i}, S4/(2(1-i))={(S4/(2*(1-1j))).tolist()}")
                        break
                else:
                    continue
                break

if __name__ == "__main__":
    main()
