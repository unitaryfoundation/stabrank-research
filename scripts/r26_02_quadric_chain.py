"""r26_02_quadric_chain.py  (round 26 route 02, section 4)

Smallest quadric chain (route 03 Q 2.8 / S0147 shape), depth 4, multiplicity <= 3,
on F_2^7 with coordinates y1..y6 (bits 0..5) and z (bit 6):
  A = {z=0},  q = y1 y2 + y3 y4  (rank 4: both level sets non-flat, rigid pair)
  s1 = 1_A, s2 = (-1)^q 1_A                      coefficients 1/4, 1/4   (v = -4)
  Z = A cap {q=0} = F1 + F2 + F3 + F4 (flats):
     F1 = {z=0,y1=0,y3=0}, F2 = {z=0,y1=1,y2=0,y3=0}, F3 = {z=0,y1=0,y3=1,y4=0},
     F4 = {z=0,y1=1,y3=1,y2=y4}
  B1 = {y1=0,y3=0} (sticks out to G = {z=1,y1=0,y3=0}), B2=F2, B3=F3, B4=F4   coeff -1/2
  C  = (-1)^{q'} 1_G, q' = y2 y4 + y5 y6 (rank 4 on G)                         coeff -1/2
Target t = sum = -1_{G cap {q'=0}} (integral).  Computes, in exact Gaussian-rational
arithmetic: independence, multiplicities, the elementary divisors of L_V/L_B, all
stabilizer states of V (pivot enumeration, exact Clifford-phase test), L_S(V),
e_min(V,t) and a_max(V).
"""
from fractions import Fraction as Fr
import itertools, sys

n = 7; N = 1 << n
bit = lambda x, j: (x >> j) & 1
y = lambda x, k: bit(x, k - 1)       # y1..y6
zc = lambda x: bit(x, 6)

def piece(cond, phase=lambda x: 0):  # phase exponent of i
    return [(1j ** 0, ) and ((phase(x) % 4) + 1 if cond(x) else 0) for x in range(N)]

q = lambda x: (y(x,1)*y(x,2) + y(x,3)*y(x,4)) % 2
qp = lambda x: (y(x,2)*y(x,4) + y(x,5)*y(x,6)) % 2
P = {
 's1': piece(lambda x: zc(x)==0),
 's2': piece(lambda x: zc(x)==0, lambda x: 2*q(x)),
 'B1': piece(lambda x: y(x,1)==0 and y(x,3)==0),
 'B2': piece(lambda x: zc(x)==0 and y(x,1)==1 and y(x,2)==0 and y(x,3)==0),
 'B3': piece(lambda x: zc(x)==0 and y(x,1)==0 and y(x,3)==1 and y(x,4)==0),
 'B4': piece(lambda x: zc(x)==0 and y(x,1)==1 and y(x,3)==1 and y(x,2)==y(x,4)),
 'C' : piece(lambda x: zc(x)==1 and y(x,1)==0 and y(x,3)==0, lambda x: 2*qp(x)),
}
names = list(P)
coef = {'s1': Fr(1,4), 's2': Fr(1,4), 'B1': Fr(-1,2), 'B2': Fr(-1,2), 'B3': Fr(-1,2), 'B4': Fr(-1,2), 'C': Fr(-1,2)}

