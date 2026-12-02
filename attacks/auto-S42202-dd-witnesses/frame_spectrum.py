"""Spectrum of the stabilizer fat-point frame and distance of T-powers (S42205, S42202).

For n qubits (N = 2^n), k > d >= 1: J_{k,d} = span{ s^{d+1} . y : s stabilizer, y in Sym^{k-d-1} }
inside Sym^k(C^N), modelled as degree-k polynomials in N variables with the Bombieri inner
product (monomials x^a orthogonal, ||x^a||^2 = a!/k!); psi^{(x)k} <-> (psi . x)^k.
Prints, for each (k, d): dim Sym^k, dim J, lambda_{k,d} (least nonzero eigenvalue of
Sigma = sum_s Pi_{V_s}, one s per ray), the largest eigenvalue below the rank cut (numerical
zero level), and dist(T^{(x)nk}, J). Usage: frame_spectrum.py n kmax
"""
import sys, itertools, math
import numpy as np

def stab_states(n):
    N = 2 ** n
    H = np.array([[1, 1], [1, -1]]) / math.sqrt(2); S = np.diag([1, 1j]); I2 = np.eye(2)
    def on(q, g):
        m = np.array([[1.0]])
        for j in range(n):
            m = np.kron(m, g if j == q else I2)
        return m
    gates = [on(q, H) for q in range(n)] + [on(q, S) for q in range(n)]
    for c in range(n):
        for t in range(n):
            if c != t:
                P = np.zeros((N, N))
                for x in range(N):
                    bits = [(x >> (n - 1 - j)) & 1 for j in range(n)]
                    if bits[c]:
                        bits[t] ^= 1
                    P[sum(b << (n - 1 - j) for j, b in enumerate(bits)), x] = 1
                gates.append(P)
    def key(v):
        i = int(np.argmax(np.abs(v) > 1e-9)); w = v / (v[i] / abs(v[i]))
        return tuple(np.round(w, 6).view(float))
    v0 = np.zeros(N, complex); v0[0] = 1
    seen = {key(v0): v0}; frontier = [v0]
    while frontier:
        nxt = []
        for v in frontier:
            for g in gates:
                w = g @ v; kk = key(w)
                if kk not in seen:
                    seen[kk] = w; nxt.append(w)
        frontier = nxt
    return list(seen.values())

def monomials(N, k):
    return [a for a in itertools.product(range(k + 1), repeat=N) if sum(a) == k]

def power_coeffs(v, e, N):
    """coefficients of (v . x)^e as dict exponent -> coefficient"""
    out = {}
    for a in monomials(N, e):
        c = math.factorial(e)
        for ai in a:
            c //= math.factorial(ai)
        out[a] = c * np.prod([v[i] ** a[i] for i in range(N)])
    return out

def main(n, kmax, kmin=2):
    N = 2 ** n
    S = stab_states(n)
    t = np.array([1, np.exp(1j * math.pi / 4)]) / math.sqrt(2)
    T = t
    for _ in range(n - 1):
        T = np.kron(T, t)
    print(f"n={n} N={N} rays={len(S)}", flush=True)
    for k in range(kmin, kmax + 1):
        mons = monomials(N, k); idx = {a: i for i, a in enumerate(mons)}; D = len(mons)
        w = np.array([math.sqrt(np.prod([math.factorial(ai) for ai in a]) / math.factorial(k)) for a in mons])
        tv = np.zeros(D, complex)
        for a, c in power_coeffs(T, k, N).items():
            tv[idx[a]] = c * w[idx[a]]
        tv /= np.linalg.norm(tv)
        for d in range(k - 1, 0, -1):
            Sigma = np.zeros((D, D), complex)
            for s in S:
                ps = power_coeffs(s, d + 1, N); cols = []
                for b in monomials(N, k - d - 1):
                    col = np.zeros(D, complex)
                    for a, c in ps.items():
                        ab = tuple(x + y for x, y in zip(a, b)); col[idx[ab]] += c
                    cols.append(col * w)
                Q, R = np.linalg.qr(np.array(cols).T)
                Sigma += Q @ Q.conj().T
            ev, U = np.linalg.eigh(Sigma)
            rank = int(np.sum(ev > 1e-8 * ev[-1]))
            if rank == D:
                break  # J only grows as d decreases (s^(d+1) Sym^(k-d-1) contains s^(d+2) Sym^(k-d-2))
            lam = ev[D - rank]; zero_level = ev[D - rank - 1]
            UJ = U[:, D - rank:]
            dist = math.sqrt(max(0.0, 1 - np.linalg.norm(UJ.conj().T @ tv) ** 2))
            print(f"k={k} d={d} D={D} dimJ={rank} lambda={lam:.3e} zero_level={zero_level:.1e} "
                  f"dist_T={dist:.6f} k/d={k/d:.3f}", flush=True)
            del Sigma, U

if __name__ == "__main__":
    main(*[int(a) for a in sys.argv[1:4]])
