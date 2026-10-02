import numpy as np, itertools, math, time
t0 = time.time()


def strings(n):
    return np.array([[(x >> (n - 1 - j)) & 1 for j in range(n)] for x in range(2 ** n)], dtype=np.int8)


def weight(n):
    return strings(n).sum(1)


def dicke(n, k):
    v = np.zeros(2 ** n, dtype=complex)
    v[weight(n) == k] = 1
    return v


def idx(bits):
    return int(''.join(str(b) for b in bits), 2)


def e2(cnt):
    return (cnt * (cnt - 1) // 2) % 2


def is_stab(v, n):
    """Structural test: affine support, equal moduli, and a phase whose third F2-derivative vanishes
    (the phase is then i^{linear} (-1)^{quadratic} in affine coordinates)."""
    v = np.asarray(v, dtype=complex)
    supp = np.flatnonzero(np.abs(v) > 1e-9)
    if len(supp) == 0:
        return False
    m = np.abs(v[supp])
    if not np.allclose(m, m[0]):
        return False
    d = int(round(math.log2(len(supp))))
    if 2 ** d != len(supp):
        return False
    p = int(supp[0])
    V = [int(s) ^ p for s in supp]
    Vs = set(V)
    for a in V:
        for b in V:
            if (a ^ b) not in Vs:
                return False
    f = {u: v[p ^ u] / v[p] for u in V}
    basis = []
    span = {0}
    for u in V:
        if u not in span:
            basis.append(u)
            span |= {s ^ u for s in span}
    for u in V:
        for a in basis:
            for b in basis:
                for c in basis:
                    lhs = f[u ^ a ^ b ^ c] * f[u ^ a] * f[u ^ b] * f[u ^ c]
                    rhs = f[u ^ a ^ b] * f[u ^ a ^ c] * f[u ^ b ^ c] * f[u]
                    if abs(lhs - rhs) > 1e-7:
                        return False
    return True


def is_stab_pauli(v, n):
    """Independent test: exactly 2^n Paulis X^a Z^b map v to a scalar multiple."""
    v = np.asarray(v, dtype=complex)
    nz = np.flatnonzero(np.abs(v) > 1e-9)
    S = strings(n)
    X = np.arange(2 ** n)
    cnt = 0
    for a in range(2 ** n):
        w = v[X ^ a]
        for b in range(2 ** n):
            ph = (-1.0) ** ((S & S[b]).sum(1) % 2)
            u = ph * w
            j = nz[0]
            if abs(u[j]) < 1e-9:
                continue
            lam = v[j] / u[j]
            if np.allclose(lam * u, v, atol=1e-9):
                cnt += 1
    return cnt == 2 ** n


def rank(M):
    return np.linalg.matrix_rank(np.array(M, dtype=complex), tol=1e-9)


print("=== A. Symmetric 6-qubit stabilizer states, exhaustive over weight functions with values in {0, 1, i, -1, -i}")
n = 6
w = weight(n)
vals = [0, 1, 1j, -1, -1j]
found = []
for g in itertools.product(range(5), repeat=n + 1):
    fz = [x for x in g if x != 0]
    if not fz or fz[0] != 1:
        continue
    v = np.array([vals[g[k]] for k in w], dtype=complex)
    if is_stab(v, n):
        found.append(g)
print("count of symmetric stabilizer states up to phase, n = 6:", len(found))
print("supports as weight sets:", sorted(set(tuple(k for k in range(n + 1) if g[k] != 0) for g in found)))
M = [[vals[g[k]] for k in range(n + 1)] for g in found]
print("dimension of their span inside Sym_6 (dim 7):", rank(M))
# cross-check the structural test against the Pauli-count test on the found list
print("Pauli-count test agrees on all found:", all(is_stab_pauli(np.array([vals[g[k]] for k in w]), n) for g in found))
print("time", round(time.time() - t0, 1))

print("=== B. Proposition 3.10: S(6) <= 8 identity")
S = strings(6)
w6 = S.sum(1)
A = [0, 1, 2]
Bb = [3, 4, 5]
uA = ((-1.0) ** e2(S[:, A].sum(1))) * (w6 % 2 == 1)
uB = ((-1.0) ** e2(S[:, Bb].sum(1))) * (w6 % 2 == 1)
print("uA stabilizer:", is_stab(uA, 6), is_stab_pauli(uA, 6), " uB stabilizer:", is_stab(uB, 6), is_stab_pauli(uB, 6))
print("uA + uB == 2 (D6_1 - D6_5):", np.allclose(uA + uB, 2 * (dicke(6, 1) - dicke(6, 5))))
symstates = [np.array([vals[g[k]] for k in w6]) for g in found]
Sym = [dicke(6, k) for k in range(7)]
basis = []
for s in symstates:
    if rank(basis + [s]) > len(basis):
        basis.append(s)
print("symmetric basis size:", len(basis), "; rank(basis + uA + uB):", rank(basis + [uA, uB]),
      "; Sym6 contained:", rank(basis + [uA, uB] + Sym) == rank(basis + [uA, uB]))
print("Sym6 contained in span of all symmetric stabilizer states alone:", rank(symstates + Sym) == rank(symstates))

print("=== C. Theorem 6.11 tile (K6 on qubits 2..7 plus the pendant edge {1,7}), 7 qubits")
S7 = strings(7)
xS = S7[:, 1:].sum(1)
Aflat = (S7[:, 0] == 0) & (xS % 2 == 0)
t1 = 0.5 * Aflat
t2 = -0.5 * ((-1.0) ** e2(xS)) * Aflat
line = np.zeros(128)
line[idx([1, 0, 0, 0, 0, 0, 1])] = 1
line[idx([0, 1, 1, 1, 1, 1, 1])] = -1
psi = t1 + t2 + line
target = np.zeros(128)
edges = [(i, j) for i in range(1, 7) for j in range(i + 1, 7)] + [(0, 6)]
for i, j in edges:
    b = [0] * 7
    b[i] = 1
    b[j] = 1
    target[idx(b)] = 1
print("identity holds:", np.allclose(psi, target), " edges:", len(edges))
print("terms stabilizer:", [is_stab(t, 7) for t in (t1, t2, line)])

print("=== D. Theorem 4.21 identity (2): 36-edge 3-uniform tile on 8 qubits")
S8 = strings(8)
w7 = S8[:, :7].sum(1)
A8 = (S8[:, 7] == 0) & (w7 % 2 == 1)
t1 = 0.5 * A8
t2 = -0.5 * ((-1.0) ** e2(w7)) * A8
line = np.zeros(256)
f = idx([1, 1, 0, 0, 0, 0, 0, 1])
one7 = idx([1, 1, 1, 1, 1, 1, 1, 0])
line[f] = 1
line[one7] = -1
psi = t1 + t2 + line
target = np.zeros(256)
for c in itertools.combinations(range(7), 3):
    b = [0] * 8
    for i in c:
        b[i] = 1
    target[idx(b)] = 1
target[f] = 1
print("identity holds:", np.allclose(psi, target), " support size:", int((np.abs(target) > 0).sum()))
print("terms stabilizer:", [is_stab(t, 8) for t in (t1, t2, line)])

print("=== E. chi(W3 x W3) <= 3 via the symmetric decomposition of W3")
S3 = strings(3)
w3 = S3.sum(1)
u = (w3 % 2 == 1).astype(float)
v = ((-1.0) ** e2(w3)) * (w3 % 2 == 1)
print("u + v = 2 W3:", np.allclose(u + v, 2 * dicke(3, 1)), " u - v = 2 delta_111:", np.allclose(u - v, 2 * np.eye(8)[7]))
W3 = dicke(3, 1)
WW = np.kron(W3, W3)
d = np.eye(8)[7]
dec = 0.5 * (np.kron(u, u) + np.kron(v, v)) - np.kron(d, d)
print("W3 x W3 = (uu + vv)/2 - dd:", np.allclose(dec, WW), " terms stabilizer:",
      [is_stab(t, 6) for t in (np.kron(u, u), np.kron(v, v), np.kron(d, d))])

print("=== F. Lambda+(2) = 1/2 example: |00>, |++>, |00> - |++>")
s1 = np.eye(4)[0]
s2 = np.ones(4) / 2
s3 = s1 - s2
print("s3 unit:", np.isclose(np.linalg.norm(s3), 1), " stabilizer:", is_stab_pauli(s3, 2), " overlaps:",
      abs(s1 @ s2), abs(s1 @ s3), abs(s2 @ s3))

print("=== G. Our mod-4 constructions as a check of Prop 4.5's first clause: D7_4 = X D7_3 has class {0,4} in [0,7]")
S7 = strings(7)
w7 = S7.sum(1)
cls = (w7 % 4 == 0).astype(float)
print("1_{|x| = 0 mod 4} on 7 qubits equals D7_0 + D7_4, not D7_4:", np.allclose(cls, dicke(7, 0) + dicke(7, 4)))
print("time", round(time.time() - t0, 1))
