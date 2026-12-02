"""Referee check for S0321, written from scratch (no code from the original evidence).

Exact enumeration of all decompositions of g2 (x) g2 (4 qubits, g2 = |00>+|01>+|10>) into at
most three stabilizer states.  Run:  python -u enum_g2g2.py

Exactness.  Stabilizer amplitudes are Gaussian integers (0, +-1, +-i up to normalization), and
so is every quotient vector below; all decisions are made with integers.  Bucketing uses the
ring map Z[i] -> F_P, a + b i -> a + b*IOTA (IOTA^2 = -1 mod P).  If a + b i != 0 and
a^2 + b^2 < P then a + b*IOTA != 0 mod P (its product with a - b*IOTA is a^2 + b^2).  All
entries here have |re|, |im| <= 24 and all 2x2 minors <= 2*24*24*2 < sqrt(P/2), so a vector is
zero iff it is zero mod P, and two vectors are proportional over Q(i) iff they are mod P.  A
mod-P ray is hashed to a 60-bit key; equal rays always get equal keys, and every pair of equal
keys that the method relies on is re-checked by exact integer cross-multiplication (assert).
"""
import itertools, random, time
from fractions import Fraction
import numpy as np

DIM, P, RAD = 16, 1_000_000_009, 24          # P prime, P = 1 mod 4; RAD bounds the entries
IOTA = next(pow(g, (P - 1) // 4, P) for g in range(2, 99) if pow(g, (P - 1) // 2, P) == P - 1)
assert IOTA * IOTA % P == P - 1
UNIT = [(1, 0), (0, 1), (-1, 0), (0, -1)]       # i^e, e = 0..3


def gm(ar, ai, br, bi):                         # Gaussian product (scalars or arrays)
    return ar * br - ai * bi, ar * bi + ai * br


def gsub(x, y):
    return x[0] - y[0], x[1] - y[1]


def gp(re, im):                                 # image in F_P
    return (re + IOTA * im) % P


def stabilizer_codes():
    """Rays sum_t i^{a.t} (-1)^{sum_{j<k} Q_jk t_j t_k} |c + B t> on affine subspaces c + <B>,
    c the least point; entry e in 0..3 means i^e, -1 means zero; first nonzero entry is 1."""
    subs, stack = set(), [frozenset([0])]
    while stack:
        L = stack.pop()
        if L not in subs:
            subs.add(L)
            stack.extend(L | frozenset(l ^ x for l in L) for x in range(DIM) if x not in L)
    assert len(subs) == 67                      # 1 + 15 + 35 + 15 + 1 linear subspaces
    codes = []
    for L in subs:
        B, span = [], {0}
        for x in sorted(L):
            if x not in span:
                B.append(x); span |= {s ^ x for s in span}
        k, prs = len(B), list(itertools.combinations(range(len(B)), 2))
        pts = []
        for t in itertools.product((0, 1), repeat=k):
            x = 0
            for j in range(k):
                x ^= B[j] if t[j] else 0
            pts.append((t, x))
        for c in range(DIM):
            if c != min(c ^ l for l in L):
                continue
            for a in itertools.product(range(4), repeat=k):
                for Q in itertools.product((0, 1), repeat=len(prs)):
                    amp = [-1] * DIM
                    for t, x in pts:
                        e = sum(a[j] * t[j] for j in range(k))
                        e += 2 * sum(q * t[j] * t[l] for q, (j, l) in zip(Q, prs))
                        amp[c ^ x] = e % 4
                    codes.append(tuple(amp))
    return codes


T0 = time.time()
CODES = stabilizer_codes()
N = len(CODES)
print("generated rays:", N, " distinct:", len(set(CODES)), " expected 2^4*3*5*9*17 =", 16 * 3 * 5 * 9 * 17)
assert N == len(set(CODES)) == 36720
SR = np.array([[UNIT[e][0] if e >= 0 else 0 for e in c] for c in CODES], dtype=np.int64)
SI = np.array([[UNIT[e][1] if e >= 0 else 0 for e in c] for c in CODES], dtype=np.int64)
INDEX = {c: n for n, c in enumerate(CODES)}

# Each ray is a stabilizer state: exactly 16 of the 256 Paulis X^a Z^b have |<s|P|s>| = <s|s>.
# (complex128 holds these small Gaussian integers exactly)
S = SR + 1j * SI
NRM = ((SR != 0) | (SI != 0)).sum(1)
HAD = np.array([[(-1) ** bin(x & b).count("1") for b in range(DIM)] for x in range(DIM)])
cnt = np.zeros(N, dtype=np.int64)
for a in range(DIM):
    vals = (np.conj(S[:, [x ^ a for x in range(DIM)]]) * S) @ HAD
    cnt += (vals.real ** 2 + vals.imag ** 2 == (NRM ** 2)[:, None]).sum(1)
assert (cnt == 16).all()
print("all rays are stabilizer states (16 stabilizing Paulis each); %.1fs" % (time.time() - T0))


def ray_index(re, im):
    """Index of the stabilizer ray through the Gaussian vector (re, im), or None."""
    nz = [j for j in range(DIM) if re[j] or im[j]]
    if not nz or (re[nz[0]], im[nz[0]]) not in UNIT:
        return None
    cr, ci = re[nz[0]], -im[nz[0]]               # inverse of a unit is its conjugate
    code = []
    for j in range(DIM):
        x = gm(re[j], im[j], cr, ci)
        code.append(UNIT.index(x) if x in UNIT else (-1 if x == (0, 0) else -9))
    return INDEX.get(tuple(code))


rng = random.Random(20261202)
RS = [[rng.randrange(1, P) for _ in range(DIM)] for _ in range(2)]   # two random linear hashes
SP = gp(SR, SI)
HS = []
for R in RS:
    h = np.zeros(N, dtype=np.int64)
    for j in range(DIM):
        h = (h + SP[:, j] * R[j]) % P
    HS.append(h)
INV = np.zeros((2 * RAD + 1, 2 * RAD + 1), dtype=np.int64)
for re, im in itertools.product(range(-RAD, RAD + 1), repeat=2):
    if (re, im) != (0, 0):
        INV[re + RAD, im + RAD] = pow(gp(re, im), P - 2, P)
        assert INV[re + RAD, im + RAD] != 0


def make_target(re, im):
    tp = [gp(int(a), int(b)) for a, b in zip(re, im)]
    return (np.array(re, dtype=np.int64), np.array(im, dtype=np.int64),
            [sum(R[j] * tp[j] for j in range(DIM)) % P for R in RS])


def lead(XR, XI):
    """Rows nonzero?, index of first nonzero entry, that entry."""
    nz = (XR != 0) | (XI != 0)
    L = nz.argmax(1)
    r = np.arange(len(L))
    assert np.abs(XR).max(initial=0) <= RAD and np.abs(XI).max(initial=0) <= RAD
    return nz.any(1), L, XR[r, L], XI[r, L]


def proportional(XR, XI, L, a, b):
    """Exact test that rows a[m], b[m] are proportional (same leading index, cross products)."""
    k = L[a]
    l = gm(XR[a], XI[a], XR[b, k][:, None], XI[b, k][:, None])
    r = gm(XR[b], XI[b], XR[a, k][:, None], XI[a, k][:, None])
    return (L[a] == L[b]) & (l[0] == r[0]).all(1) & (l[1] == r[1]).all(1)


def search(i, rest, T):
    """All {i, j, k} (j, k in rest) with T in span(s_i, s_j, s_k) and s_i, s_j, s_k independent,
    and all j in rest with T in span(s_i, s_j).  s_j, s_k complete a triple iff their classes in
    C^16 / span(s_i, T) are proportional and nonzero (key14) while their classes in
    C^16 / span(s_i) are not (key15: otherwise s_i, s_j, s_k are dependent)."""
    tr, ti, ht = T
    s1r, s1i, trl, til = SR[i].tolist(), SI[i].tolist(), tr.tolist(), ti.tolist()
    p, q, D = next((p, q, d) for p in range(DIM) if s1r[p] or s1i[p] for q in range(DIM)
                   for d in [gsub(gm(s1r[p], s1i[p], trl[q], til[q]), gm(s1r[q], s1i[q], trl[p], til[p]))]
                   if d != (0, 0))
    ar, ai = SR[rest], SI[rest]
    # w_j = det[[s_j, s1_j, t_j], [s_p, s1_p, t_p], [s_q, s1_q, t_q]] = D s_j - al s1_j + ga t_j;
    # s -> (w_j) has kernel span(s1, t) since D != 0: w is the class of s mod span(s1, t)
    alr, ali = gsub(gm(ar[:, p], ai[:, p], trl[q], til[q]), gm(ar[:, q], ai[:, q], trl[p], til[p]))
    gar, gai = gsub(gm(ar[:, p], ai[:, p], s1r[q], s1i[q]), gm(ar[:, q], ai[:, q], s1r[p], s1i[p]))
    wr, wi = gm(D[0], D[1], ar, ai)
    x = gm(alr[:, None], ali[:, None], SR[i], SI[i])
    y = gm(gar[:, None], gai[:, None], tr, ti)
    wr, wi = wr - x[0] + y[0], wi - x[1] + y[1]
    assert not (wr[:, [p, q]].any() or wi[:, [p, q]].any())
    # u = s1_o s - s_o s1 (o = first nonzero of s1): the class of s mod span(s1)
    o = next(j for j in range(DIM) if s1r[j] or s1i[j])
    ur, ui = gsub(gm(s1r[o], s1i[o], ar, ai), gm(ar[:, o][:, None], ai[:, o][:, None], SR[i], SI[i]))
    okw, Lw, lwr, lwi = lead(wr, wi)
    oku, Lu, lur, lui = lead(ur, ui)
    assert oku.all()                             # distinct rays
    zero = [int(j) for j in rest[~okw]]          # T in span(s_i, s_j)
    sel = np.flatnonzero(okw)
    if len(sel) < 2:
        return [], zero, 0
    # the hashes are linear, so h(w) = D h(s) - al h(s1) + ga h(t), h(u) = s1_o h(s) - s_o h(s1)
    Dp, alp, gap, s1o, so = gp(*D), gp(alr, ali), gp(gar, gai), gp(s1r[o], s1i[o]), gp(ar[:, o], ai[:, o])
    K14 = K15 = 0
    for HSk, htk in zip(HS, ht):
        hs, hs1 = HSk[rest], int(HSk[i])
        hw = (Dp * hs % P - alp * hs1 % P + gap * htk % P) % P
        hu = (s1o * hs % P - so * hs1 % P) % P
        K14 = K14 * P + hw * INV[lwr + RAD, lwi + RAD] % P   # hash of w / (leading entry of w)
        K15 = K15 * P + hu * INV[lur + RAD, lui + RAD] % P
    order = sel[np.lexsort((K15[sel], K14[sel]))]
    a14, a15 = K14[order], K15[order]
    s14 = a14[1:] == a14[:-1]
    s15 = s14 & (a15[1:] == a15[:-1])
    o0, o1 = order[:-1], order[1:]
    # equal adjacent keys must be equal rays (exact); then equal key <=> equal ray within runs
    assert proportional(wr, wi, Lw, o0[s14], o1[s14]).all(), "hash collision: change seed"
    assert proportional(ur, ui, Lu, o0[s15], o1[s15]).all(), "hash collision: change seed"
    run = np.concatenate(([0], np.cumsum(~s14)))
    ndist = np.bincount(run, weights=np.concatenate(([1], ~s15)).astype(float))
    hits = []
    for r in np.flatnonzero(ndist >= 2):
        for x, z in itertools.combinations(order[run == r], 2):
            if K15[x] != K15[z]:
                hits.append(tuple(sorted((i, int(rest[x]), int(rest[z])))))
    return hits, zero, int(s14.sum())


def det3(M):
    tot = (0, 0)
    for pm, sg in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)):
        x = (1, 0)
        for r in range(3):
            x = gm(*x, *M[r][pm[r]])
        tot = (tot[0] + sg * x[0], tot[1] + sg * x[1])
    return tot


