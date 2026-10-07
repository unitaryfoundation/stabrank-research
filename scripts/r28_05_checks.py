"""Round 28 route 05 (referee of round 25 route 04): finite checks.

A. Prop 2.1 / S0163: three varpi-adic digits of a unit lift of an F2-dependence (random test).
B. Prop 3.4 / S0167 (and S0110(iii)): for a non-affine quadratic q on F_2^{d'}, when is {q=c} a flat,
   and is the gloss "q+c is a product of two affine functions" right (or off by the constant 1)?
   Plus a direct test of chi(u)=1 for u=(g1+g2(-1)^q) 1_A over small unit sets, against the list
   of all stabilizer states on d' qubits.
C. Prop 3.8 / S0170: a d=2, d'=6 quadric Hadamard tower: independence, sum = 4*1_{q=0}, level sets.
Run: uv run --with numpy python scripts/r28_05_checks.py
"""
import itertools, random
import numpy as np

W = 1 + 1j  # varpi


def gdiv(z, w):
    """z/w in Z[i] if exact, else None."""
    q = z / w
    a, b = round(q.real), round(q.imag)
    return complex(a, b) if abs(q - complex(a, b)) < 1e-9 else None


def digits(g):
    """(beta, gamma) with g = 1 + W beta + W^2 gamma mod W^3, for a unit g in Z[i]."""
    for be in (0, 1):
        for ga in (0, 1):
            if gdiv(g - (1 + W * be + W * W * ga), W ** 3) is not None:
                return be, ga
    raise ValueError("not a unit mod W^3: %r" % g)


def congruent3(z1, z2):
    return gdiv(z1 - z2, W ** 3) is not None


def points(n):
    return [np.array(p) for p in itertools.product((0, 1), repeat=n)]


def rand_flat(n, rng):
    k = rng.randint(1, n)
    while True:
        Bm = np.array([[rng.randint(0, 1) for _ in range(n)] for _ in range(k)])
        if np.linalg.matrix_rank(Bm) == k:
            break
    base = np.array([rng.randint(0, 1) for _ in range(n)])
    pts = set()
    for c in itertools.product((0, 1), repeat=k):
        pts.add(tuple((base + np.array(c) @ Bm) % 2))
    return pts


def rand_quad(n, rng):
    lin = [rng.randint(0, 1) for _ in range(n)]
    quad = {(i, j): rng.randint(0, 1) for i in range(n) for j in range(i + 1, n)}
    c = rng.randint(0, 1)
    return lambda x: (c + sum(lin[i] * x[i] for i in range(n)) + sum(v * x[i] * x[j] for (i, j), v in quad.items())) % 2


def rand_aff(n, rng):
    lin = [rng.randint(0, 1) for _ in range(n)]
    c = rng.randint(0, 1)
    return lambda x: (c + sum(lin[i] * x[i] for i in range(n))) % 2


UNITS = [1, 1j, -1, -1j, 3, 3j, -3, 1 + 2j, 2 + 1j, 1 - 2j, 3 + 2j, 2 - 3j, 5, 1 + 4j, 4 + 3j]


