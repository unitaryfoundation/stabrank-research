"""Referee C1, S47905, Monte Carlo over the hashes (conditioned on isolation) and over b:
 (iv) Pr[isolation], conditional mean bucket sizes (claim <= 4), and
      lambda_max( E[A_e^dagger A_e | G] ) for every e (claim <= 4 J^2);
 (v)  mean of ||E U^dagger||_F^2, ||E E'^dagger||_F^2 and ||X - I||_F^2 for two independent
      copies, against beta M, beta^2 M and 3 2^(2k+r) (2 beta + beta^2); also one copy reused."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recon_lib import Setup, pc, gram, lam_max

def fro2(A):
    return sum(abs(z) ** 2 for row in A for z in row)

def mul_dag(A, Bm, cols):                 # A Bm^dagger, summing over the columns in cols
    n = len(A)
    return [[sum(A[p][a] * Bm[q][a].conjugate() for a in cols) for q in range(n)] for p in range(n)]

def run(k, gens, seed, nh=400, nx=3000, eps_list=(0.02, 0.2, 1.0)):
    rng = random.Random(seed)
    st = Setup(k, gens); n, N, S, J, M, r = st.n, st.N, st.S, st.J, st.M, st.r
    G0 = [[(1.0 if (p == q and p in S) else 0.0) for q in range(n)] for p in range(n)]
    acc = {e: [[0j] * len(S) for _ in S] for e in range(N)}
    bucket = {}; tot_tries = 0
    for _ in range(nh):
        hs, asg, tries = st.draw_good(rng); tot_tries += tries
        for tau, Stau in st.sec.items():
            for j in range(J):
                for a in S:
                    key = (tau, j, a)
                    bucket[key] = bucket.get(key, 0) + sum(hs[j][a2] == hs[j][a] for a2 in Stau)
        for e in range(N):
            Ae = st.decode(hs, asg, st.zc(e))
            P = gram(Ae, Ae, S)
            acc[e] = [[acc[e][i][j2] + P[i][j2] / nh for j2 in range(len(S))] for i in range(len(S))]
    lam = max(lam_max(acc[e]) for e in range(N))
    print(f"k={k} D={st.D} |S|={len(S)} M={M} J={J}: Pr[G] ~ {nh/tot_tries:.3f} (claim >= 0.5); "
          f"max cond. mean bucket {max(bucket.values())/nh:.3f} (claim <= 4); "
          f"max_e lambda_max E[A_e^dag A_e|G] = {lam:.3f} (claim <= 4J^2 = {4*J*J})")
    delta0 = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(N)]
    nd = fro2([delta0]) ** 0.5
    for eps in eps_list:
        f = [st.c[i] + eps * delta0[i] / nd for i in range(N)]
        beta = 4 * J * J * eps * eps
        s1 = s2 = s3 = s4 = 0.0
        for _ in range(nx):
            Es = []
            for _copy in range(2):
                hs, asg, _t = st.draw_good(rng)
                Gb = st.decode(hs, asg, st.twirl(rng.randrange(N), f))
                Es.append((Gb, [[Gb[p][q] - G0[p][q] for q in range(n)] for p in range(n)]))
            (G1, E1), (G2, E2) = Es
            s1 += fro2(mul_dag(E1, G0, S)) / nx                    # ||E U^dagger||_F^2
            s2 += fro2(mul_dag(E1, E2, S)) / nx                    # ||E E'^dagger||_F^2
            X = mul_dag(G1, G2, S)
            s3 += 4 ** r * fro2([[X[p][q] - G0[p][q] for q in range(n)] for p in range(n)]) / nx
            X = mul_dag(G1, G1, S)                                 # one copy reused
            s4 += 4 ** r * fro2([[X[p][q] - G0[p][q] for q in range(n)] for p in range(n)]) / nx
        bound = 3 * 2 ** (2 * k + r) * (2 * beta + beta * beta)
        print(f"  eps={eps}: beta={beta:.3g}  E||EU^+||^2={s1:.4g} (<= beta M = {beta*M:.4g})  "
              f"E||EE'^+||^2={s2:.4g} (<= beta^2 M = {beta*beta*M:.4g})  "
              f"E||X-I||^2={s3:.4g} (<= {bound:.4g})  one copy: {s4:.4g}")

run(1, [1], 5, nh=2000, nx=3000)
run(2, [3], 6, nh=300, nx=600)
