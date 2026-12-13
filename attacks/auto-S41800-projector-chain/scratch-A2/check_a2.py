"""Referee A2: independent small-case check of Sections 2-5 of the S47824/S47825/S47827 proof.
k=3, D=span{110,011} (r=2).  Pure Python (numpy is not in the uv environment)."""
import itertools, math, cmath
from fractions import Fraction as Fr
from random import Random

rng = Random(20261213)
k, r = 3, 2
N = 2 ** k
NN = N * N
dot = lambda u, v: bin(u & v).count("1") & 1
D = [0b000, 0b110, 0b011, 0b101]
assert all((a ^ b) in D for a in D for b in D)
zeros = lambda m, n: [[0.0] * n for _ in range(m)]
def mm(A, B):
    Bt = list(zip(*B))
    return [[sum(x * y for x, y in zip(row, col) if x != 0) for col in Bt] for row in A]
tr = lambda A: [list(c) for c in zip(*A)]
fro = lambda A: math.sqrt(sum(abs(x) ** 2 for row in A for x in row))
def close(A, B, tol=1e-9):
    return all(abs(x - y) < tol for ra, rb in zip(A, B) for x, y in zip(ra, rb))
def lin(terms):                               # sum of coeff * matrix
    out = zeros(len(terms[0][1]), len(terms[0][1][0]))
    for cf, Mx in terms:
        for i, row in enumerate(Mx):
            oi = out[i]
            for j, x in enumerate(row):
                if x != 0:
                    oi[j] += cf * x
    return out

def swap(d):                                  # S_d |u,v>: exchange bits of u,v at positions of d
    P = zeros(NN, NN)
    for u in range(N):
        for v in range(N):
            t = d & (u ^ v)
            P[(u ^ t) * N + (v ^ t)][u * N + v] = 1.0
    return P
def bell(x, y):                               # B_a = 2^{-k/2} sum_b (-1)^{b.y} |b, b+x>
    w = [0.0] * NN
    for b in range(N):
        w[b * N + (b ^ x)] = (-1) ** dot(b, y) / math.sqrt(N)
    return w

S = {d: swap(d) for d in D}
labels = [(x, y) for x in range(N) for y in range(N)]       # label index j = x*N + y
Bcols = [bell(x, y) for (x, y) in labels]
Bm = tr(Bcols)                                              # columns B_a
I64 = [[1.0 if i == j else 0.0 for j in range(NN)] for i in range(NN)]
assert close(mm(Bcols, Bm), I64)                            # real orthonormal
sectors = {}
for j, (x, y) in enumerate(labels):
    for d in D:                                             # eigenvalue (-1)^{d.(x*y)}
        Sv = [sum(a * b for a, b in zip(row, Bcols[j]) if a) for row in S[d]]
        assert all(abs(p - (-1) ** dot(d, x & y) * q) < 1e-12 for p, q in zip(Sv, Bcols[j]))
    sectors.setdefault(tuple((-1) ** dot(d, x & y) for d in D), []).append(j)
assert len(sectors) == 2 ** r                               # every character of D occurs
sig, sec = min(sectors.items(), key=lambda kv: len(kv[1]))
print("sector sizes", sorted(len(v) for v in sectors.values()), "bound", 2 ** (2 * k - r))
assert 1 <= len(sec) <= 2 ** (2 * k - r)
sigma = dict(zip(D, sig))
U = zeros(NN, NN)
for j in sec:
    for i in range(NN):
        U[i][j] = Bcols[j][i]
UUt = mm(U, tr(U))
assert close(UUt, lin([(sigma[d] / 2 ** r, S[d]) for d in D]))               # (2), first
rest = lin([(sigma[d], S[d]) for d in D if d])
assert close(I64, lin([(2 ** r, UUt), (-1, rest)]))                          # (2), second
assert close(mm(UUt, UUt), UUt)                             # projector, so ||U||_op = 1
print("equation (2) OK; |S| =", len(sec))

# ---- hashes: ell = 2k-r+1 bits, J = 2k+1 linear hashes isolating every a in the sector
ell, J = 2 * k - r + 1, 2 * k + 1
NL = 2 ** ell
hval = lambda Hm, j: sum(dot(row, j) << t for t, row in enumerate(Hm))   # rows = masks on 2k bits
tries = 0
while True:
    tries += 1
    Hs = [[rng.randrange(2 ** (2 * k)) for _ in range(ell)] for _ in range(J)]
    assign = {}
    for j in sec:
        for t, Hm in enumerate(Hs):
            if sum(hval(Hm, j2) == hval(Hm, j) for j2 in sec) == 1:
                assign[j] = t
                break
    if len(assign) == len(sec):
        break
Ldec = [{hval(Hm, j): j for j in sec if assign[j] == t} for t, Hm in enumerate(Hs)]  # bucket -> label
for t, Ld in enumerate(Ldec):                 # partial isometry: distinct buckets -> distinct labels
    assert len(set(Ld.values())) == len(Ld) == sum(1 for j in sec if assign[j] == t)
