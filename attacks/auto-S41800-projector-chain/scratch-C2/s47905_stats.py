"""Referee C2, S47905, part 3: the conditional expectation G_tau = E[A_e^dag A_e | isolation] per sector tau
(exact over all hash tuples at k=1, sampled otherwise), against the claimed bounds 4 (per hash, diagonal)
and 4 J^2 (operator norm). In Bell coordinates A_e^dag A_e depends on e only through the sector of e."""
import os, sys, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s47905_lib import Setup, par


def grams(st, hs, asg):
    """For each sector key: Gram matrix over S of A_e, and per-hash diagonal N_{j,e}(a) 1[j(a)=j]."""
    S, out = st.S, {}
    hv = [[st.h(m, a) for a in range(st.N)] for m in hs]
    for key, Se in st.sectors.items():
        memb = {a: frozenset(a2 for a2 in Se if hv[asg[a]][a2] == hv[asg[a]][a]) for a in S}
        G = [[len(memb[a1] & memb[a2]) for a2 in S] for a1 in S]
        out[key] = G
    return out


def lam_max(G, iters=300):
    n = len(G)
    v = [1.0] * n
    lam = 0.0
    for _ in range(iters):
        w = [sum(G[i][j] * v[j] for j in range(n)) for i in range(n)]
        lam = max(abs(t) for t in w)
        if lam == 0:
            return 0.0
        v = [t / lam for t in w]
    num = sum(v[i] * sum(G[i][j] * v[j] for j in range(n)) for i in range(n))
    return num / sum(t * t for t in v)


def all_tuples(st):
    one = list(itertools.product(range(1 << (2 * st.k)), repeat=st.ell))
    return itertools.product(one, repeat=st.J)


def run(k, gens, rng, nsamp, exact=False):
    st = Setup(k, gens)
    S, nS, J = st.S, len(st.S), st.J
    acc = {key: [[0.0] * nS for _ in S] for key in st.sectors}
    maxdiag_single = 0  # largest bucket size seen in one realization
    tot = good = 0
    source = all_tuples(st) if exact else None
    while True:
        if exact:
            hs = next(source, None)
            if hs is None:
                break
            hs = [list(m) for m in hs]
        else:
            if good >= nsamp:
                break
            hs = [st.rand_hash(rng) for _ in range(J)]
        tot += 1
        asg = st.assign(hs)
        if asg is None:
            continue
        good += 1
        for key, G in grams(st, hs, asg).items():
            A = acc[key]
            for i in range(nS):
                maxdiag_single = max(maxdiag_single, G[i][i])
                for j in range(nS):
                    A[i][j] += G[i][j]
    print("--- k=%d r=%d |S|=%d M=%d ell=%d J=%d: %s, %d tuples, isolation frequency %.4f (claimed >= 1/2; union bound gives >= %.4f)" % (
        k, st.r, nS, st.M, st.ell, J, "EXACT enumeration" if exact else "sampled", tot, good / tot, 1 - nS * 2.0 ** (-J)))
    for key in sorted(acc):
        G = [[t / good for t in row] for row in acc[key]]
        diag = max(G[i][i] for i in range(nS))
        tr = sum(G[i][i] for i in range(nS))
        print("  sector %s (size %2d)%s: max diag of E[A^dag A] = %.4f (per-hash claim <= 4, summed claim <= 4J = %d); "
              "lambda_max = %.4f (claim <= 4J^2 = %d); trace = %.3f (claim <= 4J^2 M = %d)" % (
                  key, len(st.sectors[key]), " = S" if key == st.sig_key else "    ", diag, 4 * J,
                  lam_max(G), 4 * J * J, tr, 4 * J * J * st.M))
        assert lam_max(G) <= 4 * J * J
    print("  largest single-realization bucket size N_{j,e}(a):", maxdiag_single)


if __name__ == "__main__":
    rng = random.Random(4790503)
    run(1, [0b1], rng, 0, exact=True)
    run(2, [0b11], rng, 4000)
    run(2, [], rng, 2000)
    run(3, [0b110, 0b011], rng, 1500)
    run(3, [0b111], rng, 400)
    print("stats: done")
