"""Exact end-to-end certificate for chi(g_2 (x) g_3) >= 4, that is, gamma(3,4) = 4.

Base enumeration (independent of rank3.py). T = g_2 (x) g_2 on four qubits has rank 3
(Note 6e, additive bound, and the decompositions below), so a three-term decomposition
of g_2 (x) g_3 restricts at the slice x_5 = 0 to a decomposition T = c1 s1 + c2 s2 + c3 s3
into three independent stabilizer rays (Note 5, slice lemma, item 4). With s_j in the
four-qubit dictionary (36,720 states, entries in {0, +-1, +-i}, verified here by an
exact stabilizer test and by the count) and the scalars absorbed into c_j, fix the
pivot s1 (the member with the smallest dictionary index). For every state s, reduce
modulo span(s1, T) in Z[i]:
    T'  = s1(x) T - T(x) s1        (x = first nonzero entry of s1; T' != 0 since T is not a ray)
    s'  = s1(x) s - s(x) s1,   s'' = T'(y) s' - s'(y) T'   (y = first nonzero entry of T'),
so s'' is a nonzero Z[i]-multiple of s modulo span(s1, T), with entries of modulus at
most 8. Then T lies in span(s1, s2, s3) iff s2'' and s3'' are proportional over Q(i)
(s'' = 0 would put T in a two-dimensional span of rays, impossible). Proportionality is
detected by equality of the projective normalization modulo the prime
p = 2013265921 = 1 (mod 4), with i = a square root of -1 mod p: a true proportionality
over Z[i] with entries below p in modulus survives reduction, so the collision classes
contain every decomposition; each candidate triple is then decided by exact Gaussian
elimination over Q(i) (independent terms, unique coefficients, all nonzero).

Lift. Each base decomposition is scaled to Z[i] by the common denominator of its
coefficients; the slice at x_5 = 1 of a term is 0 or mu sigma_P (term at 0) (Note 5,
slice lemma, item 2), 65 distinct Z[i] vectors per term; the slice equation
sum_j L_j = D g_2 (x) |00> is checked by exact tuple hashing. No floating point is
used in any decision; numpy int64 arithmetic modulo p is exact (products below 2^62).
"""
import sys, os, time, json, hashlib, itertools
from fractions import Fraction
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "w_product_additive_data"))
from stabdict import StabDict  # noqa: E402  (code generation is integer arithmetic)