def exact_coeffs(trip, T):
    """Exact Cramer over Z[i]: coefficients c with T = sum c_k s_k, or None (dependent / not in span)."""
    cols = [list(zip(SR[x].tolist(), SI[x].tolist())) for x in trip]
    tg = list(zip(T[0].tolist(), T[1].tolist()))
    for rows in itertools.combinations(range(DIM), 3):
        d = det3([[cols[c][r] for c in range(3)] for r in rows])
        if d != (0, 0):
            break
    else:
        return None
    dc = [det3([[(tg if c == k else cols[c])[r] for c in range(3)] for r in rows]) for k in range(3)]
    for r in range(DIM):
        rhs = [sum(gm(*dc[k], *cols[k][r])[m] for k in range(3)) for m in (0, 1)]
        if gm(*d, *tg[r]) != tuple(rhs):
            return None
    n2 = d[0] ** 2 + d[1] ** 2
    return [(Fraction(a * d[0] + b * d[1], n2), Fraction(b * d[0] - a * d[1], n2)) for a, b in dc]


def show_state(x):
    lab = {(1, 0): "1", (0, 1): "i", (-1, 0): "-1", (0, -1): "-i"}
    return " ".join("%s:%s" % (format(j, "04b"), lab[(int(SR[x, j]), int(SI[x, j]))])
                    for j in range(DIM) if SR[x, j] or SI[x, j])


