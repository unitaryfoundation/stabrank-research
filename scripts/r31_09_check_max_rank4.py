"""
Check the intersection of (V_a + R^6) when F_0 is a rank-4 Hadamard fibre:
V_0 = span(e_5 - e_{j1}, e_6 - e_{j2}), and moreover varpi^2 c in V_0 + K * w_H + R^6!
Wait: let's check what happens on the other fibres F_a when F_0 has rank 4!
"""
import itertools
import numpy as np

from r31_09_inspect_48_105 import v_pi

def main():
    # Suppose F_0 has rank 4 and epsilon(N_{F_0}^R) = 4 (Hadamard H_4 on cols 1,2,3,4).
    # Then on F_0 = K:
    #   q_1 = 0, q_4 = q_2 ^ q_3, and q_5 = q_{j1}, q_6 = q_{j2} (for some j1, j2 in {1,2,3,4}).
    # Wait: what is B_{q_l} on K x K?
    # Since q_5 = q_{j1} on K and q_6 = q_{j2} on K and q_4 = q_2 ^ q_3 on K:
    # Look at any other fibre F_a = x_a + K:
    # On F_a, tau_l(x_a + z) = i^{a_l} (-1)^{q_l(z) ^ beta_{l,a}(z) ^ c_{l,a}},
    # where beta_{l,a}(z) is a LINEAR form on K!
    # Wait: since q_5(z) = q_{j1}(z) on ALL of K, what is q_{5,a}(z) ^ q_{j1,a}(z) on K?!
    #   q_{5,a}(z) ^ q_{j1,a}(z) = (q_5(z) ^ q_{j1}(z)) ^ (beta_{5,a}(z) ^ beta_{j1,a}(z)) ^ (c_{5,a} ^ c_{j1,a})
    #                            = (beta_{5,a}(z) ^ beta_{j1,a}(z)) ^ (c_{5,a} ^ c_{j1,a})!!
    # IT IS AN AFFINE LINEAR FUNCTION OF z in K!!
    # AND SIMILARLY:
    #   q_{6,a}(z) ^ q_{j2,a}(z) IS AN AFFINE LINEAR FUNCTION OF z in K!!
    #   q_{1,a}(z) ^ q_{2,a}(z) ^ q_{3,a}(z) ^ q_{4,a}(z) IS AN AFFINE LINEAR FUNCTION OF z in K!!
    print("Wait a second! Read those three lines in the comment above!!")

if __name__ == "__main__":
    main()