def decode(Vt, Ld):                           # (I x L_h) applied to an NN x NL matrix
    out = [[0.0] * NN for _ in range(NN)]
    for bucket, j in Ld.items():
        for i in range(NN):
            out[i][j] = Vt[i][bucket]
    return out
V = []
for Hm in Hs:                                 # V_h = sum_{a in S} B_a (x) |h(a)>
    Vt = zeros(NN, NL)
    for j in sec:
        hb = hval(Hm, j)
        for i in range(NN):
            Vt[i][hb] += Bcols[j][i]
    V.append(Vt)
assert close(U, lin([(1, decode(Vt, Ld)) for Vt, Ld in zip(V, Ldec)]))       # U = sum (I x L_h) V_h
print("decoding identity OK; J =", J, " ell =", ell, " hash draws:", tries)

# ---- Section 3: M_h gate by gate ----------------------------------------------------
had = lambda y, b: (-1) ** dot(y, b) / math.sqrt(N)
HadY, CN, SW = zeros(NN, NN), zeros(NN, NN), zeros(NN, NN)
for x in range(N):
    for b in range(N):
        CN[(x ^ b) * N + b][x * N + b] = 1.0          # CNOTs from the y register into x
        SW[b * N + x][x * N + b] = 1.0                # register reorder
        for y in range(N):
            HadY[x * N + b][x * N + y] = had(y, b)    # Hadamards on y
Cl = mm(SW, mm(CN, HadY))
assert close(Cl, Bm)                                   # |a> -> B_a is this Clifford
bra = [0.0] * N
for d in D:
    bra[d] = sigma[d] / 2 ** (r / 2)                   # normalised stabilizer bra on z
assert abs(sum(b * b for b in bra) - 1) < 1e-12

def M(Hm, psi):                                        # psi[(x*N+y)*N+z]; returns NN x NL matrix
    A = [sum(psi[a * N + z] * bra[z] for z in D) for a in range(NN)]      # project z
    W = {(a, a): A[a] for a in range(NN) if A[a] != 0}                    # CNOT copy into |0^{2k}>
    Z = {(a, a2, hval(Hm, a)): v for (a, a2), v in W.items()}             # h(a) into fresh bits
    P = [[0.0] * NL for _ in range(NN)]
    for (a, a2, hb), v in Z.items():                   # postselect work register on <+|^{2k}
        P[a][hb] += v / 2 ** k
    out = [[0.0] * NL for _ in range(NN)]              # Clifford |a> -> B_a on the label register
    for a in range(NN):
        for hb in range(NL):
            if P[a][hb] != 0:
                for i in range(NN):
                    if Cl[i][a] != 0:
                        out[i][hb] += Cl[i][a] * P[a][hb]
    return out

c = [(-1) ** dot(z, x & y) / 2 ** (1.5 * k) for x in range(N) for y in range(N) for z in range(N)]
assert abs(sum(v * v for v in c) - 1) < 1e-12
for Hm, Vt in zip(Hs, V):                              # M_h c_k = 2^{(r-5k)/2} V_h
    assert close(M(Hm, c), [[2 ** ((r - 5 * k) / 2) * v for v in row] for row in Vt], 1e-12)
print("M_h c_k = 2^{(r-5k)/2} V_h OK for all", J, "hashes")

cols = []                                              # Gram matrix of M_h, sparse columns
for q in range(N ** 3):
    e = [0.0] * N ** 3
    e[q] = 1.0
    out = M(Hs[0], e)
    cols.append({(i, hb): out[i][hb] for i in range(NN) for hb in range(NL) if out[i][hb] != 0})
okG = True
for q1 in range(N ** 3):
    for q2 in range(N ** 3):
        gq = sum(v * cols[q2].get(key, 0.0) for key, v in cols[q1].items())
        want = bra[q1 % N] * bra[q2 % N] / 4 ** k if q1 // N == q2 // N else 0.0
        okG = okG and abs(gq - want) < 1e-12
assert okG      # M^t M = 2^{-2k} (1 (x) |bra><bra|): so ||M_h||_op = 2^{-k} exactly (claimed <= 1)
print("||M_h||_op = 2^-k =", 2.0 ** -k, "exactly (the proof only uses <= 1)")

worst = 0.0
e_bd = J * 2 ** (-(k + r) / 2)
for trial in range(4):                                 # complex noise of norm exactly 2^{-3k}
    g = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(N ** 3)]
    gn = math.sqrt(sum(abs(v) ** 2 for v in g))
    f = [cv + gv / gn * 2.0 ** (-3 * k) for cv, gv in zip(c, g)]
    Vh = [[[2 ** ((5 * k - r) / 2) * v for v in row] for row in M(Hm, f)] for Hm in Hs]
    for a, b in zip(Vh, V):
        assert fro(lin([(1, a), (-1, b)])) <= 2 ** (-(k + r) / 2) + 1e-12
    Uh = lin([(1, decode(a, Ld)) for a, Ld in zip(Vh, Ldec)])
    assert fro(lin([(1, Uh), (-1, U)])) <= e_bd
    X = lin([(2 ** r, mm(Uh, tr(Uh))), (-1, rest)])    # ordinary transpose, no conjugation
    # entry check of the contraction: X[(u,v),(w,z)] = 2^r sum_a Uh[(u,v),a] Uh[(w,z),a] - rest
    for (p, q) in [(0, 0), (5, 9), (17, 40), (63, 62)]:
        assert abs(X[p][q] - (2 ** r * sum(Uh[p][a] * Uh[q][a] for a in range(NN)) - rest[p][q])) < 1e-9
    err = fro(lin([(1, X), (-1, I64)]))
    assert err <= 2 ** r * (2 * e_bd + e_bd ** 2)
    worst = max(worst, err)
