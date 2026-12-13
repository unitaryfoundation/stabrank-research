"""Referee C2, S47905, part 1: Bell vectors, swap eigenvalues, sectors, the identity
I = 2^r U U^T - sum_{d != 0} sigma(d) S_d, traces, and the twirl signs T_b Z^e c_k = (-1)^{b.e} Z^e c_k."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s47905_lib import Setup, par


def cvec(k):
    n = 1 << k
    return [(-1.0 if par((i >> (2 * k)) & (i >> k) & i & (n - 1)) else 1.0) / 2 ** (1.5 * k) for i in range(1 << (3 * k))]


def csign(k, i):
    return -1.0 if par((i >> (2 * k)) & (i >> k) & i & ((1 << k) - 1)) else 1.0


def run(k, gens, rng):
    st = Setup(k, gens)
    N, r = st.N, st.r
    print("--- k=%d D=span%s r=%d ell=%d J=%d M=%d  sum_{d!=0}2^-|d| = %.4f" % (
        k, [bin(g) for g in gens], r, st.ell, st.J, st.M, st.hyp))
    assert st.hyp <= 1
    bells = [st.bell(a) for a in range(N)]
    # orthonormality of the Bell vectors
    for a in range(N):
        for a2 in range(a, N):
            ip = sum(s * t for s, t in zip(bells[a], bells[a2]))
            assert abs(ip - (a == a2)) < 1e-12
    # S_d B_a = (-1)^{d.(x*y)} B_a, and tr S_d = 2^{2k-|d|}
    for d in st.D:
        for a in range(N):
            w = [0.0] * N
            for i in range(N):
                w[st.swap_index(d, i)] += bells[a][i]
            assert max(abs(w[i] - st.chi(a, d) * bells[a][i]) for i in range(N)) < 1e-12
        assert sum(1 for i in range(N) if st.swap_index(d, i) == i) == 2 ** (2 * k - bin(d).count("1"))
    sizes = sorted(len(v) for v in st.sectors.values())
    print("sector sizes:", sizes, " |S| =", len(st.S), " sigma key =", st.sig_key)
    assert len(sizes) == 1 << r and 1 <= len(st.S) <= st.M and sizes[-1] <= 2 * st.M
    # labels of S really have character sigma
    for a in range(N):
        assert (a in st.S) == all(st.chi(a, d) == st.sigma(d) for d in st.D)
    # identity
    X = [[0.0] * N for _ in range(N)]
    for a in st.S:
        v = bells[a]
        for i in range(N):
            if v[i]:
                for j in range(N):
                    X[i][j] += (1 << r) * v[i] * v[j]
    for d in st.D:
        if d:
            for i in range(N):
                X[st.swap_index(d, i)][i] -= st.sigma(d)
    err = max(abs(X[i][j] - (i == j)) for i in range(N) for j in range(N))
    print("max entry error of I = 2^r U U^T - sum sigma(d) S_d :", err)
    assert err < 1e-12
    # twirl signs on the basis Z^e c_k
    c = cvec(k)
    V = 1 << (3 * k)
    assert abs(sum(t * t for t in c) - 1) < 1e-12
    pairs = [(b, e) for b in range(V) for e in range(V)] if k <= 2 else [
        (rng.randrange(V), rng.randrange(V)) for _ in range(300)]
    worst = 0.0
    for b, e in pairs:
        ze = [(-1.0 if par(e & i) else 1.0) * c[i] for i in range(V)]
        tb = [csign(k, i) * csign(k, i ^ b) * ze[i ^ b] for i in range(V)]
        s = -1.0 if par(b & e) else 1.0
        worst = max(worst, max(abs(tb[i] - s * ze[i]) for i in range(V)))
    print("twirl: max |T_b Z^e c - (-1)^{b.e} Z^e c| over %d pairs (b,e): %.2e" % (len(pairs), worst))
    assert worst < 1e-12


rng = random.Random(4790501)
run(1, [0b1], rng)
run(2, [0b11], rng)
run(3, [0b110, 0b011], rng)
run(3, [0b111], rng)
run(2, [], rng)
print("fp1: all assertions passed")
