"""
Check the structure of tau_*(x) = (tau_2(x) + tau_3(x) + tau_4(x) - tau_5(x))/2
whenever it takes values in {1, -1, i, -i} for all x in F_2^d!
Wait: even simpler, on F_0 = K (or on all of F_2^d), when does
tau_2(x) + tau_3(x) + tau_4(x) - tau_5(x) take values in {+-2, +-2i} for all x in F_2^d?
"""
import itertools
import numpy as np

def main():
    # Let's test for d = 2, 3: all 4-tuples of mu_4 quadratic phases (tau_2, tau_3, tau_4, tau_5) on F_2^d
    # with tau_l(0) = 1 (so u_l(x) = l_l(x) + 2 q_l(x) mod 4, l_l(0)=q_l(0)=0)
    # such that T(x) = tau_2(x) + tau_3(x) + tau_4(x) - tau_5(x) lies in {2, -2, 2i, -2i} for all x in F_2^d!
    # Wait: by dividing by tau_2(x), we can normalize tau_2(x) = 1 for all x in F_2^d!
    # Let's check that!
    # If tau_2(x) + tau_3(x) + tau_4(x) - tau_5(x) in {+-2, +-2i} for all x,
    # divide by tau_2(x) (which is in {+-1, +-i} for all x):
    # Then 1 + sigma_3(x) + sigma_4(x) - sigma_5(x) in {+-2, +-2i} for all x in F_2^d,
    # where sigma_j(x) = tau_j(x) / tau_2(x) are ALSO mu_4 quadratic phases on F_2^d with sigma_j(0) = 1!
    for d in [2, 3]:
        pts = np.array(list(itertools.product([0, 1], repeat=d)), dtype=int)
        n_pts = 1 << d
        # Generate all mu_4 quadratic phases sigma(x) = i^{l(x) + 2 q(x)} on F_2^d with sigma(0) = 1
        lin_forms = []
        for c in itertools.product([0, 1], repeat=d):
            lin_forms.append((pts @ np.array(c)) % 2)
        quad_monomials = []
        for i in range(d):
            quad_monomials.append(pts[:, i])
        for i in range(d):
            for j in range(i + 1, d):
                quad_monomials.append(pts[:, i] * pts[:, j])
        quad_monomials = np.array(quad_monomials, dtype=int)
        quad_forms = []
        for c in itertools.product([0, 1], repeat=len(quad_monomials)):
            quad_forms.append((np.array(c) @ quad_monomials) % 2)
        
        phases = []
        for l_idx, lf in enumerate(lin_forms):
            for q_idx, qf in enumerate(quad_forms):
                u = (lf + 2 * qf) % 4
                phases.append((l_idx, q_idx, (1j) ** u, u))
        print(f"d={d}: {len(phases)} normalized mu_4 quadratic phases")
        
        # Wait: for 1 + sigma_3(x) + sigma_4(x) - sigma_5(x) to be in {+-2, +-2i}:
        # At each point x, let u_3, u_4, u_5 in {0,1,2,3}.
        # When is 1 + i^{u_3} + i^{u_4} - i^{u_5} in {2, -2, 2i, -2i}?
        # Only when two of (1, i^{u_3}, i^{u_4}, -i^{u_5}) cancel (sum to 0) and the other two are equal!
        # WAIT A SECOND!
        # Let's check that elementary fact about four 4th roots of unity!
        valid_triples = []
        for u3, u4, u5 in itertools.product(range(4), repeat=3):
            val = 1 + (1j ** u3) + (1j ** u4) - (1j ** u5)
            if abs(val) == 2:
                valid_triples.append((u3, u4, u5, val / 2))
        print(f"Valid pointwise triples (u3, u4, u5) with |1 + i^u3 + i^u4 - i^u5| = 2: {len(valid_triples)} out of 64")
        for u3, u4, u5, half_val in valid_triples:
            # Check if half_val is ALWAYS equal to i^{(u3 + u4 - u5) mod 4} or similar!
            u_star = (u3 + u4 - u5) % 4
            match = (half_val == (1j ** u_star))
            if not match:
                print(f"  MISMATCH at {(u3, u4, u5)}: half_val={half_val}, i^(u3+u4-u5)={1j**u_star}")
        print("Checked if (1 + i^u3 + i^u4 - i^u5)/2 == i^{(u3 + u4 - u5) mod 4} for ALL valid triples!")

if __name__ == "__main__":
    main()
