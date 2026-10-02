"""Route 27: route 04 Conj 3.2 test by greedy + exchange (like 01's capsa):
N stabilizer phase states on the full d-cube, maximise the point capture at 0,
cap = 2^{-d} 1^T G^{+} 1.  Candidates: members perturbed by 1-4 random flips, plus random ones."""
import numpy as np, sys, time

I4 = np.array([1, 1j, -1, -1j])


def phases_to_vec(Y, a, Q, d):
    ph = (Y @ a + 2 * ((Y @ np.triu(Q, 1)) * Y).sum(1)) % 4
    return I4[ph] * 2.0 ** (-d / 2)


def perturb(rng, a, Q, d, r):
    a, Q = a.copy(), Q.copy()
    for _ in range(r):
        u = rng.random()
        if u < 0.4:          # rank-2 block (-1)^{x_s x_t + c1 x_s + c2 x_t}
            s, t = sorted(rng.choice(d, 2, replace=False))
            Q[s, t] ^= 1
            a[s] = (a[s] + 2 * rng.integers(0, 2)) % 4
            a[t] = (a[t] + 2 * rng.integers(0, 2)) % 4
        elif u < 0.7:
            s, t = sorted(rng.choice(d, 2, replace=False))
            Q[s, t] ^= 1
        else:
            s = rng.integers(0, d)
            a[s] = (a[s] + rng.integers(1, 4)) % 4
    return a, Q


def capval(V, d):
    G = np.conj(V) @ V.T
    one = np.ones(len(V))
    return float(np.real(one @ np.linalg.pinv(G, rcond=1e-10, hermitian=True) @ one)) * 2.0 ** (-d)


def run(rng, d, N, pool, passes):
    idx = np.arange(1 << d)
    Y = ((idx[:, None] >> np.arange(d)) & 1).astype(np.int64)
    mem = [(np.zeros(d, int), np.zeros((d, d), int))]
    V = [phases_to_vec(Y, *mem[0], d)]

    def cands(mem):
        out = []
        for _ in range(pool):
            if rng.random() < 0.2:
                a, Q = rng.integers(0, 4, d), rng.integers(0, 2, (d, d))
            else:
                a, Q = mem[rng.integers(0, len(mem))]
                a, Q = perturb(rng, a, Q, d, int(rng.integers(1, 5)))
            out.append((a, Q))
        return out

    def best_add(V, mem):
        C = cands(mem)
        Cv = np.array([phases_to_vec(Y, a, Q, d) for a, Q in C])
        Vm = np.array(V)
        G = np.conj(Vm) @ Vm.T
        Gi = np.linalg.pinv(G, rcond=1e-10, hermitian=True)
        one = np.ones(len(V))
        w = Gi @ one
        g = np.conj(Vm) @ Cv.T                # k x pool: <v_i, c>
        s = 1 - np.real(np.sum(np.conj(g) * (Gi @ g), axis=0))
        num = np.abs(1 - np.conj(g).T @ w) ** 2   # b_c = 1 (phase 0 at 0), minus g^* w
        gain = np.where(s > 1e-9, num / np.maximum(s, 1e-12), -1)
        j = int(np.argmax(gain))
        return C[j], Cv[j]

    while len(V) < N:
        c, cv = best_add(V, mem)
        mem.append(c)
        V.append(cv)
    cur = capval(np.array(V), d)
    for p in range(passes):
        for i in range(N):
            m2, V2 = mem[:i] + mem[i + 1:], V[:i] + V[i + 1:]
            c, cv = best_add(V2, mem)
            newV = V2[:i] + [cv] + V2[i:]
            new = capval(np.array(newV), d)
            if new > cur:
                cur, V, mem = new, newV, m2[:i] + [c] + m2[i:]
    return cur


if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1]))
    pool, passes = int(sys.argv[2]), int(sys.argv[3])
    for d in [int(x) for x in sys.argv[4].split(',')]:
        for N in [int(x) for x in sys.argv[5].split(',')]:
            t0 = time.time()
            c = run(rng, d, N, pool, passes)
            print(f'c32greedy d={d:2d} N={N:3d} | cap {c:.5f} | cap/(N 2^-d) {c*2**d/N:.3f} | '
                  f'cap/(N^2 2^-d) {c*2**d/N**2:.3f} | cap/min(1,N^2 2^-d) {c/min(1, N**2*2.0**-d):.3f} ({time.time()-t0:.1f}s)', flush=True)
