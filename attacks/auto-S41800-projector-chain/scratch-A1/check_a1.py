"""Referee A1, check 1: geometry, code count, Bell/swap/sector identities (2), swap pairing pattern,
hash decoding. Exact integer arithmetic.
Run: uv run python scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S41800-projector-chain/scratch-A1/check_a1.py
"""
import math, random
from fractions import Fraction as Fr
from a1lib import build, mm, tr, par

A = (Fr(3, 5), Fr(4, 5)); B = (-Fr(3, 5), Fr(4, 5)); Ap = (-A[0], -A[1]); Bp = (-B[0], -B[1]); O = (Fr(0), Fr(0))
def d(p, q):
    s = (p[0]-q[0])**2 + (p[1]-q[1])**2
    t = Fr(math.isqrt(s.numerator), math.isqrt(s.denominator)); assert t*t == s
    return t
print("triangle ABO width", (d(A, B)+d(A, O)+d(B, O))/2, " A'B'O", (d(Ap, Bp)+d(Ap, O)+d(Bp, O))/2,
      " rectangle", (d(A, B)+d(B, Ap)+d(Ap, Bp)+d(Bp, A))/2)
print("|AA'|,|BB'|,|AB'|,|BA'| =", d(A, Ap), d(B, Bp), d(A, Bp), d(B, Ap))
wA, wB, wO = Fr(3, 5), Fr(3, 5), Fr(2, 5)
assert wA+wB == d(A, B) and wA+wO == d(A, O) and wB+wO == d(B, O) and wA+wB+wO == Fr(8, 5)
assert wA+wB == d(Ap, Bp) and wA+wO == d(Ap, O) and wB+wO == d(Bp, O)
h2 = lambda p: -p*math.log2(p)-(1-p)*math.log2(1-p)
print("1-h2(1/4) =", 1-h2(.25), "  1/16 =", 1/16)
for k in range(1, 2000):   # exponents of (4): r - k/14 <= -k/112 with r = floor(k/16)
    assert Fr(k//16) - Fr(k, 14) <= -Fr(k, 112)
for a, b, c in [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]:
    assert 4*a*b*c == a+b+c-(a ^ b)-(a ^ c)-(b ^ c)+(a ^ b ^ c)
print("seven-T identity ok;  sin^2(pi/8) =", math.sin(math.pi/8)**2, " > 1/16;",
      all(1-math.cos(math.pi/8)**(2*m) > 2.0**(-4*m) for m in range(1, 200)))

def check(k, gens):
    c = build(k, gens); N, K, r, D, Bell, Sd, Sec, sigma, U = [c[t] for t in "N K r D Bell Sd Sec sigma U".split()]
    G = mm(tr(Bell), Bell)
    assert all(G[i][j] == (K if i == j else 0) for i in range(N) for j in range(N))      # orthonormal
    for dd in D:                                                                          # eigenvalues
        SB = mm(Sd[dd], Bell)
        assert all(SB[i][a] == (-1)**par(dd & (a & (K-1)) & (a >> k)) * Bell[i][a] for i in range(N) for a in range(N))
    sizes = sorted(len(v) for v in c["sect"].values())
    assert len(sizes) == 1 << r and 1 <= len(Sec) <= N >> r
    UUt = mm(U, tr(U))                                                                    # = K * U U^t
    proj = [[sum(sigma[dd]*Sd[dd][i][j] for dd in D) for j in range(N)] for i in range(N)]
    assert all(UUt[i][j]*(1 << r) == K*proj[i][j] for i in range(N) for j in range(N))    # (2), first
    assert all(proj[i][j]-sum(sigma[dd]*Sd[dd][i][j] for dd in D if dd) == (i == j)
               for i in range(N) for j in range(N))                                       # (2), second
    UtU = mm(tr(U), U)                                                                    # partial isometry
    assert all(UtU[i][j] == (K if (i == j and i in Sec) else 0) for i in range(N) for j in range(N))
    for dd in D:   # 4-site pattern of S_d: on d the labels are shared A-B' and B-A', off d A-A' and B-B'
        for u in range(K):
            for v in range(K):
                for u1 in range(K):
                    for v1 in range(K):
                        on = ((u ^ v1) & dd) == 0 and ((v ^ u1) & dd) == 0
                        off = ((u ^ u1) & ~dd & (K-1)) == 0 and ((v ^ v1) & ~dd & (K-1)) == 0
                        assert Sd[dd][u+(v << k)][u1+(v1 << k)] == int(on and off)
    # hash decoding: sum_h (I x L_h) V_h = U, with V_h and L_h as defined in Section 2
    ell, J, hs, hv, assign = [c[t] for t in "ell J hs hv assign".split()]
    rec = [[0]*N for _ in range(N)]
    for j, h in enumerate(hs):
        buckets = {}
        for a in Sec: buckets.setdefault(hv(h, a), []).append(a)
        for a in Sec:                                   # V_h has column B_a at bucket h(a)
            bk = buckets[hv(h, a)]
            if len(bk) == 1 and assign[a] == j:         # L_h: singleton bucket assigned to h -> |a>
                for i in range(N): rec[i][a] += Bell[i][a]
    assert rec == U
    print(f"k={k} r={r}: sector sizes {sizes} (bound {N >> r}); ell={ell}, J={J}, hash families tried {c['tries']}; "
          f"(2), eigenvalues, swap pairing, decoding ok; min weight of D = {min(bin(x).count('1') for x in D if x)}")

check(2, [0b11]); check(3, [0b111]); check(3, [0b011, 0b110]); check(4, [0b1111, 0b0111])
