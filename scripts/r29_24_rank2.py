"""Round 29 route 24 (referee of S0180/S0181): random check of the rank-2 support lemma,
plus the presented/exchange depths of Example 2.2 (S0183).
For random pairs (s1, s2) and ratios r in a set of Gaussian rationals, w = s1 + r s2; when |w|
is constant on its non-flat support S, t = w/|w| is unit-supported and S0180 predicts:
distinct flats -> |w| = 1, |r| = 1, S = A2 minus A1 (codim >= 2) or S = A1 sym-diff A2;
same flat -> v(|w|^2) = 4 (so v(c1) = -2), v(|r|^2) = 0, s2/s1 proportional to (-1)^{1_S}.
Usage: uv run --with numpy python scripts/r29_24_rank2.py N_SAMPLES SEED"""
import random
import sys
from fractions import Fraction as Fr
from r26_04_amax import sigma_and_amax, make_state, bit
from r29_24_rank3 import rand_flat, amb_phase, state

U = [(1, 0), (0, 1), (-1, 0), (0, -1)]
RATIOS = [(Fr(a, d), Fr(b, d)) for a in range(-2, 3) for b in range(-2, 3) for d in (1, 2, 5)
          if (a, b) != (0, 0)] + [(Fr(3, 5), Fr(4, 5)), (Fr(-4, 5), Fr(3, 5))]


def v2(q):
    q, k = Fr(q), 0
    while q.numerator % 2 == 0:
        q, k = q / 2, k + 1
    while q.denominator % 2 == 0:
        q, k = q * 2, k - 1
    return k


def is_flat(Sset):
    s = len(Sset)
    if s == 0 or s & (s - 1):
        return False
    P = sorted(Sset)
    return all((P[0] ^ a ^ b) in Sset for a in P for b in P)


rng = random.Random(int(sys.argv[2]))
tested = {"distinct": 0, "same": 0}
for it in range(int(sys.argv[1])):
    n = rng.choice([3, 4])
    A = rand_flat(n, rng, dim=rng.randint(1, n))
    mode = rng.randrange(4)
    if mode == 0:
        f1, f2 = A, A
    elif mode == 1:
        f1, f2 = rand_flat(n, rng, base=A, dim=rng.randint(0, len(A[1]))), A
    elif mode == 2:
        f1, f2 = [rand_flat(n, rng, base=A, dim=rng.randint(0, len(A[1]))) for _ in range(2)]
    else:
        f1, f2 = [rand_flat(n, rng, dim=rng.randint(0, n)) for _ in range(2)]
    s1, s2 = state(n, f1, amb_phase(n, rng)), state(n, f2, amb_phase(n, rng))
    A1 = {x for x in range(1 << n) if s1[x] >= 0}
    A2 = {x for x in range(1 << n) if s2[x] >= 0}
    if A1 == A2 and len({(s2[x] - s1[x]) % 4 for x in A1}) == 1:
        continue  # dependent
    for r in RATIOS:
        w = {}
        for x in A1 | A2:
            a = U[s1[x]] if s1[x] >= 0 else (0, 0)
            b = U[s2[x]] if s2[x] >= 0 else (0, 0)
            re, im = a[0] + r[0] * b[0] - r[1] * b[1], a[1] + r[0] * b[1] + r[1] * b[0]
            if re or im:
                w[x] = re * re + im * im
        S = set(w)
        if len(set(w.values())) != 1 or is_flat(S):
            continue
        m2, r2 = next(iter(w.values())), r[0] ** 2 + r[1] ** 2
        if A1 != A2:
            tested["distinct"] += 1
            ok = m2 == 1 and r2 == 1 and (
                (A1 < A2 and S == A2 - A1 and 4 * len(A1) <= len(A2)) or
                (A2 < A1 and S == A1 - A2 and 4 * len(A2) <= len(A1)) or
                (not A1 <= A2 and not A2 <= A1 and S == A1 ^ A2))
        else:
            tested["same"] += 1
            rat = {(s2[x] - s1[x]) % 4 for x in S}, {(s2[x] - s1[x]) % 4 for x in A1 - S}
            ok = (v2(m2) == 2 and v2(r2) == 0 and len(rat[0]) == 1 and len(rat[1]) == 1
                  and (next(iter(rat[0])) - next(iter(rat[1]))) % 4 == 2)
        assert ok, ("S0180 VIOLATED", n, f1, f2, list(s1), list(s2), r)
print("unit-supported non-flat combinations checked:", tested)

# Example 2.2: F_2^5, l = bit 4, q'' = y1y2 + y3y4 on bits 0..3
q2 = lambda x: (bit(x, 0) * bit(x, 1) + bit(x, 2) * bit(x, 3)) % 2
ex = [make_state(5, lambda x: True, lambda x: 0), make_state(5, lambda x: True, lambda x: 2 * bit(x, 4)),
      make_state(5, lambda x: bit(x, 4) == 1, lambda x: 2 * q2(x))]
res = sigma_and_amax(ex)
print("Example 2.2: L_V/L_B exponents", res["exps_B"], " L_V/L_S exponents", res["exps"],
      " |Sigma(V)| =", res["nsigma"])
