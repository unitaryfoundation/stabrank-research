"""
Test whether varpi^{-1} S_4 (when min_v == 3) and 1/2 S_4 (when min_v == 4)
ALWAYS lie in L_S(V_4) for all rank-4 configurations of (s1, s2, s3, s4) with l4=l2^l3, q4=q2^q3!
Wait: even better, let's check what stabilizer states lie in V_4 = span(s1, s2, s3, s4)!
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

    # Let's inspect the 12 cases with min_v == 4 and a few with min_v == 3 at d = 2
    n_lin = len(lin_forms)
    n_quad = len(quad_forms)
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
                    if rk == 4 and min_v == 4:
                        print(f"min_v=4: l2={l2.tolist()}, l3={l3.tolist()}, q2={q2.tolist()}, q3={q3.tolist()}, S4/4={(S4/4).tolist()}")

if __name__ == "__main__":
    main()