# ---------------- Gaussian rationals as pairs (Fr, Fr) -----------------
I4 = [(Fr(1),Fr(0)), (Fr(0),Fr(1)), (Fr(-1),Fr(0)), (Fr(0),Fr(-1))]
def val(code): return (Fr(0),Fr(0)) if code == 0 else I4[code-1]
def add(a,b): return (a[0]+b[0], a[1]+b[1])
def sub(a,b): return (a[0]-b[0], a[1]-b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def inv(a):
    d = a[0]*a[0]+a[1]*a[1]; return (a[0]/d, -a[1]/d)
def iszero(a): return a[0]==0 and a[1]==0
def v2(k):  # 2-adic valuation of nonzero integer
    k = abs(k); c = 0
    while k % 2 == 0: k //= 2; c += 1
    return c
def vpi(a):  # (1+i)-adic valuation of a nonzero Gaussian rational
    if iszero(a): return 10**9
    import math
    d = math.lcm(a[0].denominator, a[1].denominator)
    A, B = int(a[0]*d), int(a[1]*d)
    return v2(A*A+B*B) - 2*v2(d)

E = [[val(P[nm][x]) for nm in names] for x in range(N)]
# multiplicity
mu = max(sum(1 for nm in names if P[nm][x]) for x in range(N))
# target
t = [ (Fr(0),Fr(0)) ]*N
for x in range(N):
    s = (Fr(0),Fr(0))
    for j,nm in enumerate(names): s = add(s, mul((coef[nm],Fr(0)), E[x][j]))
    t[x] = s
integral = all(vpi(z) >= 0 for z in t)
print("max multiplicity", mu, "| target integral:", integral,
      "| target values:", sorted({(str(z[0]),str(z[1])) for z in t}))

# ---------------- linear algebra over Q(i) -----------------------------
def rref(M):
    M = [row[:] for row in M]; piv = []; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if not iszero(M[i][c])), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        ip = inv(M[r][c]); M[r] = [mul(ip, z) for z in M[r]]
        for i in range(len(M)):
            if i != r and not iszero(M[i][c]):
                f = M[i][c]; M[i] = [sub(a, mul(f, b)) for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    return M, piv
k = len(names)
# independence: rank of E (rows=points) ; choose pivot rows
ET = [[E[x][j] for x in range(N)] for j in range(k)]
_, pivpts = rref(ET)
print("rank", len(pivpts), "of", k, "| pivot points", pivpts)
assert len(pivpts) == k

def solve(Msq, rhs):  # Msq k x k, returns x with Msq x = rhs
    aug = [Msq[i][:] + [rhs[i]] for i in range(k)]
    R_, piv = rref(aug)
    return [R_[i][k] for i in range(k)]
Epiv = [E[x] for x in pivpts]

# ---------------- stabilizer states in V (pivot enumeration) -----------
def is_clifford(vec):
    supp = [x for x in range(N) if not iszero(vec[x])]
    if not supp: return False
    a0 = supp[0]; D = [x ^ a0 for x in supp]
    # flat test
    Ds = set(D)
    if len(Ds) & (len(Ds)-1): return False
    for u in D:
        for w in D:
            if (u ^ w) not in Ds: return False
    # values: must be c * mu4 with c = vec[a0]
    c = vec[a0]; ic = inv(c); m = {}
    for x in supp:
        r = mul(vec[x], ic)
        if r not in I4: return False
        m[x ^ a0] = I4.index(r)       # exponent of i, Z4
    # coordinates on the linear part
    basis = []; span = {0}
    for d in D:
        if d not in span: basis.append(d); span |= {s ^ d for s in span}
    dim = len(basis); coords = {}
    for cc in range(1 << dim):
        vv = 0
        for j in range(dim):
            if (cc >> j) & 1: vv ^= basis[j]
        coords[cc] = vv
    lam = [m[coords[cc]] % 2 for cc in range(1 << dim)]
    qq = [((m[coords[cc]] - lam[cc]) // 2) % 2 for cc in range(1 << dim)]
    def deg(f):
        g = f[:]
        for j in range(dim):
            for cc in range(1 << dim):
                if (cc >> j) & 1: g[cc] ^= g[cc ^ (1 << j)]
        return max([bin(cc).count('1') for cc in range(1 << dim) if g[cc]] + [-1])
    return deg(lam) <= 1 and deg(qq) <= 2

vals = [(Fr(0),Fr(0))] + I4
states = []   # coordinate vectors
seen = set()
for assign in itertools.product(range(5), repeat=k):
    nz = [a for a in assign if a]
    if not nz or nz[0] != 1: continue
    rhs = [vals[a] for a in assign]
    cvec = solve(Epiv, rhs)
    vec = [(Fr(0),Fr(0))]*N
    for x in range(N):
        s = (Fr(0),Fr(0))
        for j in range(k):
            if not iszero(E[x][j]) and not iszero(cvec[j]): s = add(s, mul(E[x][j], cvec[j]))
        vec[x] = s
    if is_clifford(vec):
        key = tuple(cvec)
        if key not in seen:
            seen.add(key); states.append(cvec)
print("stabilizer rays in V:", len(states))

# ---------------- DVR module computations ------------------------------
def module_basis(gens):
    """R-basis (k vectors) of the R-module generated by gens (full rank), via
    elimination with minimal-valuation pivots (R a DVR)."""
    G = [g[:] for g in gens]; basis = []
    cols = list(range(k))
    for c in range(k):
        cand = [i for i in range(len(G)) if not iszero(G[i][c])]
        if not cand: raise ValueError("not full rank")
        p = min(cand, key=lambda i: vpi(G[i][c]))
        pr = G[p]; basis.append(pr)
        ip = inv(pr[c]); newG = []
        for i in range(len(G)):
            if i == p: continue
            f = mul(G[i][c], ip)          # valuation >= 0 by pivot choice
            newG.append([sub(a, mul(f, b)) for a, b in zip(G[i], pr)])
        G = newG
    return basis   # triangular: basis[c] has pivot in column c, zeros before? (upper staircase)

def coords_in(basis, vec):
    # solve vec = sum a_c basis[c]; basis is staircase (basis[c][c'] = 0 for c' < c)
    a = [None]*k; r = vec[:]
    for c in range(k):
        a[c] = mul(r[c], inv(basis[c][c]))
        r = [sub(x, mul(a[c], b)) for x, b in zip(r, basis[c])]
    assert all(iszero(z) for z in r)
    return a

unit = lambda j: [(Fr(1),Fr(0)) if i == j else (Fr(0),Fr(0)) for i in range(k)]
LB = [unit(j) for j in range(k)]
LS = module_basis(LB + states)        # L_S(V) contains L_B (pieces are states of V)
# L_V: c with E c integral.  Generators: L_B plus solutions of pivot systems with
# integral right sides that stay integral everywhere -> compute via dual: use SNF of E.
def snf_exponents(rows):
    """valuations of elementary divisors of a matrix (list of rows) over R."""
    M = [r[:] for r in rows]; ex = []
    while M and M[0]:
        best = None
        for i, r in enumerate(M):
            for j, z in enumerate(r):
                if not iszero(z):
                    vz = vpi(z)
                    if best is None or vz < best[0]: best = (vz, i, j)
        if best is None: break
        vz, i, j = best; ex.append(vz)
        pr = M[i]; ip = inv(pr[j])
        M2 = []
        for i2, r in enumerate(M):
            if i2 == i: continue
            f = mul(r[j], ip)
            M2.append([sub(a, mul(f, b)) for a, b in zip(r, pr)])
        # delete column j
        M = [r[:j] + r[j+1:] for r in M2]
    return ex
exE = snf_exponents([row for row in E if any(not iszero(z) for z in row)])
print("elementary divisors of E (L_V/L_B):", sorted(exE))
# L_S/L_B exponents: matrix of LS basis in unit coords; quotient L_S/L_B ~ inverse
Mls = LS
# exponents of L_S/L_B = -valuations of SNF of Mls
exLS = snf_exponents(Mls)
print("SNF valuations of L_S basis (negative = L_S bigger than L_B):", sorted(exLS))
b = [(coef[nm], Fr(0)) for nm in names]
cb = coords_in(LS, b)
emin = max(0, -min(vpi(z) for z in cb))
print("presented depth:", max(0, -min(vpi(z) for z in b)), "| e_min(V,t) =", emin)
# a_max(V): exponent of L_V/L_S = max over L_V generators. L_V/L_B exponents a_i = exE;
# L_V = {c : E c integral}; compute generators from SNF transform: brute force via
# a_max = max_j (-(min valuation of coords in LS of columns of E^{-1}-type vectors)).
# Use: L_V generated by L_B and E_piv^{-1} applied to integral vectors restricted ... we
# compute instead a_max as max over the k unit-pivot preimages scaled to be integral.
# (Exact: L_V = {c : E c in R^N}; take its basis via module_basis on the dual system.)
# Dual approach: L_V^* = R-span of the rows of E (as functionals on coordinates).
rowsE = [row for row in E if any(not iszero(z) for z in row)]
Rb = module_basis(rowsE)          # basis of the R-span of rows: functionals
# L_V = {c : f(c) in R for f in Rb} = dual lattice; its basis = columns of Rb^{-1}
# invert Rb (k x k)
Minv = []
for j in range(k):
    e_j = unit(j)
    # solve Rb * c = e_j
    aug = [Rb[i][:] + [e_j[i]] for i in range(k)]
    R_, _ = rref(aug); Minv.append([R_[i][k] for i in range(k)])
LVgens = Minv                      # c_j with f_i(c_j) = delta_ij
amax = max(max(0, -min(vpi(z) for z in coords_in(LS, c))) for c in LVgens)
print("a_max(V) =", amax)
