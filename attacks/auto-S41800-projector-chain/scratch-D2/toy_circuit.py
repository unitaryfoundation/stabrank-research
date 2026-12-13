# Referee D2: honest small model of the S47910 circuit, exact enumeration.
# K = F_8 = F_2[X]/(X^3+X+1), rational function field, Q = infinity,
# S = {0}, B = {1,2,3,4}, s = t = 1, d = 1, P = 4, E = {f0 + f1 X},
# U = {u X}, one logical bit per register (e_1 = 1, lambda = constant coeff).
# lambda(xyz) = sum of 9 products of binary forms (schoolbook), so every
# transmitted point consumes 9 CCZ resources, each carrying a Z-fault in F_2^3.
# The simulation applies, for every resource, the multiplier
# (-1)^(l1 l2 l3 + z.l) on the data bits l (postselected injection), sums over
# the three U registers (projection on the uniform superposition) and compares
# the resulting 8 amplitudes with the prediction used in the proof.
import random
import cmath

Q = 8
MODP = 0b1011


def mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= MODP
    return r


INV = {a: b for a in range(1, 8) for b in range(1, 8) if mul(a, b) == 1}
PAR = [bin(i).count("1") & 1 for i in range(512)]
TERMS = [(a, b) for a in range(3) for b in range(3)]          # q = (a, b)
XP = [1, 2, 4, mul(4, 2), mul(mul(4, 2), 2)]                   # X^0..X^4
MA = [sum(((x >> a) & 1) << q for q, (a, b) in enumerate(TERMS)) for x in range(8)]
MB = [sum(((y >> b) & 1) << q for q, (a, b) in enumerate(TERMS)) for y in range(8)]
MC = [sum((mul(XP[a + b], z) & 1) << q for q, (a, b) in enumerate(TERMS)) for z in range(8)]
for x in range(8):
    for y in range(8):
        for z in range(8):
            assert PAR[MA[x] & MB[y] & MC[z]] == (mul(mul(x, y), z) & 1)
S = [0]
B = [1, 2, 3, 4]
# weights: sum_B sigma_j j^e = sum_S j^e (e = 0..3): brute force over K^4


def pw(a, e):
    r = 1
    for _ in range(e):
        r = mul(r, a)
    return r


SIG = None
for cand in range(8 ** 4):
    sg = [(cand >> (3 * i)) & 7 for i in range(4)]
    ok = True
    for e in range(4):
        lhs = 0
        for j, s_ in zip(B, sg):
            lhs ^= mul(s_, pw(j, e))
        if lhs != (1 if e == 0 else 0):
            ok = False
            break
    if ok:
        assert SIG is None
        SIG = sg
print("sigma =", SIG)


def simulate(z, a, b):
    """z[j] = (Z1, Z2, Z3): 9-bit masks of faults on the three legs at point j.
    Returns the 8 amplitudes (times 512) indexed by x + 2y + 4z'."""
    tabs = []
    for jj, j in enumerate(B):
        g = mul(SIG[jj], INV[mul(a[jj], b[jj])])
        Z1, Z2, Z3 = z[jj]
        t1 = [MA[mul(a[jj], v)] for v in range(8)]
        t2 = [MB[mul(b[jj], v)] for v in range(8)]
        t3 = [MC[mul(g, v)] for v in range(8)]
        T = [[[PAR[t1[f] & t2[gg] & t3[h]] ^ PAR[t1[f] & Z1] ^ PAR[t2[gg] & Z2]
               ^ PAR[t3[h] & Z3] for h in range(8)] for gg in range(8)]
             for f in range(8)]
        tabs.append(T)
    out = []
    for lab in range(8):
        x, y, zz = lab & 1, (lab >> 1) & 1, (lab >> 2) & 1
        tot = 0
        for u1 in range(8):
            fv = [x ^ mul(u1, j) for j in B]
            for u2 in range(8):
                gv = [y ^ mul(u2, j) for j in B]
                rows = [tabs[i][fv[i]][gv[i]] for i in range(4)]
                for u3 in range(8):
                    ph = 0
                    for i in range(4):
                        ph ^= rows[i][zz ^ mul(u3, B[i])]
                    tot += -1 if ph else 1
        out.append(tot)
    return out


def predict(z, a, b):
    """Proof's formula: forms l_j = Z-mask . forms; accepted iff the three
    characters u -> sum_j l_j(m_j u j) are trivial on K; then Z^e c_1."""
    e = []
    for reg in range(3):
        M = (MA, MB, MC)[reg]
        triv = True
        for uu in range(8):
            ph = 0
            for jj, j in enumerate(B):
                g = mul(SIG[jj], INV[mul(a[jj], b[jj])])
                mlt = (a[jj], b[jj], g)[reg]
                ph ^= PAR[M[mul(mlt, mul(uu, j))] & z[jj][reg]]
            if ph:
                triv = False
        if not triv:
            return [0] * 8, None
        er = 0
        for jj in range(4):
            g = mul(SIG[jj], INV[mul(a[jj], b[jj])])
            mlt = (a[jj], b[jj], g)[reg]
            er ^= PAR[M[mlt] & z[jj][reg]]
        e.append(er)
    out = []
    for lab in range(8):
        x, y, zz = lab & 1, (lab >> 1) & 1, (lab >> 2) & 1
        ph = (x & y & zz) ^ (x & e[0]) ^ (y & e[1]) ^ (zz & e[2])
        out.append(-512 if ph else 512)
    return out, tuple(e)


