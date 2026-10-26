"""
Check for w0 = (1, -1, -1, 1, 0, 0):
Against ANY rank-4 Hadamard nullspace V_a = span(e_{k1} - zeta_1 e_{j1}, e_{k2} - zeta_2 e_{j2})
where w0 not in V_a, what is min_{r in I_a} v_pi(u_r), where u is the projection of w0 onto I_a along V_a?
"""
import itertools
import numpy as np

from r31_09_inspect_48_105 import v_pi

def main():
    w0 = np.array([1, -1, -1, 1, 0, 0], dtype=complex)
    max_min_v = 0
    for I_a in itertools.combinations(range(6), 4):
        rem = [k for k in range(6) if k not in I_a]
        k1, k2 = rem[0], rem[1]
        for j1 in I_a:
            for j2 in I_a:
                for z1 in [1, -1, 1j, -1j]:
                    for z2 in [1, -1, 1j, -1j]:
                        # V_a is spanned by e_{k1} - z1 e_{j1} and e_{k2} - z2 e_{j2}.
                        # Project w0 onto I_a by subtracting w0[k1]*(e_{k1} - z1 e_{j1}) + w0[k2]*(e_{k2} - z2 e_{j2}):
                        u = w0.copy()
                        u[j1] += w0[k1] * z1
                        u[k1] = 0
                        u[j2] += w0[k2] * z2
                        u[k2] = 0
                        vs = [v_pi(u[r]) for r in I_a if v_pi(u[r]) < 999]
                        if not vs:
                            # w0 in V_a!
                            continue
                        min_v = min(vs)
                        if min_v > max_min_v:
                            max_min_v = min_v
    print(f"w0 = (1,-1,-1,1,0,0) vs ALL rank-4 Hadamard V_a: max(min_v_pi) = {max_min_v}")

if __name__ == "__main__":
    main()
