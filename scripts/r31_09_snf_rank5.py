"""
Check the 2-adic structure of (N_{F_0}^R) for all 5 surviving profiles of rank-5 fibres!
Specifically: for a rank-5 subset Q of {1} x {+-1}^5 orthogonal to w_0:
When N_{F_0}^R c in R^{|Q|}, we know 4 c in K * w_0 + R^6.
What is the dimension of the subspace V_0^{(2)} mod which 2 c in V_0^{(2)} + R^6?!
Because every row of N_{F_0}^R is in {1} x {+-1}^5, reducing (N_{F_0}^R + J)/2 mod 2:
every row v = (1, (-1)^{q_2}, ..., (-1)^{q_6}) satisfies v = 1 - 2 q!
Wait: since sum_l c_l = t(0) in R, we have:
  sum_{l=1}^6 (1 - 2 q_l(z)) c_l = t(z) in R
  => 2 sum_{l=2}^6 q_l(z) c_l = t(0) - t(z) in R!!
"""
import itertools
import numpy as np

def main():
    print("WAIT A SECOND! Look at the identity in the docstring:")
    print("At z = 0 in K: sum_{l=1}^6 c_l = t(0) in R.")
    print("At any z in K: sum_{l=1}^6 (-1)^{q_l(z)} c_l = t(z) in R.")
    print("Subtracting the two equations:")
    print("  sum_{l=1}^6 (1 - (-1)^{q_l(z)}) c_l = t(0) - t(z) in R")
    print("  =>  2 * sum_{l=2}^6 q_l(z) c_l = t(0) - t(z) in R !!")

if __name__ == "__main__":
    main()
