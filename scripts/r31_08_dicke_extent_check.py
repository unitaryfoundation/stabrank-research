"""Round 31 Agent 08: Verification of Dicke stabilizer fidelity phase transition,
universal C_k <= (3 + 2*sqrt(2))^k bound, and octant magic-state extent bounds.
"""
import math
from math import comb, log2, sqrt

def binom_le(d: int, k: int) -> int:
    return sum(comb(d, j) for j in range(min(k, d) + 1))

def H2(p: float) -> float:
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * log2(p) - (1.0 - p) * log2(1.0 - p)

def gamma_fidelity(c: float) -> float:
    c_star = 1.0 - 1.0 / sqrt(2.0)
    if c <= c_star:
        return H2(c) - 2.0 * log2(1.0 + sqrt(2.0)) * c
    else:
        return 1.0 - H2(c)

def main():
    print("=== 1. Universal bound C_k <= (3 + 2*sqrt(2))^k ===")
    base = 3.0 + 2.0 * sqrt(2.0)
    for k in [1, 2, 3, 4, 5, 10, 20, 50]:
        best_val = 0.0
        best_d = 0
        for d in range(0, 6 * k + 20):
            val = (2.0 ** (-d)) * (binom_le(d, k) ** 2)
            if val > best_val:
                best_val = val
                best_d = d
        bound = base ** k
        ratio = best_val / bound
        print(f"k={k:2d}: argmax d={best_d:3d} (d/k={best_d/k:.3f}, 2+sqrt(2)={2+sqrt(2):.3f}), "
              f"C_k={best_val:.6e}, (3+2sqrt2)^k={bound:.6e}, C_k/bound={ratio:.6f}")
        assert best_val <= bound * (1.0 + 1e-12), f"Bound failed at k={k}"

    print("\n=== 2. Finite-n upper vs subcube parity-flat lower bound on F_S(D^n_k) ===")
    for n in [6, 8, 12, 20, 40]:
        for k in [1, 2, 3, n // 4, n // 3, n // 2]:
            if k < 1 or k > n // 2:
                continue
            cnk = comb(n, k)
            ub = max((2.0 ** (-d)) * (binom_le(d, k) ** 2) for d in range(n + 1)) / cnk
            ub_d = max(range(n + 1), key=lambda d: (2.0 ** (-d)) * (binom_le(d, k) ** 2))
            lb = max((2.0 ** (-(m - 1))) * (comb(m, k) ** 2) for m in range(k, n + 1)) / cnk
            lb_m = max(range(k, n + 1), key=lambda m: (2.0 ** (-(m - 1))) * (comb(m, k) ** 2))
            print(f"(n={n:2d}, k={k:2d}, c={k/n:.3f}): LB={lb:.6e} (m={lb_m:2d}) <= UB={ub:.6e} (d={ub_d:2d}), UB/LB={ub/lb:.3f}")
            assert lb <= ub * (1.0 + 1e-12)

    print("\n=== 3. Asymptotic rates: Fidelity gamma(c) vs Real Probe vs Octant Probe ===")
    c_star = 1.0 - 1.0 / sqrt(2.0)
    p_H = (2.0 - sqrt(2.0)) / 4.0
    p_M = (3.0 - sqrt(3.0)) / 6.0
    print(f"Critical constants: p_H = sin^2(pi/8) = {p_H:.6f}, p_M = (3-sqrt(3))/6 = {p_M:.6f}, c* = 1-1/sqrt(2) = {c_star:.6f}")
    print("   c   |  H2(c) | Fid rate gamma(c) | Real probe (p=max(c,p_H)) | Octant probe (p=max(c,p_M))")
    print("-------+--------+-------------------+---------------------------+----------------------------")
    for c in [0.05, 0.10, p_H, 0.20, p_M, 0.25, c_star, 1/3, 0.40, 0.45, 0.50]:
        gf = gamma_fidelity(c)
        # Real probe rate at p = max(c, p_H)
        pr = max(c, p_H)
        qr = max(1.0 - pr, 0.5 + sqrt(pr * (1.0 - pr)))
        rate_real = H2(c) + c * log2(pr) + (1.0 - c) * log2(1.0 - pr) - log2(qr)
        # Octant probe rate at p = max(c, p_M)
        po = max(c, p_M)
        qo = max(1.0 - po, 0.5 + sqrt(po * (1.0 - po) / 2.0))
        rate_oct = H2(c) + c * log2(po) + (1.0 - c) * log2(1.0 - po) - log2(qo)
        print(f" {c:.4f} | {H2(c):.4f} |      {gf:.6f}      |         {rate_real:.6f}          |          {rate_oct:.6f}")

    print("\n=== 4. Exact small-(n,k) extent lower bounds vs 1/F_S ===")
    for n, k, f_exact in [(4, 2, 3/4), (5, 2, 5/8), (6, 2, 225/(32*15)), (6, 3, 5/8), (7, 3, 35/64), (8, 4, 35/64)]:
        cnk = comb(n, k)
        xi_fid = 1.0 / f_exact
        xi_M = cnk / ((2.0 + sqrt(3.0)) ** min(k, n - k))
        xi_T = (2.0 ** (-n)) * cnk / (((2.0 + sqrt(2.0)) / 4.0) ** n)
        print(f"D^{n}_{k}: 1/F_S = {xi_fid:.4f}, xi_M = {xi_M:.4f}, xi_T = {xi_T:.4f}, max_bound = {max(xi_fid, xi_M, xi_T):.4f}")

    print("\nALL CHECKS PASSED.")

if __name__ == "__main__":
    main()
