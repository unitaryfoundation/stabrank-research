"""Exactly determine {[phi] in P^1 : chi(phi^{ox2}) <= 2}.

phi = t|0> + |1>  (affine chart; phi=|0> is a stabilizer state, handled separately)
v = (t^2, t, t, 1) in P^3.
chi(phi^{ox2}) <= 2  iff  [v] lies on the line through two distinct 2-qubit stabilizer states.
Exact arithmetic over Q(i).
"""
import itertools, pickle, sympy
from sympy import I, Matrix, Poly, symbols, simplify, expand, N, re, im, S

t = symbols('t')

# ---------- 1. the 60 two-qubit stabilizer states, exactly ----------
Id = Matrix([[1, 0], [0, 1]]); X = Matrix([[0, 1], [1, 0]])
Y = Matrix([[0, -I], [I, 0]]); Z = Matrix([[1, 0], [0, -1]])
paulis1 = [Id, X, Y, Z]

def kron(A, B):
    return Matrix([[A[i // 2, j // 2] * B[i % 2, j % 2] for j in range(4)] for i in range(4)])

P2 = [kron(A, B) for A in paulis1 for B in paulis1]   # 16 Hermitian Paulis

vals = [S(0), S(1), S(-1), I, -I]
seen = set(); stab = []
for v in itertools.product(vals, repeat=4):
    nz = [k for k in range(4) if v[k] != 0]
    if not nz:
        continue
    c = v[nz[0]]
    w = tuple(simplify(x / c) for x in v)
    if w in seen:
        continue
    seen.add(w)
    vec = Matrix(4, 1, list(w))
    cnt = 0
    for P in P2:
        u = simplify(P * vec)
        if u == vec or u == -vec:
            cnt += 1
    if cnt == 4:
        stab.append(w)
print("number of 2-qubit stabilizer states found:", len(stab), flush=True)
assert len(stab) == 60

# ---------- 2. intersect each line with the conic ----------
v_aff = [t**2, t, t, 1]

def minors3(rows):
    M = Matrix(rows)
    return [M[:, list(cols)].det() for cols in itertools.combinations(range(4), 3)]

roots = {}          # root -> list of witnessing pairs (indices)
contains_conic = 0
for (i, s), (j, sp) in itertools.combinations(list(enumerate(stab)), 2):
    ms = [Poly(expand(m), t, domain='QQ_I') for m in minors3([list(s), list(sp), v_aff])]
    ms = [p for p in ms if not p.is_zero]
    if not ms:
        contains_conic += 1
        continue
    g = ms[0]
    for p in ms[1:]:
        g = g.gcd(p)
        if g.degree() <= 0:
            break
    if g.degree() <= 0:
        continue
    assert g.degree() <= 2
    for r in sympy.roots(g.as_expr(), t):
        r = sympy.simplify(sympy.expand(sympy.radsimp(r)))
        key = sympy.srepr(sympy.nsimplify(r))
        roots.setdefault(key, (r, []))[1].append((i, j))

print("pairs whose line contains the whole conic:", contains_conic, flush=True)
print("number of distinct affine solutions t:", len(roots), flush=True)

out = sorted((v[0] for v in roots.values()),
             key=lambda z: (round(float(N(re(z))), 9), round(float(N(im(z))), 9)))
for r in out:
    print("  t =", r, "   ~", N(r, 10))

with open('/private/tmp/claude-501/-Users-farrokhlabib-Documents-github-analytic-rank/'
          '55a755cd-9568-4231-92b0-949888b61b4f/scratchpad/roots.pkl', 'wb') as f:
    pickle.dump([sympy.srepr(r) for r in out], f)