def show_c(c):
    return str(c[0]) if c[1] == 0 else "(%s%s%si)" % (c[0], "+" if c[1] > 0 else "-", abs(c[1]))


# ---- S0318 block identity on 6 qubits and its image under the Gamma of S0326 ----
pc = lambda x: bin(x).count("1")
W3 = [int(pc(x) == 1) for x in range(8)]
U3 = [pc(x) % 2 for x in range(8)]
V3 = [(-1) ** (pc(x) * (pc(x) - 1) // 2) * (pc(x) % 2) for x in range(8)]
E3 = [int(x == 7) for x in range(8)]
kron = lambda a, b: [a[x] * b[y] for x in range(8) for y in range(8)]
PSI = kron(W3, W3)
assert [2 * p for p in PSI] == [a + b - 2 * c for a, b, c in zip(kron(U3, U3), kron(V3, V3), kron(E3, E3))]
assert [2 * p for p in PSI] == [a + b + 2 * c for a, b, c in zip(kron(U3, V3), kron(V3, U3), kron(E3, E3))]


def gamma64(phi):
    """(U phi)(1, y1, y2, 1, z1, z2), U = parity-collecting CNOTs on qubits 1-3 and 4-6."""
    assert all(pc(X >> 3) % 2 and pc(X & 7) % 2 for X in range(64) if phi[X])   # bidegree (odd, odd)
    sx = lambda y: ((1 ^ (y >> 1) ^ (y & 1)) << 2) | y
    return [phi[(sx(y) << 3) | sx(z)] for y in range(4) for z in range(4)]


G2 = [1, 1, 1, 0]                                 # |00> + |01> + |10>, index 2*b1 + b2
TRE = [G2[y] * G2[z] for y in range(4) for z in range(4)]
assert gamma64(PSI) == TRE
TARGET = make_target(TRE, [0] * DIM)
assert ray_index(TRE, [0] * DIM) is None          # one term impossible
NAMES, FORMS = {}, {}
for form, terms in (("form 1: (u x u + v x v)/2 - e x e", [(U3, U3, "u x u"), (V3, V3, "v x v"), (E3, E3, "e x e")]),
                    ("form 2: (u x v + v x u)/2 + e x e", [(U3, V3, "u x v"), (V3, U3, "v x u"), (E3, E3, "e x e")])):
    idx = []
    for a, b, nm in terms:
        j = ray_index(gamma64(kron(a, b)), [0] * DIM)
        assert j is not None
        NAMES[j] = nm; idx.append(j)
    FORMS[tuple(sorted(idx))] = form
    print(form, "-> Gamma image triple", sorted(idx), "coeffs", [show_c(c) for c in exact_coeffs(idx, TARGET)])
    for j in idx:
        print("    Gamma(%s) = %s" % (NAMES[j], show_state(j)))

# ---- planted checks of the search routine ----
ALL = np.arange(N)
prng = random.Random(7)
while True:
    t1, t2, t3 = prng.sample(range(N), 3)          # target t1 + 2 t2 + i t3, independent terms
    PL = make_target(SR[t1] + 2 * SR[t2] - SI[t3], SI[t1] + 2 * SI[t2] + SR[t3])
    if exact_coeffs((t1, t2, t3), PL) is not None:
        break
h, z, _ = search(t1, ALL[ALL != t1], PL)
assert tuple(sorted((t1, t2, t3))) in h
print("planted t1 + 2 t2 + i t3 found from s1 = t1; triples through t1 found:", len(set(h)))
h, z, _ = search(t1, ALL[ALL != t1], make_target(SR[t1] + SR[t2], SI[t1] + SI[t2]))
assert t2 in z
print("planted two-term target t1 + t2 detected as a zero class; zero classes:", len(z))
for trip in FORMS:
    h, z, _ = search(trip[0], ALL[ALL != trip[0]], TARGET)
    assert trip in h and not z
    print("S0318 image", trip, "found from its first term; triples through that term:", sorted(set(h)))

# ---- main exhaustive run: s1 = least index of the triple ----
T0 = time.time()
HITS, ZEROS, NVER = set(), [], 0
for i in range(N - 1):
    h, z, nv = search(i, ALL[i + 1:], TARGET)
    HITS.update(h); ZEROS += [(i, j) for j in z]; NVER += nv
    if i % 3000 == 0:
        print("  s1 = %5d / %d  hits %d  zero classes %d  %.0fs" % (i, N, len(HITS), len(ZEROS), time.time() - T0))
print("main run done in %.0fs" % (time.time() - T0))
print("pairs {s1, s2} tested for g2 x g2 in span(s1, s2):", N * (N - 1) // 2, " found:", len(ZEROS))
print("equal-key adjacent pairs verified exactly:", NVER)
assert not ZEROS
print("=> chi(g2 x g2) >= 3 (no decomposition with one or two terms)")
print("number of three-term decompositions:", len(HITS))
for trip in sorted(HITS):
    cs = exact_coeffs(trip, TARGET)
    assert cs is not None and all(c != (0, 0) for c in cs)
    print("decomposition", trip, "->", FORMS.get(trip, "NOT one of the two S0318 forms"))
    for j, c in zip(trip, cs):
        print("    coeff %-8s %-6s %s" % (show_c(c), NAMES.get(j, "?"), show_state(j)))
print("found set equals the two S0318 forms:", set(HITS) == set(FORMS))
