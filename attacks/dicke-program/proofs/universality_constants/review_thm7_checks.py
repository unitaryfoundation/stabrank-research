"""Exact checks for the review of Theorem 7 (CCZ-referenced universality)."""
import sympy as sp
from sympy import Rational, I, sqrt

def bits(x, n):
    return [(x >> (n - 1 - i)) & 1 for i in range(n)]

def idx(b):
    return int("".join(map(str, b)), 2)

def kron(a, b):
    return sp.kronecker_product(a, b)

def vec(entries):
    return sp.Matrix(entries)

ccz = vec([(-1) ** (bits(x, 3)[0] * bits(x, 3)[1] * bits(x, 3)[2]) for x in range(8)])
plus = vec([1, 1])
zero = vec([1, 0])
H = sp.Matrix([[1, 1], [1, -1]]) / sqrt(2)
I2 = sp.eye(2)

def perm_gate(n, fn):
    """Basis permutation gate |x> -> |fn(x)> on n qubits."""
    M = sp.zeros(1 << n, 1 << n)
    for x in range(1 << n):
        M[idx(fn(bits(x, n))), x] = 1
    return M

def cnot(n, c, t):
    def fn(b):
        b = list(b)
        if b[c]:
            b[t] ^= 1
        return b
    return perm_gate(n, fn)

def toffoli3():
    def fn(b):
        b = list(b)
        if b[0] and b[1]:
            b[2] ^= 1
        return b
    return perm_gate(3, fn)

# 1. CCZ injection identity, symbolic psi on a register of 4 qubits (a,b,c plus a spectator s)
amps = sp.symbols("p0:16")
psi = vec(list(amps))                      # qubits a,b,c,s = 0,1,2,3
state = kron(psi, ccz)                    # resource qubits 4,5,6
for (c, t) in [(0, 4), (1, 5), (2, 6)]:
    state = cnot(7, c, t) * state
out = vec([state[x * 8 + 0] for x in range(16)])   # resource restricted to 000
target = vec([(-1) ** (bits(x, 4)[0] * bits(x, 4)[1] * bits(x, 4)[2]) * amps[x] for x in range(16)])
assert sp.simplify(out - target) == sp.zeros(16, 1)
print("1. CCZ injection: (I x <000|) CNOT^3 (psi x ccz) = CCZ_abc psi exactly, scalar 1, psi symbolic on 4 qubits")

# 2. Toffoli on |+++> and on |++0>
Tof = toffoli3()
ppp = kron(kron(plus, plus), plus)
pp0 = kron(kron(plus, plus), zero)
Hc = kron(kron(I2, I2), H)
print("2a. Toffoli|+++> == |+++> :", Tof * ppp == ppp, "   (so the note's '|+>^{x3} yields H_c ccz' is false)")
lhs = Tof * pp0
rhs = (Hc * ccz).applyfunc(sp.simplify)
print("2b. Toffoli|++0> == H_c ccz / sqrt2 :", (lhs - rhs / 1).applyfunc(sp.simplify) == sp.zeros(8, 1), "; == H_c ccz * sqrt2:", (lhs - sqrt(2) * rhs).applyfunc(sp.simplify) == sp.zeros(8, 1))
# exact relation
ratio = {sp.simplify(lhs[i] / rhs[i]) for i in range(8) if rhs[i] != 0}
print("    Toffoli|++0> = lambda H_c ccz with lambda in", ratio)
# CCZ gate on |+++>
CCZg = sp.diag(*[(-1) ** (bits(x, 3)[0] * bits(x, 3)[1] * bits(x, 3)[2]) for x in range(8)])
print("2c. CCZ_abc |+++> == ccz :", CCZg * ppp == ccz)
print("2d. Toffoli == H_c CCZ H_c :", (Tof - Hc * CCZg * Hc).applyfunc(sp.simplify) == sp.zeros(8, 8))

# 3. exponent arithmetic
k, m, q = sp.symbols("k m q", positive=True)
cT, cc, cpsi = sp.symbols("c_T c_ccz c_psi", positive=True)
# from chi(T^{2k+1}) <= 2 chi(ccz^k): log chi(T^{2k+1})/(2k+1) <= 1/(2k+1) + k/(2k+1) * (log chi(ccz^k)/k)
print("3a. lim 1/(2k+1) + k/(2k+1) c_ccz =", sp.limit(1 / (2 * k + 1) + k / (2 * k + 1) * cc, k, sp.oo), " => c_T <= c_ccz/2")
# from chi(ccz^k) <= chi(psi^{6k}): log chi(ccz^k)/k <= 6 * log chi(psi^{6k})/(6k)
print("3b. c_ccz <= 6 c_psi  => c_psi >= c_ccz/6")
# from item 2: log chi(psi^m)/m <= (q-1) log(m+1)/m + (q-1) * log chi(ccz^{(q-1)m})/((q-1)m)
print("3c. lim (q-1) log2(m+1)/m =", sp.limit((q - 1) * sp.log(m + 1, 2) / m, m, sp.oo), " => c_psi <= (q-1) c_ccz")
# from chi(ccz^k) <= chi(T^{4k}): c_ccz <= 4 c_T
print("3d. c_ccz <= 4 c_T from chi(ccz^k) <= chi(T^{4k}); c_sym <= c_ccz from S(m) <= (m+1) chi(ccz^{m-1})")
print("3e. T-referenced gap 4/(1/3) =", Rational(4) / Rational(1, 3), "; CCZ-referenced gap 1/(1/6) =", 1 / Rational(1, 6))

# 4. consistency of item 1 at n = 3: chi(w_3) <= chi(ccz) = 2
w3 = vec([1 if sum(bits(x, 3)) == 1 else 0 for x in range(8)])
odd = vec([1 if sum(bits(x, 3)) % 2 == 1 else 0 for x in range(8)])
e111 = vec([1 if x == 7 else 0 for x in range(8)])
print("4. w_3 == odd-parity indicator - |111> :", w3 == odd - e111, " (two stabilizer states; 3 - h(3) = 1 CCZ, chi(ccz) = 2)")

# 5. nondecreasing chi(ccz^{(x) n}) in n needs only prop:cpsi; and binomial bound
print("5. binom(m+q-1,q-1) <= (m+1)^(q-1) at (m,q)=(10,8):", sp.binomial(17, 7), "<=", 11 ** 7)
