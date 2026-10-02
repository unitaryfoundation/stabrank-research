import math, numpy as np
print("=== rho_k lower bound exponent: max_m C(m,k)^2 2^(1-m); his claim 2^{3.05k+o(k)}")
for k in [2, 3, 5, 10, 20, 40, 80, 160]:
    def lg(m):
        return 2 * (math.lgamma(m + 1) - math.lgamma(k + 1) - math.lgamma(m - k + 1)) / math.log(2) + 1 - m
    best = max(range(k, 6 * k + 10), key=lg)
    print(f"k={k}: argmax m={best} (m/k={best / k:.2f}) log2(rho_lower)/k = {lg(best) / k:.4f}")
print("=== his upper bound: max_d 2^-d (2^k sum_{j<=k} C(d,j))^2 ; his claim 2^{5.1k+o(k)}")
for k in [5, 10, 20, 40, 80, 160]:
    def f(d):
        s = sum(math.comb(d, j) for j in range(k + 1))
        return 2 * k + 2 * math.log2(s) - d
    best = max(range(k, 8 * k + 10), key=f)
    print(f"k={k}: argmax d={best} (d/k={best / k:.2f}) log2(rho_upper)/k = {f(best) / k:.4f}")
print("=== Theorem 3.13 constant: log2(54)/13 =", math.log2(54) / 13)


def H(a):
    return -a * np.log2(a) - (1 - a) * np.log2(1 - a)


sig = np.linspace(1.5, 8, 100000)
val = 2 * sig * H(1 / sig) - sig
c = val.max()
print("=== parity-subcube exponent c = max_sigma (2 sigma H(1/sigma) - sigma) =", c, "at sigma =", sig[val.argmax()])
al = np.linspace(0.01, 0.5, 50000)
g = H(al) - c * al
print("max over alpha of H(alpha) - c alpha =", g.max(), "at alpha =", al[g.argmax()], "(his Remark 4.11: 0.228 at 0.147 with c = 2.54)")
print("=== Theorem 4.1 lower bounds ceil((n-k+1)/2) against our table")
ours = {(4, 2): (2, 2), (5, 2): (2, 2), (6, 2): (3, 3), (6, 3): (2, 2), (7, 2): (4, 6), (7, 3): (3, 3), (8, 2): (4, 7), (8, 3): (4, 6), (8, 4): (3, 3), (9, 4): (4, None)}
for (n, k), (lo, up) in ours.items():
    print(f"D({n},{k}): his Thm 4.1 gives >= {math.ceil((n - k + 1) / 2)}; ours lower {lo}, upper {up}")
print("=== Prop 5.30 numeric: n = 12, M = 2, two disjoint 6-blocks, parity subcubes, opposite origin signs")
n = 12
w = np.array([bin(x).count('1') for x in range(2 ** n)])
D2 = (w == 2).astype(float)
D2 /= np.linalg.norm(D2)


def block_state(cols, sign_origin):
    v = np.zeros(2 ** n)
    cols = set(cols)
    for x in range(2 ** n):
        bits = [(x >> (n - 1 - j)) & 1 for j in range(n)]
        if all(bits[j] == 0 for j in range(n) if j not in cols):
            wt = sum(bits[j] for j in cols)
            if wt % 2 == 0:
                if sign_origin == +1:
                    v[x] = 1.0
                else:
                    v[x] = -((-1) ** ((wt * (wt - 1) // 2) % 2))
    return v / np.linalg.norm(v)


s1 = block_state(range(0, 6), +1)
s2 = block_state(range(6, 12), -1)
G = np.array([[s1 @ s1, s1 @ s2], [s2 @ s1, s2 @ s2]])
v = np.array([s1 @ D2, s2 @ D2])
cap = v @ np.linalg.solve(G, v)
F = max(v) ** 2
print("G =", G.tolist(), " v =", v, " cap_2 =", cap, " 2F =", 2 * F, " ratio cap/(MF) =", cap / (2 * F), " (claim 32/31 =", 32 / 31, ")")
print("F(D12_2) from these states =", F, " claim 225/(32*66) =", 225 / (32 * 66))
