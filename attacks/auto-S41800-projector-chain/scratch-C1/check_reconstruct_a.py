"""Referee C1, S47905, exact tests at fixed hashes (pure Python):
 (i)   the ideal input decodes exactly: G(c_k) = G0 = diag(1_S);
 (ii)  A_{j,e}^dagger A_{j,e} is diagonal with entries = bucket counts in the sector S_e;
 (iii) exact average over all b of E^dagger E equals sum_e |alpha_e|^2 A_e^dagger A_e
       for a complex perturbation (cross terms vanish)."""
import os, sys, random, cmath
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recon_lib import Setup, pc, gram

def run(k, gens, seed, eps=0.3):
    rng = random.Random(seed)
    st = Setup(k, gens); n, N, S = st.n, st.N, st.S
    hs, asg, tries = st.draw_good(rng)
    G0 = [[(1.0 if (p == q and p in S) else 0.0) for q in range(n)] for p in range(n)]
    G = st.decode(hs, asg, st.c)
    e1 = max(abs(G[p][q] - G0[p][q]) for p in range(n) for q in range(n))
    # (ii) per-hash structure for every e
    worst_off, worst_cnt, maxbucket = 0.0, 0.0, 0
    Ae = {}
    for e in range(N):
        v = st.zc(e)
        w = st.project(v)
        Se = [a for a in range(n) if abs(w[a]) > 1e-9]          # the sector S_e
        assert all(abs(abs(w[a]) - 1) < 1e-9 for a in Se) and len(Se) <= 2 * st.M
        for j in range(st.J):
            Gj = st.decode(hs, asg, v, only_j=j)
            P = gram(Gj, Gj, range(n))
            for p in range(n):
                cnt = sum(hs[j][a2] == hs[j][p] for a2 in Se) if asg.get(p) == j else 0
                worst_cnt = max(worst_cnt, abs(P[p][p] - cnt)); maxbucket = max(maxbucket, cnt)
                worst_off = max(worst_off, max(abs(P[p][q]) for q in range(n) if q != p))
        Ae[e] = st.decode(hs, asg, v)
    # (iii) complex perturbation, exact b-average
    delta = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(N)]
    nd = sum(abs(z) ** 2 for z in delta) ** 0.5
    delta = [eps * z / nd for z in delta]
    f = [st.c[i] + delta[i] for i in range(N)]
    alpha = [sum(st.zc(e)[i] * delta[i] for i in range(N)) for e in range(N)]   # Z^e c_k is real
    assert abs(sum(abs(z) ** 2 for z in alpha) - eps ** 2) < 1e-9
    lhs = [[0j] * len(S) for _ in S]
    for b in range(N):
        Gb = st.decode(hs, asg, st.twirl(b, f))
        Eb = [[Gb[p][q] - G0[p][q] for q in range(n)] for p in range(n)]
        assert all(abs(Eb[p][q]) < 1e-12 for p in range(n) for q in range(n) if q not in S)
        P = gram(Eb, Eb, S)
        lhs = [[lhs[i][j] + P[i][j] / N for j in range(len(S))] for i in range(len(S))]
    rhs = [[0j] * len(S) for _ in S]
    for e in range(N):
        P = gram(Ae[e], Ae[e], S)
        rhs = [[rhs[i][j] + abs(alpha[e]) ** 2 * P[i][j] for j in range(len(S))] for i in range(len(S))]
    e3 = max(abs(lhs[i][j] - rhs[i][j]) for i in range(len(S)) for j in range(len(S)))
    # linearity check: E_b = sum_e alpha_e (-1)^{b.e} A_e for one b
    b = rng.randrange(N)
    Gb = st.decode(hs, asg, st.twirl(b, f))
    e4 = max(abs(Gb[p][q] - G0[p][q] - sum(alpha[e] * (-1) ** pc(b & e) * Ae[e][p][q] for e in range(N)))
             for p in range(n) for q in range(n))
    print(f"k={k} D={st.D} |S|={len(S)} ell={st.ell} J={st.J} draws to hit isolation={tries}: "
          f"(i) {e1:.1e}  (ii) off-diag {worst_off:.1e}, |diag-count| {worst_cnt:.1e}, max bucket {maxbucket}  "
          f"(iii) {e3:.1e}  linear expansion {e4:.1e}")

run(1, [1], 11); run(1, [1], 12); run(2, [3], 21); run(2, [1], 22); run(2, [3], 23)
