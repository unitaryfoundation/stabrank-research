"""r29_49_lift.py -- referee route 49: own slice-lemma lift (S0373(4)), written independently.
A decomposition is (coefs, pieces): coefs = list of Gaussian rationals (Fr, Fr), pieces =
int8 code array (r, N) of normalised rays.  lift(coefs, pieces, B) returns every tuple
(v_1..v_r), v_j in {0} u {i^k (-1)^{z.x} u_j(x ^ alpha)}, with sum c_j v_j = B exactly.
Pauli images are hashed for all (alpha, z) at once by a Walsh-Hadamard transform of the
weighted shifted vectors, deduplicated projectively (exactly 2^m rays per piece, asserted),
matched by meet-in-the-middle on 62-bit keys (two primes), every match re-verified exactly.
"""
from math import lcm
import numpy as np
from r29_49_lib import Q1, Q2, J1, J2, modvals, to_gauss, gmodp

PC = None


def parity_table(N):
    global PC
    if PC is None or len(PC) < N:
        PC = np.array([bin(x).count('1') & 1 for x in range(max(N, 2))], np.int8)
    return PC[:N]


def wht_mod(M, p):
    """Walsh-Hadamard transform along axis 1, mod p (M int64, shape (*, N))."""
    M = M.copy()
    R, N = M.shape
    h = 1
    while h < N:
        M = M.reshape(R, N // (2 * h), 2, h)
        a, b = M[:, :, 0, :].copy(), M[:, :, 1, :].copy()
        M[:, :, 0, :] = (a + b) % p
        M[:, :, 1, :] = (a - b) % p
        M = M.reshape(R, N)
        h *= 2
    return M


def pauli_images(u, w1, w2):
    """hashes (mod Q1, Q2) of the 2^m distinct rays (-1)^{z.x} u(x ^ alpha), with (alpha, z)."""
    N = len(u)
    x = np.arange(N)
    sh = x[None, :] ^ x[:, None]                     # sh[alpha, x] = x ^ alpha
    H = []
    for w, p, ip in ((w1, Q1, J1), (w2, Q2, J2)):
        vals = modvals(u, p, ip)
        H.append(wht_mod((w[None, :] * vals[sh]) % p, p).ravel())
    best = None
    for k in range(4):                               # canonical projective key: min over i^k
        h1 = H[0] * pow(J1, k, Q1) % Q1
        h2 = H[1] * pow(J2, k, Q2) % Q2
        key = (h1 << 32) | h2
        best = key if best is None else np.minimum(best, key)
    _, first = np.unique(best, return_index=True)
    assert len(first) == N, (len(first), N)          # stabilizer group has 2^m elements
    return H[0][first], H[1][first], first // N, first % N   # alpha, z


def with_phases(h, p, ip):
    out = np.zeros(1 + 4 * len(h), np.int64)         # 0 -> zero vector, 1+4r+k -> i^k ray r
    for k in range(4):
        out[1 + k::4] = h * pow(ip, k, p) % p
    return out


def image_codes(u, alpha, z, k):
    N = len(u)
    x = np.arange(N)
    v = u[x ^ alpha].astype(np.int16)
    sgn = 2 * parity_table(N)[x & z]
    return np.where(v >= 0, (v + sgn + k) % 4, -1).astype(np.int8)


def combine(parts, coefs, base, sign):
    a1 = np.array([base[0] % Q1], np.int64)
    a2 = np.array([base[1] % Q2], np.int64)
    for (o1, o2), (g1, g2) in zip(parts, coefs):
        a1 = ((a1[:, None] + sign * g1 * o1[None, :]) % Q1).ravel()
        a2 = ((a2[:, None] + sign * g2 * o2[None, :]) % Q2).ravel()
    return (a1 << 32) | a2


def exact_check(coefs, vs, B):
    """sum_j c_j v_j == B exactly (B = (re, im) int arrays)."""
    D = lcm(*[c[0].denominator for c in coefs], *[c[1].denominator for c in coefs])
    re = np.zeros(len(B[0]), object)
    im = np.zeros(len(B[0]), object)
    for c, v in zip(coefs, vs):
        a, b = int(c[0] * D), int(c[1] * D)
        vr, vi = to_gauss(v)
        re = re + a * vr - b * vi
        im = im + a * vi + b * vr
    return bool((re == D * B[0]).all() and (im == D * B[1]).all())


def lift(coefs, pieces, B, seed=4949):
    """all (v_1..v_r) with v_j in {0} u PauliOrbit(u_j) and sum c_j v_j = B; B = (re, im)."""
    r, N = pieces.shape
    rng = np.random.default_rng(seed)
    w1 = rng.integers(1, Q1, N, dtype=np.int64)
    w2 = rng.integers(1, Q2, N, dtype=np.int64)
    parts, info = [], []
    for u in pieces:
        h1, h2, al, zz = pauli_images(u, w1, w2)
        parts.append((with_phases(h1, Q1, J1), with_phases(h2, Q2, J2)))
        info.append((al, zz))
    g = [(gmodp(c, Q1, J1), gmodp(c, Q2, J2)) for c in coefs]
    hb = (int((w1 * ((B[0] + J1 * B[1]) % Q1) % Q1).sum() % Q1),
          int((w2 * ((B[0] + J2 * B[1]) % Q2) % Q2).sum() % Q2))
    kl = r // 2
    KL = combine(parts[:kl], g[:kl], (0, 0), 1)
    KR = combine(parts[kl:], g[kl:], hb, -1)
    KLs = np.sort(KL)
    pos = np.minimum(np.searchsorted(KLs, KR), len(KLs) - 1)
    hitv = np.unique(KR[KLs[pos] == KR])
    sizes = [len(p[0]) for p in parts]
    sols, nfalse = [], 0
    for hv in hitv:
        li = np.nonzero(KL == hv)[0]
        ri = np.nonzero(KR == hv)[0]
        for q in li:
            for s in ri:
                idx = list(np.unravel_index(int(q), sizes[:kl])) + list(np.unravel_index(int(s), sizes[kl:]))
                vs = []
                for j, t in enumerate(idx):
                    t = int(t)
                    if t == 0:
                        vs.append(np.full(N, -1, np.int8))
                    else:
                        rr, k = divmod(t - 1, 4)
                        vs.append(image_codes(pieces[j], int(info[j][0][rr]), int(info[j][1][rr]), k))
                if exact_check(coefs, vs, B):
                    sols.append(vs)
                else:
                    nfalse += 1
    return sols, nfalse


def attach(coefs, pieces, vs, side):
    """new decomposition: piece |side>u_j + |1-side>v_j (new qubit = top bit), renormalised."""
    newp, newc = [], []
    for c, u, v in zip(coefs, pieces, vs):
        s = np.concatenate([u, v]) if side == 0 else np.concatenate([v, u])
        k0 = int(s[np.argmax(s >= 0)])
        newp.append(np.where(s >= 0, (s - k0) % 4, -1).astype(np.int8))
        ph = [(1, 0), (0, 1), (-1, 0), (0, -1)][k0]          # s = i^k0 * normalised
        newc.append((c[0] * ph[0] - c[1] * ph[1], c[0] * ph[1] + c[1] * ph[0]))
    return newc, np.array(newp)