def check_A(trials=300, n=5, seed=1):
    rng = random.Random(seed)
    bad = 0
    tested = 0
    for _ in range(trials):
        m = rng.randint(2, 5)
        flats = [rand_flat(n, rng) for _ in range(m)]
        lams = [rand_aff(n, rng) for _ in range(m)]
        qs = [rand_quad(n, rng) for _ in range(m)]
        gs = [rng.choice(UNITS) for _ in range(m)]
        dg = [digits(g) for g in gs]
        for x in points(n):
            tx = tuple(x)
            hs = [h for h in range(m) if tx in flats[h]]
            c = len(hs)
            if c % 2:
                continue
            u = sum(gs[h] * (1j ** lams[h](x)) * ((-1) ** qs[h](x)) for h in hs)
            O1 = sum((lams[h](x) + dg[h][0]) for h in hs) % 2
            Q = sum((qs[h](x) + lams[h](x) + dg[h][1] + dg[h][0] * lams[h](x)) for h in hs)
            rhs = W * O1 + W * W * ((c * (c - 1) // 2 + Q) % 2)
            tested += 1
            if not congruent3(u, rhs):
                bad += 1
    print("A. Prop 2.1 digits: %d points tested, %d violations" % (tested, bad))


def all_quadratics(n):
    pts = points(n)
    out = []
    for lin in itertools.product((0, 1), repeat=n):
        for quad in itertools.product((0, 1), repeat=n * (n - 1) // 2):
            pairs = list(itertools.combinations(range(n), 2))
            vals = []
            for x in pts:
                v = sum(lin[i] * x[i] for i in range(n)) + sum(quad[k] * x[i] * x[j] for k, (i, j) in enumerate(pairs))
                vals.append(v % 2)
            out.append((tuple(vals), any(quad)))
    return pts, out


def is_flat(S):
    S = list(S)
    if not S:
        return False
    b = S[0]
    diffs = {tuple((np.array(p) - np.array(b)) % 2) for p in S}
    for d1 in diffs:
        for d2 in diffs:
            if tuple((np.array(d1) + np.array(d2)) % 2) not in diffs:
                return False
    return True


def affine_products(n, pts):
    prods = set()
    affs = []
    for lin in itertools.product((0, 1), repeat=n):
        for c in (0, 1):
            affs.append(tuple((c + sum(lin[i] * x[i] for i in range(n))) % 2 for x in pts))
    for a in affs:
        for b in affs:
            prods.add(tuple(u * v for u, v in zip(a, b)))
    return prods


def stabilizer_states(n):
    """All stabilizer states on n qubits (unnormalised, value 1 at a base point), as tuples."""
    pts = points(n)
    idx = {tuple(p): i for i, p in enumerate(pts)}
    states = set()
    # flats: subspaces by generator matrices (row-reduced), cosets by representatives
    for k in range(0, n + 1):
        for rows in itertools.product((0, 1), repeat=k * n):
            Bm = np.array(rows).reshape(k, n) if k else np.zeros((0, n), int)
            if k and np.linalg.matrix_rank(Bm) < k:
                continue
            # canonical check: only use reduced echelon forms to avoid duplicates (dedupe via set anyway)
            for base in pts:
                for cs in itertools.product(range(4), repeat=k):
                    for Js in itertools.product((0, 1), repeat=k * (k - 1) // 2):
                        vec = [0j] * len(pts)
                        pairs = list(itertools.combinations(range(k), 2))
                        for y in itertools.product((0, 1), repeat=k):
                            x = tuple((base + np.array(y) @ Bm) % 2) if k else tuple(base)
                            e = sum(cs[i] * y[i] for i in range(k)) + 2 * sum(Js[t] * y[i] * y[j] for t, (i, j) in enumerate(pairs))
                            vec[idx[x]] = 1j ** (e % 4)
                        # normalise global phase: first nonzero entry = 1
                        f = next(v for v in vec if v != 0)
                        states.add(tuple(complex(round((v / f).real, 6), round((v / f).imag, 6)) for v in vec))
            if k > 2:
                break  # for n<=3 the k=3 case is the full space, handled with base=0 only once below
    return states


def rank_one(u, states):
    f = next((v for v in u if abs(v) > 1e-9), None)
    if f is None:
        return False
    key = tuple(complex(round((v / f).real, 6) + 0.0, round((v / f).imag, 6) + 0.0) for v in u)
    return key in states


def check_B(n=3):
    pts, quads = all_quadratics(n)
    prods = affine_products(n, pts)
    states = stabilizer_states(n)
    print("B. %d stabilizer-state vectors on %d qubits (expected 1080 for n=3)" % (len(states), n))
    gloss_ok = gloss_shift_ok = 0
    gloss_bad = gloss_shift_bad = 0
    p34_bad = p34_tested = 0
    rigid_bad = 0
    for vals, nonaff in quads:
        if not nonaff:
            continue
        for c in (0, 1):
            L = [pts[i] for i, v in enumerate(vals) if v == c]
            fl = is_flat(L)
            prod_c = tuple((v + c) % 2 for v in vals) in prods
            prod_c1 = tuple((v + c + 1) % 2 for v in vals) in prods
            if fl == prod_c:
                gloss_ok += 1
            else:
                gloss_bad += 1
            if fl == prod_c1:
                gloss_shift_ok += 1
            else:
                gloss_shift_bad += 1
        rigid = not (tuple(vals) in prods or tuple((v + 1) % 2 for v in vals) in prods)
        for g1 in UNITS[:8]:
            for g2 in UNITS[:8]:
                u = [g1 + g2 * ((-1) ** v) for v in vals]
                r1 = rank_one(u, states)
                # Prop 3.4 prediction
                pred = False
                for sgn, cc in ((1, 0), (-1, 1)):  # g1 = g2 kills {q=1} (survivor {q=0}); g1 = -g2 kills {q=0}
                    if abs(g1 - sgn * g2) < 1e-9:
                        surv = [pts[i] for i, v in enumerate(vals) if v == cc]
                        pred = pred or is_flat(surv)
                p34_tested += 1
                if r1 != pred:
                    p34_bad += 1
                    if p34_bad <= 3:
                        print("   mismatch: q=%s g1=%s g2=%s rank1=%s pred=%s" % (vals, g1, g2, r1, pred))
                if rigid and r1:
                    rigid_bad += 1
    print("B. gloss '{q=c} flat iff q+c affine product': agree %d, disagree %d" % (gloss_ok, gloss_bad))
    print("B. gloss '{q=c} flat iff q+c+1 affine product': agree %d, disagree %d" % (gloss_shift_ok, gloss_shift_bad))
    print("B. Prop 3.4 rank-1 criterion: %d (q,g1,g2) tested, %d mismatches; rigid pairs with rank 1: %d" % (p34_tested, p34_bad, rigid_bad))


def alt_rank(quadcoef, n):
    Bm = np.zeros((n, n), int)
    for (i, j), v in quadcoef.items():
        Bm[i, j] = Bm[j, i] = v
    # rank over F2
    M = Bm.copy() % 2
    r = 0
    rows, cols = M.shape
    for cidx in range(cols):
        piv = next((i for i in range(r, rows) if M[i, cidx]), None)
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        for i in range(rows):
            if i != r and M[i, cidx]:
                M[i] ^= M[r]
        r += 1
    return r


def check_C(n=6, seed=3):
    rng = random.Random(seed)
    pairs = list(itertools.combinations(range(n), 2))
    pts = points(n)
    while True:
        qc = [{p: rng.randint(0, 1) for p in pairs} for _ in range(2)]
        qsum = {p: (qc[0][p] + qc[1][p]) % 2 for p in pairs}
        if alt_rank(qc[0], n) == 6 and alt_rank(qc[1], n) == 6 and alt_rank(qsum, n) == 6:
            break
    def ev(qd, x):
        return sum(v * x[i] * x[j] for (i, j), v in qd.items()) % 2
    vecs = []
    for eps in itertools.product((0, 1), repeat=2):
        vecs.append([(-1) ** ((eps[0] * ev(qc[0], x) + eps[1] * ev(qc[1], x)) % 2) for x in pts])
    rk = np.linalg.matrix_rank(np.array(vecs, float))
    tot = np.sum(np.array(vecs), axis=0)
    ind = [4 if (ev(qc[0], x) == 0 and ev(qc[1], x) == 0) else 0 for x in pts]
    levels = {(ev(qc[0], x), ev(qc[1], x)) for x in pts}
    print("C. Prop 3.8 d=2, d'=6: rank of the 4 pieces = %d, sum == 4*1_{q=0}: %s, level sets hit: %d/4" % (rk, list(tot) == ind, len(levels)))


if __name__ == "__main__":
    check_A()
    check_B()
    check_C()
