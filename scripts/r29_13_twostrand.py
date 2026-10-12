"""Round 29 route 13 (referee of route 05): check S0715 on the explicit two-strand chain.
Usage: uv run --with numpy python scripts/r29_13_twostrand.py L seed [full]
Builds S0662's explicit instance (m=L+3, q0=x0x1+x2, H^k_a = T^k_a cap {x_{k+2}=0}, c=0,
signs e^k_a random from seed, or all +1 if seed=0) independently of route 03's builder, then
computes with r26_04_amax: exps of L_V/L_B (pieces), with the cross rays, with the atom flats E.
"""
import sys, math, random
import numpy as np
sys.path.insert(0, "scripts")
from r26_04_amax import smith_exponents, atoms_of, I4, is_stabilizer, sigma_and_amax

L, seed = int(sys.argv[1]), int(sys.argv[2])
m = L + 3; r = max(1, math.ceil(math.log2(L + 1))); n = m + r
rng = random.Random(seed)
e = {(k, a): (1 if seed == 0 else rng.choice([1, -1])) for k in range(1, L + 1) for a in (1, 2)}
b = lambda x, j: (x >> j) & 1
F0 = {1: lambda x: b(x, 0) == 0 and b(x, 2) == 0, 2: lambda x: b(x, 0) == 1 and b(x, 2) == b(x, 1)}
T = lambda k, a: (lambda x: F0[a](x) and all(b(x, j) == 0 for j in range(3, k + 2)))
H = lambda k, a: (lambda x: T(k, a)(x) and b(x, k + 2) == 0)
N = lambda k, a: (lambda x: T(k, a)(x) and b(x, k + 2) == 1)
P = lambda x, k: x | (k << m)
code = {1: 0, -1: 2}

def state(parts):  # parts: list of (pred, level, valuefn) -> values in {0,+-1}
    v = np.zeros(1 << n, dtype=np.int64)
    for pred, k, f in parts:
        for x in range(1 << m):
            if pred(x):
                v[P(x, k)] += f(x)
    return v

def enc(v):
    assert set(np.unique(v)) <= {-1, 0, 1}, "not a +-1 state"
    return np.array([code[int(t)] if t else -1 for t in v], dtype=np.int64)

one = lambda x: 1
pieces = [state([(lambda x: True, 0, one)]),
          state([(lambda x: True, 0, lambda x: (-1) ** ((b(x, 0) * b(x, 1) + b(x, 2)) % 2))])]
names = ["u0", "u'0"]
for a in (1, 2):
    pieces.append(state([(F0[a], 0, one), (F0[a], 1, lambda x, a=a: e[(1, a)])])); names.append("B0_%d" % a)
    for k in range(1, L + 1):
        pieces.append(state([(T(k, a), k, lambda x, k=k, a=a: e[(k, a)] * (-1) ** b(x, k + 2))]))
        names.append("u'%d_%d" % (k, a))
        if k < L:
            pieces.append(state([(H(k, a), k, lambda x, k=k, a=a: e[(k, a)]),
                                 (H(k, a), k + 1, lambda x, k=k, a=a: e[(k + 1, a)])]))
            names.append("B%d_%d" % (k, a))
M = len(pieces)
cross = [pieces[names.index("u'%d_%d" % (k, a))] - pieces[names.index("B%d_%d" % (k, a))]
         for k in range(1, L) for a in (1, 2)]
E = [pieces[0]] + [state([(F0[a], 0, one)]) for a in (1, 2)]
E += [state([(f(k, a), k, one)]) for k in range(1, L + 1) for a in (1, 2) for f in (H, N)]
P_, C_, E_ = [enc(v) for v in pieces], [enc(v) for v in cross], [enc(v) for v in E]
for s in P_ + C_ + E_:
    sup = [x for x in range(1 << n) if s[x] >= 0]
    assert is_stabilizer(sup, {x: int(s[x]) for x in sup}), "non-stabilizer"
atom, sigs = atoms_of(P_ + C_ + E_)
def cols(idx): return [[(I4[sg[l]] if sg[l] >= 0 else (0, 0)) for sg in sigs] for l in idx]
nP, nC, nE = len(P_), len(C_), len(E_)
iP, iC, iE = list(range(nP)), list(range(nP, nP + nC)), list(range(nP + nC, nP + nC + nE))
f2 = {}
for s in P_:  # F2-rank of piece supports (xor basis)
    w = sum(1 << x for x in range(1 << n) if s[x] >= 0)
    while w:
        h = w.bit_length() - 1
        if h in f2: w ^= f2[h]
        else: f2[h] = w; break
print("L=%d seed=%d m=%d n=%d M=%d signs=%s atoms(K)=%d" % (L, seed, m, n, M, sorted(e.items()), len(sigs)))
print("F2-rank of piece supports:", len(f2), "(M-1 =", M - 1, ")")
print("exps_B pieces:", smith_exponents(cols(iP)))
print("exps pieces+cross rays:", smith_exponents(cols(iP + iC)))
print("exps E alone (rank, exps):", len(smith_exponents(cols(iE))), smith_exponents(cols(iE)))
x = smith_exponents(cols(iP + iE))
print("exps pieces+E (rank, max):", len(x), max(x), " dim E =", nE)
if len(sys.argv) > 3:
    out = sigma_and_amax(P_)
    print("full Sigma(V):", {k: out[k] for k in ("M", "K", "nsigma", "exps", "amax", "exps_B")})
