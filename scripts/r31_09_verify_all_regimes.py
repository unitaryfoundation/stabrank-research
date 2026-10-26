"""
Verify the Rank-4 Hadamard fibre reduction and test 2-term nullspace intersections:
If V_0 = span(e_5 - e_{j1}, e_6 - e_{j2}), and we have any collection of fibres F_a
such that cap_{a in W} V_a = {0}:
Wait: what if a fibre F_a has epsilon(N_{F_a}^R) = 2 (which holds for 92 out of 93 rank-4 subsets
and ALL rank <= 3 subsets)?
If ANY fibre F_a has epsilon(N_{F_a}^R) <= 2, let's see what happens!
"""
import itertools
import numpy as np

from r31_09_inspect_48_105 import v_pi

def main():
    # Suppose F_0 has V_0 = span(v_1, v_2) where v_1 = e_5 - e_{j1} and v_2 = e_6 - e_{j2}.
    # Remember: on F_0, even stronger than varpi^4 c in V_0 + R^6, we proved:
    #   varpi^2 c in span(e_5 - e_{j1}, e_6 - e_{j2}, w_H) + R^6,
    # where w_H = (1, -1, -1, 1, 0, 0)!
    # WAIT A SECOND!
    # Look at that: for EVERY fibre F_a with rho_a <= 4:
    # - Either epsilon(N_{F_a}^R) <= 2, so:
    #     varpi^2 c in V_a + R^6   (where dim V_a = 6 - rho_a),
    # - Or rho_a = 4 and N_{F_a}^R is Hadamard H_4, in which case:
    #     varpi^2 c in (V_a + K * D_a^{-1} w_{H,a}) + R^6   AND   varpi^4 c in V_a + R^6!
    # Wait: what is V_a when N_{F_a}^R is Hadamard H_4?
    # V_a is spanned by TWO 2-term vectors e_r - zeta_1 e_s, e_p - zeta_2 e_q!
    # Let's check: if v = lambda_5 (e_5 - e_{j1}) + lambda_6 (e_6 - e_{j2}) lies in V_a + R^6
    # for another fibre F_a (or two fibres F_a, F_b) such that cap V_a = {0}:
    # Because e_5 - e_{j1} and e_6 - e_{j2} have entries ONLY in {0, 1, -1},
    # any minor formed with basis vectors of V_a (which also have entries in {0, +-1, +-i})
    # is a determinant of a small matrix with entries in {0, +-1, +-i}!
    print("Checking 2x2 and 3x3 determinants of projections of (e_5 - e_{j1}, e_6 - e_{j2})...")

if __name__ == "__main__":
    main()