P = 2013265921                      # 15 * 2^27 + 1, prime, = 1 mod 4
SQRT_M1 = next(r for r in (pow(g, (P - 1) // 4, P) for g in range(2, 100)) if (r * r) % P == P - 1)
assert (SQRT_M1 * SQRT_M1) % P == P - 1
N = 16
RESULTS = os.path.join(HERE, "results")


def sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


# ------------------------------------------------------------------ dictionary, exact

def decode_all(D):
    """Entries as phase codes 0..4 (0 = zero, 1 + k = i^k). Returns (K, N) int8 codes and
    Gaussian-integer re/im arrays."""
    K = D.size
    codes = np.zeros((K, N), dtype=np.int64)
    for j in range(N):
        src = D.lo if j < 16 else D.hi
        codes[:, j] = (src >> np.uint64(3 * (j % 16))).astype(np.int64) & 7
    re = np.zeros((K, N), dtype=np.int64)
    im = np.zeros((K, N), dtype=np.int64)
    re[codes == 1] = 1; im[codes == 2] = 1; re[codes == 3] = -1; im[codes == 4] = -1
    return codes, re, im


def exact_stabilizer_test(code_row):
    """Integer test: support an affine flat of size 2^k, entries units (given), phases a
    quadratic function mod 4 on the flat (the associated form B(d1, d2) is bilinear with
    values in {0, 2})."""
    supp = [x for x in range(N) if code_row[x]]
    k = len(supp).bit_length() - 1
    if (1 << k) != len(supp):
        return False
    x0 = supp[0]
    S = set(supp)
    dirs = [x ^ x0 for x in supp]
    for d1 in dirs:
        for d2 in dirs:
            if (x0 ^ d1 ^ d2) not in S:
                return False
    f = {x: (int(code_row[x]) - 1) % 4 for x in supp}
    f0 = f[x0]

    def B(d1, d2):
        return (f[x0 ^ d1 ^ d2] - f[x0 ^ d1] - f[x0 ^ d2] + f0) % 4
    for d1 in dirs:
        for d2 in dirs:
            if B(d1, d2) % 2:
                return False
            for d3 in dirs:
                if (B(d1 ^ d2, d3) - B(d1, d3) - B(d2, d3)) % 4:
                    return False
    return True


# ------------------------------------------------------------------ Gaussian rationals

class G:
    """Gaussian rational a + b i with Fraction parts."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Fraction(a); self.b = Fraction(b)

    def __add__(s, o): return G(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return G(s.a - o.a, s.b - o.b)
    def __mul__(s, o): return G(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    def __neg__(s): return G(-s.a, -s.b)

    def inv(s):
        n = s.a * s.a + s.b * s.b
        return G(s.a / n, -s.b / n)

    def __truediv__(s, o): return s * o.inv()
    def iszero(s): return s.a == 0 and s.b == 0
    def __eq__(s, o): return s.a == o.a and s.b == o.b
    def __hash__(s): return hash((s.a, s.b))
    def __repr__(s): return f"({s.a})+({s.b})i"
    def tolist(s): return [str(s.a), str(s.b)]


def gvec(re, im):
    return [G(int(re[x]), int(im[x])) for x in range(N)]


def solve_exact(cols, target):
    """Solve target = sum_j c_j cols[j] over Q(i) by Gaussian elimination on the
    augmented (N x (m+1)) matrix. Returns (coefficients, independent, consistent)."""
    m = len(cols)
    M = [[cols[j][x] for j in range(m)] + [target[x]] for x in range(N)]
    row = 0
    pivots = []
    for col in range(m):
        piv = next((r for r in range(row, N) if not M[r][col].iszero()), None)
        if piv is None:
            continue
        M[row], M[piv] = M[piv], M[row]
        inv = M[row][col].inv()
        M[row] = [e * inv for e in M[row]]
        for r in range(N):
            if r != row and not M[r][col].iszero():
                f = M[r][col]
                M[r] = [M[r][k] - f * M[row][k] for k in range(m + 1)]
        pivots.append(col)
        row += 1
    independent = len(pivots) == m
    consistent = all(M[r][m].iszero() for r in range(row, N))
    coeffs = [M[pivots.index(col)][m] if col in pivots else G(0) for col in range(m)]
    return coeffs, independent, consistent


# ------------------------------------------------------------------ targets and Paulis

def g_indicator(m):
    v = np.zeros(1 << m, dtype=np.int64)
    v[0] = 1
    for i in range(m):
        v[1 << i] = 1
    return v


def kron_int(a, b):
    """a on the high bits, b on the low bits (as np.kron)."""
    return np.kron(a, b)


POPC = np.array([bin(k).count("1") for k in range(N)])
XS = np.arange(N)


def sigma_int(a, b, re, im):
    """Gaussian-integer Pauli action: (sigma_(a,b) v)(x) = i^{a.b} (-1)^{b.x} v(x ^ a)."""
    sgn = 1 - 2 * (POPC[b & XS] & 1)
    r, m = re[XS ^ a] * sgn, im[XS ^ a] * sgn
    k = POPC[a & b] % 4
    for _ in range(k):          # multiply by i
        r, m = -m, r
    return r, m


# ------------------------------------------------------------------ census

def modp(re, im):
    return (re % P + (im % P) * SQRT_M1) % P


def modinv_vec(x):
    """x^(P-2) mod P for an int64 array of residues (binary exponentiation)."""
    e = P - 2
    result = np.ones_like(x)
    base = x % P
    while e:
        if e & 1:
            result = (result * base) % P
        base = (base * base) % P
        e >>= 1
    return result


def proj_hash(Z, W):
    """Hash of the projective normalization (leading entry 1) of each row of residues."""
    nz = Z != 0
    assert nz.any(axis=1).all(), "a state inside span(s1, T): T would have rank 2"
    lead = np.argmax(nz, axis=1)
    leadval = Z[np.arange(len(Z)), lead]
    Zn = (Z * modinv_vec(leadval)[:, None]) % P
    h = np.zeros(len(Zn), dtype=np.uint64)
    for j in range(Z.shape[1]):
        h += Zn[:, j].astype(np.uint64) * W[j]
    return h


def census(codes, re, im, T, verbose=True):
    K = len(codes)
    Tre, Tim = T, np.zeros(N, dtype=np.int64)
    rng = np.random.default_rng(20261001)
    W = rng.integers(1, 2 ** 62, size=N, dtype=np.int64).astype(np.uint64)
    cands = set()
    first = np.argmax(codes != 0, axis=1)        # first nonzero entry of every state
    t0 = time.time()
    for k in range(K - 2):
        x = int(first[k])
        s1r, s1i = re[k], im[k]
        ax, bx = int(s1r[x]), int(s1i[x])                      # s1(x), a unit
        # T' = s1(x) T - T(x) s1
        Tx = int(Tre[x])
        Tpr = ax * Tre - Tx * s1r
        Tpi = bx * Tre - Tx * s1i
        y = int(np.argmax((Tpr != 0) | (Tpi != 0)))
        assert Tpr[y] != 0 or Tpi[y] != 0
        # rows above the pivot
        R, I = re[k + 1:], im[k + 1:]
        sx_r, sx_i = R[:, x:x + 1], I[:, x:x + 1]
        # s' = s1(x) s - s(x) s1
        spr = ax * R - bx * I - (sx_r * s1r[None, :] - sx_i * s1i[None, :])
        spi = ax * I + bx * R - (sx_r * s1i[None, :] + sx_i * s1r[None, :])
        # s'' = T'(y) s' - s'(y) T'
        tyr, tyi = int(Tpr[y]), int(Tpi[y])
        syr, syi = spr[:, y:y + 1], spi[:, y:y + 1]
        sppr = tyr * spr - tyi * spi - (syr * Tpr[None, :] - syi * Tpi[None, :])
        sppi = tyr * spi + tyi * spr - (syr * Tpi[None, :] + syi * Tpr[None, :])
        assert np.abs(sppr).max() <= 8 and np.abs(sppi).max() <= 8
        # projective hashes of s'' (modulo span(s1, T)) and of s' (modulo s1 alone):
        # s2'' ~ s3'' with s2' not ~ s3' is the candidate condition (s2' ~ s3' would put
        # s3 in span(s1, s2), hence T in a two-dimensional span of rays). With entries of
        # modulus at most 8, proportionality mod p of two vectors is proportionality
        # over Q(i), so every collision is an exact dependency.
        h2 = proj_hash(modp(sppr, sppi), W)
        h1 = proj_hash(modp(spr, spi), W)
        order = np.lexsort((h1, h2))
        hs, h1s = h2[order], h1[order]
        same = hs[1:] == hs[:-1]
        if same.any():
            idx = np.flatnonzero(same)
            starts = idx[np.concatenate([[True], idx[1:] != idx[:-1] + 1])]
            for st in starts:
                en = st
                while en + 1 < len(hs) and hs[en + 1] == hs[st]:
                    en += 1
                members = [(int(h1s[t]), int(order[t]) + k + 1) for t in range(st, en + 1)]
                if len(set(m[0] for m in members)) < 2:
                    continue
                for (a1, i2), (a2, i3) in itertools.combinations(members, 2):
                    if a1 != a2:
                        cands.add((k, min(i2, i3), max(i2, i3)))
        if verbose and (k + 1) % 2000 == 0:
            print(f"  pivot {k + 1}/{K}: {len(cands)} candidate triples, {time.time() - t0:.0f}s", flush=True)
    return sorted(cands)


def verify_triples(cands, re, im, T):
    Tg = [G(int(T[x])) for x in range(N)]
    decs = []
    for (i1, i2, i3) in cands:
        cols = [gvec(re[i], im[i]) for i in (i1, i2, i3)]
        c, indep, cons = solve_exact(cols, Tg)
        if indep and cons and all(not cj.iszero() for cj in c):
            decs.append({"states": [i1, i2, i3], "coefficients": [cj.tolist() for cj in c]})
    return decs


# ------------------------------------------------------------------ exact lift

def lift_exact(decs, re, im, slice1):
    """Returns (number of lift patterns checked, list of solutions)."""
    sols = []
    checked = 0
    for dec in decs:
        cs = [G(Fraction(a), Fraction(b)) for a, b in dec["coefficients"]]
        den = 1
        for c in cs:
            den = den * c.a.denominator // np.gcd(den, c.a.denominator)
            den = den * c.b.denominator // np.gcd(den, c.b.denominator)
        den = int(den)
        terms = []
        for c, idx in zip(cs, dec["states"]):
            ar, ai = int(c.a * den), int(c.b * den)
            r, m = re[idx], im[idx]
            terms.append((ar * r - ai * m, ar * m + ai * r))         # D c_j s_j in Z[i]
        target = den * slice1
        lifts = []
        for (r, m) in terms:
            seen = {(0,) * (2 * N): (np.zeros(N, dtype=np.int64), np.zeros(N, dtype=np.int64))}
            for a in range(N):
                for b in range(N):
                    pr, pm = sigma_int(a, b, r, m)
                    for mu in range(4):
                        qr, qm = pr, pm
                        for _ in range(mu):
                            qr, qm = -qm, qr
                        seen.setdefault(tuple(qr.tolist()) + tuple(qm.tolist()), (qr, qm))
            lifts.append(list(seen.values()))
        L1, L2, L3 = lifts
        table = {}
        for (r1, m1) in L1:
            for (r2, m2) in L2:
                table.setdefault(tuple((r1 + r2).tolist()) + tuple((m1 + m2).tolist()), []).append((r1, m1, r2, m2))
        checked += len(L1) * len(L2) * len(L3)
        for (r3, m3) in L3:
            key = tuple((target - r3).tolist()) + tuple((-m3).tolist())
            for hit in table.get(key, []):
                sols.append({"decomposition": dec, "lift_sizes": [len(L1), len(L2), len(L3)]})
        dec["lift_sizes"] = [len(L1), len(L2), len(L3)]
        dec["denominator"] = den
    return checked, sols


def main():
    t0 = time.time()
    D = StabDict(4)
    codes, re, im = decode_all(D)
    K = len(codes)
    expect = 36720
    assert K == expect, K
    distinct = len(set(map(tuple, codes.tolist())))
    assert distinct == K
    ok = sum(exact_stabilizer_test(codes[k]) for k in range(K))
    assert ok == K
    print(f"dictionary: {K} distinct four-qubit vectors with entries in {{0, +-1, +-i}} and first nonzero entry 1, "
          f"all passing the exact stabilizer test; equal to the count 2^4 (3)(5)(9)(17) = {expect} ({time.time() - t0:.1f}s)",
          flush=True)
    g2 = g_indicator(2)
    T = kron_int(g2, g2)                                   # g_2 (x) g_2, 9 ones
    assert T.sum() == 9
    cands = census(codes, re, im, T)
    print(f"census: {len(cands)} candidate triples from the modular hash ({time.time() - t0:.0f}s)", flush=True)
    decs = verify_triples(cands, re, im, T)
    print(f"exact verification: {len(decs)} three-term decompositions of g_2 (x) g_2 into independent stabilizer rays "
          f"({time.time() - t0:.0f}s)")
    for d in decs:
        supp = [int((codes[i] != 0).sum()) for i in d["states"]]
        print(f"  states {d['states']} supports {supp} coefficients {d['coefficients']}")
    e00 = np.zeros(4, dtype=np.int64); e00[0] = 1
    slice1 = kron_int(e00, g2)                             # slice x_5 = 1 of g_2 (x) g_3
    checked, sols = lift_exact(decs, re, im, slice1)
    print(f"exact lift: {checked} lift patterns, {len(sols)} solutions of the slice equation ({time.time() - t0:.0f}s)")
    rec = {"target": "gg_2_3", "base": "gg_2_2", "dictionary_size": K, "candidate_triples": len(cands),
           "base_decompositions": decs, "lift_patterns": checked, "lift_solutions": len(sols),
           "prime": P, "sqrt_minus_one_mod_p": SQRT_M1}
    rec["sha256"] = sha(rec)
    rec["seconds"] = round(time.time() - t0, 1)
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, "exact_rank3_gg_2_3.json"), "w") as f:
        json.dump(rec, f, indent=1)
    if sols:
        print("DECOMPOSITION FOUND: chi(g_2 (x) g_3) <= 3")
        return 1
    print(f"CERTIFIED EXACT chi(gg_2_3) >= 4 (gamma(3,4) = 4): {len(decs)} base decompositions, {checked} lifts, "
          f"record sha256 {rec['sha256'][:16]}, {rec['seconds']}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
