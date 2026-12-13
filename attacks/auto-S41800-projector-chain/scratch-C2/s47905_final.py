"""Referee C2, S47905, part 4: Monte Carlo of E ||X - I||_F^2 for explicit complex adversarial f,
against the bound 3 * 2^{2k+r} (2 beta + beta^2), beta = 4 J^2 eps^2. Bell coordinates on the rows
(an orthogonal change of basis; the form of A_e used here was validated against first principles in fp2)."""
import os, sys, random, cmath
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s47905_lib import Setup, par


def error_matrix(st, alpha, b, hs, asg):
    """E = sum_e alpha_e (-1)^{b.e} A_e as dict row a' -> dict column a -> value (columns in S)."""
    k, n = st.k, st.n
    hv = [[st.h(m, a) for a in range(st.N)] for m in hs]
    coef = {}  # (sector key, a') -> sum of alpha_e (-1)^{b.e} (-1)^{e12.a'}
    for e, al in alpha.items():
        key = tuple(t ^ par(g & e & (n - 1)) for t, g in zip(st.sig_key, st.gens))
        s = -al if par(b & e) else al
        for a2 in st.sectors[key]:
            coef[(key, a2)] = coef.get((key, a2), 0j) + (-s if par((e >> k) & a2) else s)
    E = {}
    for (key, a2), cval in coef.items():
        for a in st.S:
            j = asg[a]
            if hv[j][a2] == hv[j][a]:
                E.setdefault(a2, {})[a] = E.get(a2, {}).get(a, 0j) + cval
    return E


def frob_sq(st, E, E2):
    """|| E U^T + U E2^dag + E E2^dag ||_F^2 with U = indicator of S in Bell coordinates."""
    S = set(st.S)
    Y = {}
    for p, row in E.items():
        for q, v in row.items():
            Y[(p, q)] = Y.get((p, q), 0j) + v
    for q, row in E2.items():
        for p, v in row.items():
            Y[(p, q)] = Y.get((p, q), 0j) + v.conjugate()
    for p, row in E.items():
        for q, row2 in E2.items():
            t = sum(v * row2[a].conjugate() for a, v in row.items() if a in row2)
            if t:
                Y[(p, q)] = Y.get((p, q), 0j) + t
    return sum(abs(v) ** 2 for v in Y.values())


def families(st, eps, rng):
    k, n, N = st.k, st.n, st.N
    ph = cmath.exp(0.7j)
    big = max((key for key in st.sectors if key != st.sig_key), key=lambda t: len(st.sectors[t]), default=None)
    e3big = next((z for z in range(n) if tuple(t ^ par(g & z) for t, g in zip(st.sig_key, st.gens)) == big), 0)
    a0 = rng.randrange(N)
    fam = {
        "single e, sector of S": {(5 % N or 1) << k: eps * ph},
        "single e, largest other sector": {((3 % N) << k) | e3big: eps * ph},
        "f = (1+eps) c_k (e=0, real)": {0: eps},
        "one Bell label of the other sector": {(e12 << k) | e3big: eps / 2 ** k * (-1 if par(e12 & a0) else 1) for e12 in range(N)},
        "half on e=0, half on other sector": {0: eps / 2 ** 0.5, ((1 % N) << k) | e3big: eps / 2 ** 0.5 * ph},
    }
    return fam


def run(k, gens, rng, nsamp):
    st = Setup(k, gens)
    V = 1 << (3 * k)
    print("--- k=%d r=%d |S|=%d J=%d, %d samples of (b, hashes, b', hashes') per line" % (k, st.r, len(st.S), st.J, nsamp))
    for eps in (0.02, 0.5):
        beta = 4 * st.J ** 2 * eps ** 2
        bound = 3 * 2 ** (2 * k + st.r) * (2 * beta + beta ** 2)
        for name, alpha in families(st, eps, rng).items():
            assert abs(sum(abs(v) ** 2 for v in alpha.values()) - eps ** 2) < 1e-12
            tot = mx = 0.0
            for _ in range(nsamp):
                hs, asg, _r = st.draw(rng)
                hs2, asg2, _r = st.draw(rng)
                E = error_matrix(st, alpha, rng.randrange(V), hs, asg)
                E2 = error_matrix(st, alpha, rng.randrange(V), hs2, asg2)
                val = 4 ** st.r * frob_sq(st, E, E2)
                tot += val
                mx = max(mx, val)
            print("  eps=%.2f %-36s mean ||X-I||_F^2 = %10.4g  max = %10.4g  bound = %10.4g  mean/bound = %.2e" % (
                eps, name, tot / nsamp, mx, bound, tot / nsamp / bound))
            assert tot / nsamp <= bound


rng = random.Random(4790504)
run(1, [0b1], rng, 2000)
run(2, [0b11], rng, 1500)
run(3, [0b110, 0b011], rng, 300)
print("final: done")
