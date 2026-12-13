"""Referee C2, S47905, part 2: simulate the preparation maps and decoders from first principles on
Z^e c_k (every e), compare with the claimed structure, and check the twirl average by enumerating all b."""
import os, sys, random, cmath, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s47905_lib import Setup, par
from s47905_fp1 import cvec, csign


def prep_decode(st, v, hs, asg, bells):
    """Uhat (columns in S only, dict a -> column) for an input vector v on 3k qubits, index (a << k) | z."""
    k, N = st.k, st.N
    scale = 2.0 ** ((3 * k - st.r) / 2)
    w = [sum(st.sigma(d) * v[(a << k) | d] for d in st.D) / 2 ** (st.r / 2) for a in range(N)]
    cols = {a: [0j] * N for a in st.S}
    for j, masks in enumerate(hs):
        out = {}  # hash value -> vector on the two k-qubit registers
        for a in range(N):
            if abs(w[a]) > 1e-15:
                vec = out.setdefault(st.h(masks, a), [0j] * N)
                for i, t in enumerate(bells[a]):
                    if t:
                        vec[i] += w[a] * t
        for a, ja in asg.items():  # decoder L_j: |h_j(a)> -> |a> for the labels assigned to j
            if ja == j and st.h(masks, a) in out:
                col = out[st.h(masks, a)]
                for i in range(N):
                    cols[a][i] += scale * col[i]
    return cols


def predicted(st, e, hs, asg, bells):
    """Claimed A_e: column a = sum over a' in S_e with h_{j(a)}(a') = h_{j(a)}(a) of (-1)^{e1.x'+e2.y'} B_{a'}."""
    k, N = st.k, st.N
    e3, e12 = e & (st.n - 1), e >> k
    key = tuple(t ^ par(g & e3) for t, g in zip(st.sig_key, st.gens))
    Se = st.sectors[key]
    cols, buckets = {}, {}
    for a in st.S:
        m = hs[asg[a]]
        buckets[a] = [a2 for a2 in Se if st.h(m, a2) == st.h(m, a)]
        col = [0.0] * N
        for a2 in buckets[a]:
            s = -1.0 if par(e12 & a2) else 1.0
            for i, t in enumerate(bells[a2]):
                col[i] += s * t
        cols[a] = col
    return cols, buckets


def gram(cols, S):
    return [[sum(u.conjugate() * v for u, v in zip(cols[a1], cols[a2])) for a2 in S] for a1 in S]


def run(k, gens, rng, ntuples):
    st = Setup(k, gens)
    N, V, S = st.N, 1 << (3 * k), st.S
    bells = [st.bell(a) for a in range(N)]
    c = cvec(k)
    worst_struct = worst_twirl = 0.0
    for _ in range(ntuples):
        hs, asg, _rej = st.draw(rng)
        A = {}
        for e in range(V):
            ze = [(-1.0 if par(e & i) else 1.0) * c[i] for i in range(V)]
            A[e] = prep_decode(st, ze, hs, asg, bells)
            pred, buckets = predicted(st, e, hs, asg, bells)
            worst_struct = max(worst_struct, max(abs(A[e][a][i] - pred[a][i]) for a in S for i in range(N)))
            for a in S:  # same-hash columns use disjoint buckets; squared norm = bucket size
                assert abs(sum(abs(t) ** 2 for t in A[e][a]) - len(buckets[a])) < 1e-9
                for a2 in S:
                    if a2 != a and asg[a2] == asg[a]:
                        assert not set(buckets[a]) & set(buckets[a2])
        for a in S:  # the ideal input decodes exactly: A_0 = U
            assert max(abs(A[0][a][i] - bells[a][i]) for i in range(N)) < 1e-12
        # adversarial dense complex error, then enumerate the twirl
        al = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(V)]
        nrm = math.sqrt(sum(abs(t) ** 2 for t in al))
        al = [0.3 * t / nrm for t in al]
        f = list(map(complex, c))
        for e in range(V):
            for i in range(V):
                f[i] += al[e] * (-1.0 if par(e & i) else 1.0) * c[i]
        avg = [[0j] * len(S) for _ in S]
        for b in range(V):
            tb = [csign(k, i) * csign(k, i ^ b) * f[i ^ b] for i in range(V)]
            Uh = prep_decode(st, tb, hs, asg, bells)
            Ecols = {a: [Uh[a][i] - bells[a][i] for i in range(N)] for a in S}
            g = gram(Ecols, S)
            avg = [[avg[p][q] + g[p][q] / V for q in range(len(S))] for p in range(len(S))]
        rhs = [[0j] * len(S) for _ in S]
        for e in range(V):
            g = gram(A[e], S)
            rhs = [[rhs[p][q] + abs(al[e]) ** 2 * g[p][q] for q in range(len(S))] for p in range(len(S))]
        worst_twirl = max(worst_twirl, max(abs(avg[p][q] - rhs[p][q]) for p in range(len(S)) for q in range(len(S))))
    print("k=%d r=%d: %d hash tuples; max |A_e - claimed form| over all e: %.2e; "
          "max |E_b[E^dag E] - sum_e |alpha_e|^2 A_e^dag A_e|: %.2e" % (k, st.r, ntuples, worst_struct, worst_twirl))
    assert worst_struct < 1e-9 and worst_twirl < 1e-9


rng = random.Random(4790502)
run(1, [0b1], rng, 6)
run(2, [0b11], rng, 4)
run(3, [0b110, 0b011], rng, 1)
print("fp2: all assertions passed")
