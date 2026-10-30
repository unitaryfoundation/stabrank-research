"""Round 32 Agent 09: Verification of sharpened rank-extent and Clifford rank-norm bounds,
exact variational Dicke extent rates, and finite-n crossover thresholds for MOD_3 and Dicke states.
"""
import math
from math import comb, log2, sqrt, ceil, floor

def S_star_simple(k: int) -> int:
    """Sharpened finite-k stabilizer rank-extent bound using D_r = (2k)^(4r-6)."""
    if k <= 0:
        return 0
    best = (1 << k) - 1
    for r in range(2, k + 1):
        val = ((2 * k) ** (4 * r - 6)) * ((1 << (k // r + 1)) - 1)
        if val < best:
            best = val
    return best

def S_star_stepwise(k: int) -> int:
    """Even sharper stepwise recurrence b_t = (2t)^(4r-6) + 2 b_{t-r} with base b_{t0} = 2^{t0}-1."""
    if k <= 0:
        return 0
    best = (1 << k) - 1
    for r in range(2, k + 1):
        m = k // r
        t0 = k % r
        val = (1 << m) * ((1 << t0) - 1)
        for j in range(m):
            t_j = k - j * r
            val += (1 << j) * ((2 * t_j) ** (4 * r - 6))
        if val < best:
            best = val
    return best

def B_star_simple(s: int) -> int:
    """Sharpened finite-s Clifford rank-norm bound using D_r = (2s)^(4r-6)."""
    if s <= 0:
        return 0
    best = ((1 << (2 * s)) - 1) // 3
    for r in range(2, s + 1):
        val = ((2 * s) ** (4 * r - 6)) * (((1 << (2 * (s // r + 1))) - 1) // 3)
        if val < best:
            best = val
    return best

def B_star_stepwise(s: int) -> int:
    """Stepwise Clifford rank-norm bound b_t = (2t)^(4r-6) + 4 b_{t-r}."""
    if s <= 0:
        return 0
    best = ((1 << (2 * s)) - 1) // 3
    for r in range(2, s + 1):
        m = s // r
        t0 = s % r
        val = (1 << (2 * m)) * (((1 << (2 * t0)) - 1) // 3)
        for j in range(m):
            t_j = s - j * r
            val += (1 << (2 * j)) * ((2 * t_j) ** (4 * r - 6))
        if val < best:
            best = val
    return best

def H2(p: float) -> float:
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * log2(p) - (1.0 - p) * log2(1.0 - p)

def main():
    print("=== 1. Verification of log2 S_star_simple(k) <= 4 * sqrt(k * log2(2k)) for all k >= 1 ===")
    max_ratio_S = 0.0
    for k in range(1, 5000):
        L = log2(2.0 * k)
        bound_exp = 4.0 * sqrt(k * L)
        # Compute log2(S_star_simple(k)) directly in float/log space to avoid huge ints if needed
        log_best = float(k) if k > 60 else log2((1 << k) - 1)
        for r in range(2, min(k + 1, int(2 * sqrt(k)) + 10)):
            m = k // r
            log_term = (4 * r - 6) * log2(2.0 * k) + (m + 1 if m > 60 else log2((1 << (m + 1)) - 1))
            if log_term < log_best:
                log_best = log_term
        ratio = log_best / bound_exp if bound_exp > 0 else 0.0
        if ratio > max_ratio_S:
            max_ratio_S = ratio
        assert log_best <= bound_exp + 1e-12, f"Failed at k={k}: {log_best} > {bound_exp}"
    print(f"Verified for 1 <= k <= 5000! Max ratio log2(S_*(k)) / (4 sqrt(k log2(2k))) = {max_ratio_S:.6f}")

    print("\n=== 2. Verification of log2 B_star_simple(s) <= 4*sqrt(2) * sqrt(s * log2(2s)) for all s >= 1 ===")
    max_ratio_B = 0.0
    for s in range(1, 5000):
        L = log2(2.0 * s)
        bound_exp = 4.0 * sqrt(2.0 * s * L)
        log_best = (2.0 * s - log2(3.0)) if s > 30 else log2(((1 << (2 * s)) - 1) / 3.0)
        for r in range(2, min(s + 1, int(2 * sqrt(s)) + 10)):
            m = s // r
            log_term = (4 * r - 6) * log2(2.0 * s) + (2.0 * (m + 1) - log2(3.0) if m > 30 else log2(((1 << (2 * (m + 1))) - 1) / 3.0))
            if log_term < log_best:
                log_best = log_term
        ratio = log_best / bound_exp if bound_exp > 0 else 0.0
        if ratio > max_ratio_B:
            max_ratio_B = ratio
        assert log_best <= bound_exp + 1e-12, f"Failed at s={s}: {log_best} > {bound_exp}"
    print(f"Verified for 1 <= s <= 5000! Max ratio log2(B_*(s)) / (4 sqrt(2 s log2(2s))) = {max_ratio_B:.6f}")

    print("\n=== 3. Crossover where S_star(k) beats 2^k - 1 and B_star(s) beats (4^s-1)/3 ===")
    for k in range(1, 30):
        s_triv = (1 << k) - 1
        s_simp = S_star_simple(k)
        s_step = S_star_stepwise(k)
        if s_simp < s_triv or s_step < s_triv:
            print(f"State extent k={k:2d}: 2^k-1={s_triv}, S_star_simple={s_simp}, S_star_stepwise={s_step}")
            break
    for k in range(1, 30):
        s_triv = (1 << k) - 1
        s_simp = S_star_simple(k)
        if s_simp < s_triv:
            print(f"First k where S_star_simple(k) < 2^k-1: k={k} ({s_simp} < {s_triv})")
            break

    for s in range(1, 30):
        b_triv = ((1 << (2 * s)) - 1) // 3
        b_simp = B_star_simple(s)
        b_step = B_star_stepwise(s)
        if b_step < b_triv:
            print(f"First s where B_star_stepwise(s) < (4^s-1)/3: s={s} ({b_step} < {b_triv})")
            break
    for s in range(1, 30):
        b_triv = ((1 << (2 * s)) - 1) // 3
        b_simp = B_star_simple(s)
        if b_simp < b_triv:
            print(f"First s where B_star_simple(s) < (4^s-1)/3: s={s} ({b_simp} < {b_triv})")
            break

    print("\n=== 4. Exact Variational Optimization of Octant Product-State Extent Rate for Dicke States ===")
    # For c in (0, 1/2], we maximize over p in (0, 1/2]:
    # R(c, p) = H2(c) + c log2(p) + (1-c) log2(1-p) - log2(max(1-p, 1/2 + sqrt(p(1-p)/2)))
    # On (0, p_M], q(p) = 1-p, so c log2(p) + (1-c)log2(1-p) - log2(1-p) = -c log2((1-p)/p),
    # which is strictly increasing in p and maximized at p = p_M = (3-sqrt(3))/6!
    # Wait: what about on [p_M, 1/2]?
    # On [p_M, 1/2], c log2(p) + (1-c) log2(1-p) is maximized at p = c, while -log2(1/2 + sqrt(p(1-p)/2))
    # is STRICTLY DECREASING in p on [p_M, 1/2]!
    # So for c > p_M, the optimal p* in [p_M, c] satisfies d/dp [c log2 p + (1-c) log2(1-p) - log2(1/2 + sqrt(p(1-p)/2))] = 0!
    p_M = (3.0 - sqrt(3.0)) / 6.0
    c_M_star = (3.0 - sqrt(3.0)) / 4.0
    p_H = (2.0 - sqrt(2.0)) / 4.0
    c_H_star = 1.0 - 1.0 / sqrt(2.0)
    print(f"p_M = {p_M:.8f}, c_M* = (3-sqrt3)/4 = {c_M_star:.8f}, log2(2+sqrt(3)) = {log2(2.0 + sqrt(3.0)):.8f}")
    print(f"p_H = {p_H:.8f}, c_H* = 1 - 1/sqrt2 = {c_H_star:.8f}")
    for c in [0.05, 0.10, p_H, 0.20, p_M, 0.25, c_H_star, 0.30, c_M_star, 1/3, 0.40, 0.45, 0.50]:
        rate_M = H2(c) - c * log2(2.0 + sqrt(3.0))
        q_c = max(1.0 - c, 0.5 + sqrt(c * (1.0 - c) / 2.0))
        rate_c = -log2(q_c)
        # Find exact maximizer p* in (0, 1/2] on fine grid
        best_p = p_M
        best_rate = rate_M
        for i in range(1, 2001):
            p = 0.5 * (i / 2000.0)
            qp = max(1.0 - p, 0.5 + sqrt(p * (1.0 - p) / 2.0))
            r_val = H2(c) + c * log2(p) + (1.0 - c) * log2(1.0 - p) - log2(qp)
            if r_val > best_rate:
                best_rate = r_val
                best_p = p
        # Exact closed-form formula:
        if c <= c_M_star:
            pred_p = p_M
        else:
            pred_p = 0.5 * (1.0 - (1.0 - 2.0 * c) / (2.0 - sqrt(1.0 + 4.0 * c * (1.0 - c))))
        qp_pred = max(1.0 - pred_p, 0.5 + sqrt(pred_p * (1.0 - pred_p) / 2.0))
        pred_rate = H2(c) + c * log2(pred_p) + (1.0 - c) * log2(1.0 - pred_p) - log2(qp_pred)
        assert pred_rate >= best_rate - 1e-9, f"Octant mismatch at c={c}: {pred_rate} vs {best_rate}"
        # Also verify real-amplitude probe exact closed form p_0*(c) = min(p_H, ...) -> max(p_H, c^2/(c^2+(1-c)^2))
        p0_pred = p_H if c <= c_H_star else (c * c) / (c * c + (1.0 - c) * (1.0 - c))
        q0_pred = max(1.0 - p0_pred, 0.5 + sqrt(p0_pred * (1.0 - p0_pred)))
        r0_pred = H2(c) + c * log2(p0_pred) + (1.0 - c) * log2(1.0 - p0_pred) - log2(q0_pred)
        gamma_c = (H2(c) - 2.0 * log2(1.0 + sqrt(2.0)) * c) if c <= c_H_star else (1.0 - H2(c))
        assert abs(r0_pred - gamma_c) < 1e-12, f"Real probe mismatch at c={c}: {r0_pred} vs {gamma_c}"
        print(f"c={c:.6f}: gamma(c)={gamma_c:.6f} | rate_M={rate_M:.6f}, rate(p=c)={rate_c:.6f}, opt_oct={pred_rate:.6f} at p*={pred_p:.6f}")

    print("\n=== 5. Finite-n Crossover Thresholds for MOD_3, Dicke |D^n_{n/2}>, and fs(D^n_k) ===")
    # Check MOD_3: xi(hat t_{3,j}) >= ((1 - 2^(1-n))/3) * (8 - 4*sqrt(3))^n
    # When does log2(xi) beat log2(S_star_stepwise(k)) for k = 1, 2, 3, ..., n?
    base_mod3 = log2(8.0 - 4.0 * sqrt(3.0))
    print(f"MOD_3 extent base log2(8-4sqrt3) = {base_mod3:.8f}")
    for target_k in [1, 2, 3, 4, 5, 10, 20, 50]:
        cap = log2(S_star_stepwise(target_k)) if target_k > 1 else 0.0
        # Find smallest n where log2(delta_j) + n * base_mod3 > cap
        n = 2
        while True:
            rhs = n * base_mod3 + log2((1.0 - 2.0 ** (1 - n)) / 3.0)
            if rhs > cap:
                print(f"MOD_3 forces chi >= {target_k + 1:3d} for all n >= {n:5d} (log2 S_*({target_k}) = {cap:.4f})")
                break
            n += 1

    # Check when MOD_3 extent bound beats linear n: i.e. chi(t^{(n)}_{3,j}) > n (so log2 S_*(n) < n * base_mod3 + ...)
    # Using S_star_stepwise(n) in log space:
    def log2_S_star_stepwise(k: int) -> float:
        if k <= 0:
            return -1e9
        best = float(k) if k > 60 else log2((1 << k) - 1)
        for r in range(2, min(k + 1, int(2 * sqrt(k)) + 20)):
            m = k // r
            t0 = k % r
            # Compute log2(sum_{j=0}^{m-1} 2^j (2(k-jr))^{4r-6} + 2^m (2^{t0}-1))
            # Use max-log-sum-exp
            terms = []
            if t0 >= 1:
                terms.append(m + (float(t0) if t0 > 60 else log2((1 << t0) - 1)))
            for j in range(m):
                t_j = k - j * r
                terms.append(j + (4 * r - 6) * log2(2.0 * t_j))
            max_t = max(terms)
            val = max_t + log2(sum(2.0 ** (t - max_t) for t in terms))
            if val < best:
                best = val
        return best

    def log2_B_star_stepwise(s: int) -> float:
        if s <= 0:
            return -1e9
        best = (2.0 * s - log2(3.0)) if s > 30 else log2(((1 << (2 * s)) - 1) / 3.0)
        for r in range(2, min(s + 1, int(2 * sqrt(s)) + 20)):
            m = s // r
            t0 = s % r
            terms = []
            if t0 >= 1:
                terms.append(2.0 * m + (2.0 * t0 - log2(3.0) if t0 > 30 else log2(((1 << (2 * t0)) - 1) / 3.0)))
            for j in range(m):
                t_j = s - j * r
                terms.append(2.0 * j + (4 * r - 6) * log2(2.0 * t_j))
            max_t = max(terms)
            val = max_t + log2(sum(2.0 ** (t - max_t) for t in terms))
            if val < best:
                best = val
        return best

    for n in range(10, 500000, 10):
        rhs = n * base_mod3 + log2((1.0 - 2.0 ** (1 - n)) / 3.0)
        if rhs > log2_S_star_stepwise(n):
            # refine exact n
            for n_exact in range(n - 10, n + 1):
                rhs_e = n_exact * base_mod3 + log2((1.0 - 2.0 ** (1 - n_exact)) / 3.0)
                if rhs_e > log2_S_star_stepwise(n_exact):
                    print(f"MOD_3 beats chi > n at n = {n_exact} (with S_star_stepwise)")
                    break
            break

    # Check when Dicke middle layer |D^n_{n/2}> beats linear bound ceil((n - n/2 + 1)/2) = ceil((n+2)/4)
    # and when it beats n:
    base_T = -log2((2.0 + sqrt(2.0)) / 4.0) # 0.2284466968
    for n in range(4, 100000, 2):
        k = n // 2
        # exact log2(binom(n, k) * 2^{-n})
        log_overlap = log2(comb(n, k)) - n if n <= 1000 else -0.5 * log2(math.pi * n / 2.0)
        log_xi_lb = log_overlap + n * base_T
        lin_lb = (n - k + 2) // 2
        if log_xi_lb > log2_S_star_stepwise(lin_lb):
            print(f"Dicke |D^n_{{n/2}}> beats linear bound ceil((n-k+1)/2)={lin_lb} at even n = {n} (log2 xi >= {log_xi_lb:.2f})")
            break

    for n in range(4, 100000, 2):
        k = n // 2
        log_overlap = log2(comb(n, k)) - n if n <= 1000 else -0.5 * log2(math.pi * n / 2.0)
        log_xi_lb = log_overlap + n * base_T
        if log_xi_lb > log2_S_star_stepwise(n):
            print(f"Dicke |D^n_{{n/2}}> beats chi > n at even n = {n} (log2 xi >= {log_xi_lb:.2f})")
            break

    # Check when fs(0^n) and fs(D^n_k) beat the Chevalley-Warning linear bound n/2 + 1 and beat n:
    for n in range(2, 5000):
        lin_cw = n // 2 + 1
        if n > log2_B_star_stepwise(lin_cw):
            print(f"fs(|0^n>) beats Chevalley-Warning n/2+1={lin_cw} at n = {n}")
            break
    for n in range(2, 5000):
        if n > log2_B_star_stepwise(n):
            print(f"fs(|0^n>) beats s > n at n = {n}")
            break
    for k_dicke in [1, 2, 3, 5]:
        for n in range(2 * k_dicke, 10000):
            rhs = n - log2(comb(n, k_dicke))
            lin_lb = (n - k_dicke + 2) // 2
            if rhs > log2_B_star_stepwise(lin_lb):
                print(f"fs(D^n_{k_dicke}) beats linear bound ceil((n-{k_dicke}+1)/2)={lin_lb} at n = {n}")
                break
        for n in range(2 * k_dicke, 10000):
            rhs = n - log2(comb(n, k_dicke))
            if rhs > log2_B_star_stepwise(n):
                print(f"fs(D^n_{k_dicke}) beats fs > n at n = {n}")
                break

    print("\n=== 6. Exact Size-Aware Dynamic Programming Bounds S_DP(k) and B_DP(s) ===")
    # Compute log2(S_DP(t)) and log2(B_DP(t)) up to t = 20000
    def log_add_exp2(a: float, b: float) -> float:
        if b < -1e8:
            return a
        if a < -1e8:
            return b
        m = max(a, b)
        return m + log2(2.0 ** (a - m) + 2.0 ** (b - m))

    N_max = 10000
    log_S_DP = [-1e9] * (N_max + 1)
    log_B_DP = [-1e9] * (N_max + 1)
    log_S_DP[1] = 0.0
    log_B_DP[1] = 0.0
    for t in range(2, N_max + 1):
        # r = 1
        best_S = log_add_exp2(0.0, 1.0 + log_S_DP[t - 1])
        best_B = log_add_exp2(0.0, 2.0 + log_B_DP[t - 1])
        log_2t = log2(2.0 * t)
        max_r = min(t, int(1.5 * sqrt(t)) + 6)
        for r in range(2, max_r + 1):
            worst_S = (2 * r - 3) * log_2t
            worst_B = (2 * r - 3) * log_2t
            for q in range(r, min(t, 2 * r - 2) + 1):
                dim_log = 2 * (q - 1) * log_2t
                val_S = log_add_exp2(dim_log, 1.0 + log_S_DP[t - q])
                val_B = log_add_exp2(dim_log, 2.0 + log_B_DP[t - q])
                if val_S > worst_S:
                    worst_S = val_S
                if val_B > worst_B:
                    worst_B = val_B
            if worst_S < best_S:
                best_S = worst_S
            if worst_B < best_B:
                best_B = worst_B
        log_S_DP[t] = best_S
        log_B_DP[t] = best_B

    for t in [2, 5, 10, 13, 20, 50, 100, 500, 1000, 5000, 10000]:
        print(f"t={t:5d}: log2 S_step={log2_S_star_stepwise(t):8.3f}, log2 S_DP={log_S_DP[t]:8.3f} | "
              f"log2 B_step={log2_B_star_stepwise(t):8.3f}, log2 B_DP={log_B_DP[t]:8.3f}")

    # Re-check crossovers with S_DP and B_DP:
    for n in range(2, N_max + 1):
        rhs = n * base_mod3 + log2((1.0 - 2.0 ** (1 - n)) / 3.0)
        if rhs > log_S_DP[n]:
            print(f"[S_DP] MOD_3 beats chi > n at n = {n} (log2 xi >= {rhs:.3f} > {log_S_DP[n]:.3f})")
            break
    for n in range(4, N_max + 1, 2):
        k = n // 2
        log_overlap = log2(comb(n, k)) - n if n <= 1000 else -0.5 * log2(math.pi * n / 2.0)
        log_xi_lb = log_overlap + n * base_T
        lin_lb = (n - k + 2) // 2
        if log_xi_lb > log_S_DP[lin_lb]:
            print(f"[S_DP] Dicke |D^n_{{n/2}}> beats linear bound {lin_lb} at even n = {n}")
            break
    for n in range(4, N_max + 1, 2):
        k = n // 2
        log_overlap = log2(comb(n, k)) - n if n <= 1000 else -0.5 * log2(math.pi * n / 2.0)
        log_xi_lb = log_overlap + n * base_T
        if log_xi_lb > log_S_DP[n]:
            print(f"[S_DP] Dicke |D^n_{{n/2}}> beats chi > n at even n = {n}")
            break
    for n in range(2, 1000):
        if n > log_B_DP[n]:
            print(f"[B_DP] fs(|0^n>) beats fs > n at n = {n}")
            break
    for k_dicke in [1, 2, 3, 5]:
        for n in range(2 * k_dicke, 1000):
            rhs = n - log2(comb(n, k_dicke))
            lin_lb = (n - k_dicke + 2) // 2
            if rhs > log_B_DP[lin_lb]:
                print(f"[B_DP] fs(D^n_{k_dicke}) beats linear bound {lin_lb} at n = {n}")
                break
        for n in range(2 * k_dicke, 1000):
            rhs = n - log2(comb(n, k_dicke))
            if rhs > log_B_DP[n]:
                print(f"[B_DP] fs(D^n_{k_dicke}) beats fs > n at n = {n}")
                break

    print("\n=== 7. Finite-n Crossovers for Dicke States at c = 1/5 (near p_M) and c = 1/7 (near p_H) ===")
    for label, denom in [("k = floor(n/5)", 5), ("k = floor(n/7)", 7), ("k = floor(n/3)", 3)]:
        beat_lin_n = None
        beat_n_n = None
        for n in range(denom * 2, N_max + 1):
            k = n // denom
            log_xi_M = log2(comb(n, k)) - k * log2(2.0 + sqrt(3.0))
            lin_lb = (n - k + 2) // 2
            if beat_lin_n is None and log_xi_M > log_S_DP[lin_lb]:
                beat_lin_n = (n, k, lin_lb, log_xi_M)
            if beat_n_n is None and log_xi_M > log_S_DP[n]:
                beat_n_n = (n, k, log_xi_M)
            if beat_lin_n and beat_n_n:
                break
        print(f"Dicke {label}: beats linear bound at n={beat_lin_n[0]} (k={beat_lin_n[1]}, lin={beat_lin_n[2]}, log2 xi>={beat_lin_n[3]:.2f}); "
              f"beats chi > n at n={beat_n_n[0]} (k={beat_n_n[1]}, log2 xi>={beat_n_n[2]:.2f})")

if __name__ == "__main__":
    main()