print("section 3 OK; worst ||X-Y||_F =", worst, " bound (3) =", 2 ** r * (2 * e_bd + e_bd ** 2), " ||Y||_F =", N)

# ---- Section 4: geometry, weights, swap cost, exponents -----------------------------
A_, B_, O_, A2, B2 = (0.6, 0.8), (-0.6, 0.8), (0.0, 0.0), (-0.6, -0.8), (0.6, -0.8)
dist = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1])
assert abs(dist(A_, B_) - 1.2) < 1e-12 and abs(dist(A_, O_) - 1) < 1e-12
assert abs((dist(A_, B_) + dist(A_, O_) + dist(B_, O_)) / 2 - 1.6) < 1e-12      # triangle 8/5
assert abs((dist(A2, B2) + dist(A2, O_) + dist(B2, O_)) / 2 - 1.6) < 1e-12      # second triangle
assert abs(dist(A_, B_) + dist(A_, B2) - 2.8) < 1e-12                           # rectangle 14/5
assert abs(dist(A_, A2) - 2) < 1e-12 and abs(dist(B_, B2) - 2) < 1e-12          # identity wires
assert abs(dist(A_, B2) - 1.6) < 1e-12 and abs(dist(B_, A2) - 1.6) < 1e-12      # swapped wires
wA, wB, wO = Fr(3, 5), Fr(3, 5), Fr(2, 5)
assert (wA + wB, wA + wO, wB + wO, wA + wB + wO) == (Fr(6, 5), 1, 1, Fr(8, 5))
best, kk, ll = 0, 4, 6                               # brute force over normal forms on (4,4,6) qubits
for eab, eao, ebo, g in itertools.product(range(kk + 1), repeat=4):
    if eab + eao + g <= kk and eab + ebo + g <= kk and eao + ebo + g <= ll:
        best = max(best, Fr(6, 5) * eab + eao + ebo + Fr(8, 5) * g)
print("max normal-form value on (4,4,6):", best, " weight bound:", wA * kk + wB * kk + wO * ll)
assert best <= wA * kk + wB * kk + wO * ll
assert 2 * Fr(-2, 5) / Fr(14, 5) == Fr(-4, 14) and 2 * Fr(8, 5) / Fr(14, 5) == Fr(16, 14)
assert Fr(-4, 5) / Fr(14, 5) == Fr(-2, 7)                       # swap: 2^{-2|d|/7}
assert Fr(1, 16) - Fr(1, 4) * Fr(2, 7) == Fr(-1, 112)           # r - k/14 <= -k/112
h2 = lambda p: -p * math.log2(p) - (1 - p) * math.log2(1 - p)
print("code: 1/16 - (1 - h2(1/4)) =", 1 / 16 - (1 - h2(0.25)), "(must be < 0)")
assert Fr(1, 16) * Fr(1, 4) == Fr(1, 64) and Fr(1, 64) / 7 == Fr(1, 448) and Fr(1, 64) / 3 == Fr(1, 192)

# ---- Section 5: seven-T identity as a circuit, prefix inequality, Liu rounding --------
for a, b, cc in itertools.product((0, 1), repeat=3):
    assert 4 * a * b * cc == a + b + cc - (a ^ b) - (a ^ cc) - (b ^ cc) + (a ^ b ^ cc)
    ph = cmath.exp(1j * math.pi / 4 * (a + b + cc - (a ^ b) - (a ^ cc) - (b ^ cc) + (a ^ b ^ cc)))
    assert abs(ph - (-1) ** (a * b * cc)) < 1e-12           # 4 T and 3 T^dagger on parities = CCZ
w8 = cmath.exp(1j * math.pi / 4)
assert abs(w8.conjugate() - (-1j) * w8) < 1e-12              # T^dagger = S^dagger T on |1>
c2 = math.cos(math.pi / 8) ** 2
assert all(1 - c2 ** m > 2.0 ** (-4 * m) for m in range(1, 200))      # B = 2: chi_{2^{-2m}}(T^m) >= 2
print("B=1 at m=1: 1-cos^2(pi/8) =", 1 - c2, "< 2^-2: chi_{1/2}(T) = 1, so B=1 would fail; B=2 is needed")
for m in (10, 31, 100, 1000, 12345):                                   # 3*ceil(A k) <= m
    for Ac in (0.4, 1.0, 7.3, 50.0):
        kq = math.floor((m - 3) / (3 * Ac))
        assert 3 * math.ceil(Ac * kq) <= m
print("ALL CHECKS PASSED")