random.seed(20261213)
IDEAL = [(-512 if (l == 7) else 512) for l in range(8)]


def rand_mult():
    return ([random.randrange(1, 8) for _ in range(4)],
            [random.randrange(1, 8) for _ in range(4)])


zero = [(0, 0, 0)] * 4
for _ in range(5):
    a, b = rand_mult()
    assert simulate(zero, a, b) == IDEAL
print("(i) no fault: output = c_1 exactly, independent of U, for 5 multiplier draws")

# (ii) single-bit faults and words supported on one point
cnt = {"rejected": 0, "ideal": 0, "other": 0}
words = []
for jj in range(4):
    for reg in range(3):
        for q in range(9):
            z = [[0, 0, 0] for _ in range(4)]
            z[jj][reg] = 1 << q
            words.append(z)
for _ in range(40):
    jj = random.randrange(4)
    z = [[0, 0, 0] for _ in range(4)]
    z[jj] = [random.randrange(512) for _ in range(3)]
    words.append(z)
for z in words:
    for _ in range(2):
        a, b = rand_mult()
        o = simulate(z, a, b)
        p, e = predict(z, a, b)
        assert o == p
        if o == [0] * 8:
            cnt["rejected"] += 1
        elif o == IDEAL:
            cnt["ideal"] += 1
        else:
            cnt["other"] += 1
print("(ii) words on one transmitted point (108 single-bit + 40 random), 2 draws each:", cnt)
assert cnt["other"] == 0

# (iii) random words: simulation equals prediction; acceptance frequency
acc = par = tot = 0
for _ in range(150):
    dens = random.choice([0.05, 0.15, 0.5])
    z = [[sum((random.random() < dens) << q for q in range(9)) for _ in range(3)]
         for _ in range(4)]
    a, b = rand_mult()
    o = simulate(z, a, b)
    p, e = predict(z, a, b)
    assert o == p
    tot += 1
    acc += (o != [0] * 8)
    par += (o == IDEAL)
print(f"(iii) 150 random words: simulation = prediction; accepted {acc}, of which ideal {par}")

# (iii') words on one register only, two or more points: acceptance about 1/7
for reg in range(3):
    acc = par = oth = 0
    for _ in range(120):
        npts = random.choice([2, 2, 3, 4])
        pts = random.sample(range(4), npts)
        z = [[0, 0, 0] for _ in range(4)]
        for jj in pts:
            z[jj][reg] = random.randrange(1, 512)
        a, b = rand_mult()
        o = simulate(z, a, b)
        p, e = predict(z, a, b)
        assert o == p
        if o != [0] * 8:
            acc += 1
            if o == IDEAL:
                par += 1
            else:
                oth += 1
                assert e is not None and any(e)
    print(f"(iii') register {reg + 1}: 120 words on >= 2 points: simulation = prediction;"
          f" accepted {acc} (ideal {par}, orthogonal Z^e c_1 {oth}); 120/7 = {120 / 7:.1f}")

# superposition + twirl on 6 chosen resource bits (64 fault words)
bits = [(0, 0, 0), (1, 0, 4), (2, 1, 2), (3, 2, 7), (1, 1, 1), (0, 0, 5)]
alpha = [complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(64)]
alpha[0] = 6.0
nrm = sum(abs(x) ** 2 for x in alpha) ** 0.5
alpha = [x / nrm for x in alpha]
maxdev = 0.0
for trial in range(16):
    a, b = rand_mult()
    vs = []
    for w in range(64):
        z = [[0, 0, 0] for _ in range(4)]
        for i, (jj, reg, q) in enumerate(bits):
            if w >> i & 1:
                z[jj][reg] ^= 1 << q
        vs.append(simulate(z, a, b))
    G = [w for w in range(64) if vs[w] == IDEAL]
    A = [w for w in range(64) if vs[w] != [0] * 8]
    par2 = orth2 = 0.0
    for bb in range(64):
        vec = [0j] * 8
        for w in range(64):
            sgn = -1 if PAR[bb & w] else 1
            for l in range(8):
                vec[l] += alpha[w] * sgn * vs[w][l] / 512 / 8 ** 0.5
        ov = sum(vec[l] * IDEAL[l] / 512 / 8 ** 0.5 for l in range(8))
        n2 = sum(abs(v) ** 2 for v in vec)
        par2 += abs(ov) ** 2 / 64
        orth2 += (n2 - abs(ov) ** 2) / 64
    pg = sum(abs(alpha[w]) ** 2 for w in G)
    po = sum(abs(alpha[w]) ** 2 for w in A if w not in G)
    maxdev = max(maxdev, abs(par2 - pg), abs(orth2 - po))
    print(f"   draw {trial}: |G|={len(G)} |A|={len(A)} E_b par^2={par2:.6f} (sum_G |alpha|^2={pg:.6f})"
          f" E_b orth^2={orth2:.6f} (sum_(A-G)={po:.6f})")
print("twirl identities: max deviation", maxdev)
assert maxdev < 1e-9
print("ALL OK")
