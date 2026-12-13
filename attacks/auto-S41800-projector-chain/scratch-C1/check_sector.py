"""Referee C1, S47905: Bell basis, swap eigenvalues, sector identity, sector sizes,
preparation coefficient, CCZ twirl. Pure Python, explicit indices.
Two-register basis index: (p << k) | q.  Label a = (x, y) stored as (x << k) | y."""
import itertools, math

def pc(v):
    return bin(v).count("1") & 1

def span(gens):
    D = {0}
    for g in gens:
        D |= {d ^ g for d in D}
    return sorted(D)

def bell(k, x, y):
    v = [0.0] * (1 << 2 * k)
    for b in range(1 << k):
        v[(b << k) | (b ^ x)] = (-1) ** pc(b & y) * 2 ** (-k / 2)
    return v

def swap_index(k, d, i):          # S_d |p,q> : exchange bits of p and q on supp(d)
    p, q = i >> k, i & ((1 << k) - 1)
    m = (p ^ q) & d
    return ((p ^ m) << k) | (q ^ m)

def sectors(k, D):
    sec = {}
    for a in range(1 << 2 * k):
        x, y = a >> k, a & ((1 << k) - 1)
        sec.setdefault(tuple(pc(d & x & y) for d in D), []).append(a)
    return sec

def run(k, gens):
    D = span(gens); r = len(gens); n = 1 << 2 * k; M = 2 ** (2 * k - r)
    assert len(D) == 2 ** r
    wsum = sum(2.0 ** -bin(d).count("1") for d in D if d)
    B = [bell(k, a >> k, a & ((1 << k) - 1)) for a in range(n)]
    for a in range(n):                       # orthonormality and eigenvalues
        for a2 in range(a, n):
            ip = sum(s * t for s, t in zip(B[a], B[a2]))
            assert abs(ip - (a == a2)) < 1e-12
        x, y = a >> k, a & ((1 << k) - 1)
        for d in D:
            Sv = [0.0] * n
            for i in range(n):
                Sv[swap_index(k, d, i)] += B[a][i]
            assert all(abs(Sv[i] - (-1) ** pc(d & x & y) * B[a][i]) < 1e-12 for i in range(n))
    sec = sectors(k, D)
    assert len(sec) == 2 ** r                # every character occurs
    sizes = sorted(len(v) for v in sec.values())
    sig = min(sec, key=lambda s: (len(sec[s]), s)); S = sec[sig]
    for d in D:                              # tr S_d = 2^(2k-|d|)
        assert sum(swap_index(k, d, i) == i for i in range(n)) == 2 ** (2 * k - bin(d).count("1"))
    # identity  I = 2^r U U^T - sum_{d != 0} sigma(d) S_d
    err = 0.0
    for i in range(n):
        for j in range(n):
            val = 2 ** r * sum(B[a][i] * B[a][j] for a in S)
            for t, d in enumerate(D):
                if d and swap_index(k, d, j) == i:
                    val -= (-1) ** sig[t]
            err = max(err, abs(val - (i == j)))
    # preparation: 2^{(3k-r)/2} <D,sigma|_3 c_k = indicator of S
    ck = lambda x, y, z: 2 ** (-1.5 * k) * (-1) ** pc(x & y & z)
    perr = 0.0
    for a in range(n):
        x, y = a >> k, a & ((1 << k) - 1)
        co = 2 ** ((3 * k - r) / 2) * sum(2 ** (-r / 2) * (-1) ** sig[t] * ck(x, y, d) for t, d in enumerate(D))
        perr = max(perr, abs(co - (a in S)))
    print(f"k={k} D={D} r={r} sum 2^-|d|={wsum:.4f} sector sizes={sizes} M={M} 2M={2*M}"
          f" |S|={len(S)} identity err={err:.1e} prep err={perr:.1e}")
    assert sizes[0] >= 1 and sizes[0] <= M and (wsum > 1 or sizes[-1] <= 2 * M)

def twirl(k):
    N = 1 << 3 * k; m = (1 << k) - 1
    g = lambda i: pc((i >> 2 * k) & (i >> k) & i & m)
    c = [2 ** (-1.5 * k) * (-1) ** g(i) for i in range(N)]
    bad = 0
    for b in range(N):
        for e in range(N):
            v = [(-1) ** pc(e & i) * c[i] for i in range(N)]                 # Z^e c_k
            Tv = [(-1) ** g(i) * (-1) ** g(i ^ b) * v[i ^ b] for i in range(N)]  # C X^b C v
            bad += any(abs(Tv[i] - (-1) ** pc(b & e) * v[i]) > 1e-12 for i in range(N))
    print(f"k={k}: twirl T_b Z^e c_k = (-1)^(b.e) Z^e c_k fails for {bad} of {N*N} pairs (b,e)")

run(1, [1]); run(2, [3]); run(2, [1]); run(3, [7]); run(3, [3, 5]); run(3, [7, 3]); run(4, [15, 3])
twirl(1); twirl(2)
