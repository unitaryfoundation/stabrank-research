"""Route 26 (round 29): thresholds of the per-piece closure at k = 2.

Prop 2.1 / Cor 2.2 of attacks/round29-depth/26-second-layer-exact.md:
for every exact decomposition of 1_{Lambda_2} on n qubits,
    N <= sum_l D_2(min(d_l, a + 2 + delta_l)),   N = C(n,2), a = ceil(log2 N),
D_2(T) = 1 + T + C(T,2).  With all delta_l <= e this is S0620 at k = 2:
    M >= ceil(N / D_2(a + 2 + e)).
Usage: uv run --with numpy python scripts/r29_26_thresholds.py NMAX
Prints (i) a table of the forced M at depth e = 0, 2, 4, 6 for sample n,
(ii) the smallest n at which depth <= e forces M > S0311's bound, M > n,
M > n log2 n, for e = 0, 2, 4, 6, (iii) at M = n, the least max depth e
and the least depth energy sum delta_l^2 allowed (all pieces equal depth
is not optimal for energy; we report the bound of Cor 2.2 exactly by
spending depth on as few pieces as possible).
"""
import sys
from math import comb, ceil, log2


def D2(T):
    return 1 + T + comb(T, 2)


def a_of(n):
    N = comb(n, 2)
    return (N - 1).bit_length()  # ceil(log2 N) for N >= 1


def forced_M(n, e):
    N = comb(n, 2)
    return -(-N // D2(a_of(n) + 2 + e))


def least_depth(n, M):
    """least e (any integer >= 0) with M * D2(a+2+e) >= N."""
    N, a = comb(n, 2), a_of(n)
    e = 0
    while M * D2(a + 2 + e) < N:
        e += 1
    return e


def least_energy(n, M):
    """least sum delta_l^2 over M pieces with sum D2(a+2+delta_l) >= N.
    Greedy: the marginal gain of D2 is increasing in delta, so concentrate
    depth; we scan j = number of deep pieces with a common depth t."""
    N, a = comb(n, 2), a_of(n)
    base = M * D2(a + 2)
    if base >= N:
        return 0, 0, 0
    best = None
    for j in range(1, M + 1):
        need = N - (M - j) * D2(a + 2)
        t = 0
        while j * D2(a + 2 + t) < need:
            t += 1
        en = j * t * t
        if best is None or en < best[0]:
            best = (en, j, t)
    return best


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    print("table: n, a, S0311 bound, forced M at e=0,2,4,6")
    for n in [10, 20, 50, 100, 200, 476, 500, 1000, 2000, 5000]:
        if n > nmax:
            break
        row = [forced_M(n, e) for e in (0, 2, 4, 6)]
        print(n, a_of(n), -(-(n - 1) // 2), row)
    for e in (0, 2, 4, 6):
        hits, last_fail = {}, {}
        for n in range(4, nmax + 1):
            M = forced_M(n, e)
            for name, bd in (("S0311", -(-(n - 1) // 2)), ("n", n),
                             ("nlog2n", n * log2(n))):
                if name not in hits and M > bd:
                    hits[name] = n
                if M <= bd:
                    last_fail[name] = n
        print("e <=", e, "first n with forced M >", hits,
              "; holds for all n in (last_fail, nmax]:", last_fail)
    print("at M = n: n, least max depth, (least energy, #deep, depth)")
    for n in [100, 476, 1000, 2000, 5000, 10000]:
        if n > nmax:
            break
        print(n, least_depth(n, n), least_energy(n, n))


if __name__ == "__main__":
    main()
