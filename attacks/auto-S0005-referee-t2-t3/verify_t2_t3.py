"""Independent check of S0005: chi(T^2)=2, chi(T^3)=3, and the optimal-decomposition counts.

Stabilizer states: closure of |0^n> under H_j, S_j, CZ_jk (rays, up to global phase).
A decomposition of rank r is a set of r linearly independent stabilizer rays whose span contains T^n.
Orbits: per-qubit C = X S^dagger, qubit permutations, and the antiunitary A = X^(x)n K.
"""
import itertools, sys
import numpy as np

TOL = 1e-9
w = np.exp(1j * np.pi / 4)
I2, X = np.eye(2), np.array([[0, 1], [1, 0]], complex)
H = np.array([[1, 1], [1, -1]], complex) / np.sqrt(2)
S = np.diag([1, 1j])

def op(g, j, n):
    m = np.array([[1]], complex)
    for k in range(n):
        m = np.kron(m, g if k == j else I2)
    return m

def key(v):
    k = np.flatnonzero(np.abs(v) > TOL)[0]
    v = v * np.conj(v[k]) / abs(v[k]) / np.linalg.norm(v)
    return tuple(np.round(np.concatenate([v.real, v.imag]), 6))

def stab_states(n):
    d = 2 ** n
    gens = [op(H, j, n) for j in range(n)] + [op(S, j, n) for j in range(n)]
    for j, k in itertools.combinations(range(n), 2):
        gens.append(np.diag([(-1) ** (((x >> (n-1-j)) & 1) * ((x >> (n-1-k)) & 1)) for x in range(d)]).astype(complex))
    v0 = np.zeros(d, complex); v0[0] = 1
    seen, todo = {key(v0): v0}, [v0]
    while todo:
        v = todo.pop()
        for g in gens:
            u = g @ v; kk = key(u)
            if kk not in seen:
                seen[kk] = u / np.linalg.norm(u); todo.append(seen[kk])
    return np.array(list(seen.values())), {kk: i for i, kk in enumerate(seen)}

def in_span(M, t):
    c, *_ = np.linalg.lstsq(M, t, rcond=None)
    return np.linalg.norm(M @ c - t) < 1e-7

def run(n):
    St, idx = stab_states(n)
    t1 = np.array([1, w]) / np.sqrt(2)
    t = t1
    for _ in range(n - 1):
        t = np.kron(t, t1)
    N = len(St)
    print(f"n={n}: {N} stabilizer states")
    r1 = [i for i in range(N) if in_span(St[i][:, None], t)]
    r2 = [p for p in itertools.combinations(range(N), 2) if in_span(St[list(p)].T, t)]
    print(f"  rank-1 decompositions: {len(r1)}; rank-2 decompositions: {len(r2)}")
    r3 = set()
    if not r1 and not r2:
        for a, b in itertools.combinations(range(N), 2):
            Q, _ = np.linalg.qr(np.stack([St[a], St[b], t], 1))
            Qab, _ = np.linalg.qr(np.stack([St[a], St[b]], 1))
            res3 = np.linalg.norm(St - (St @ Q.conj()) @ Q.T, axis=1)
            res2 = np.linalg.norm(St - (St @ Qab.conj()) @ Qab.T, axis=1)
            for c in np.flatnonzero((res3 < 1e-7) & (res2 > 1e-4)):
                r3.add(frozenset((a, b, int(c))))
        print(f"  rank-3 decompositions: {len(r3)}")
    decs = [frozenset([i]) for i in r1] + [frozenset(p) for p in r2] + list(r3)
    if r2 and n == 2:
        for p in r2:
            print("  terms:", [np.round(St[i] / St[i][np.flatnonzero(abs(St[i]) > TOL)[0]], 4).tolist() for i in p])
    C = X @ S.conj().T
    U = [op(C, j, n) for j in range(n)]
    for perm in itertools.permutations(range(n)):
        U.append(np.array([[1.0 if y == sum(((x >> (n-1-perm[k])) & 1) << (n-1-k) for k in range(n)) else 0.0
                             for x in range(2 ** n)] for y in range(2 ** n)], complex))
    Xn = op(X, 0, 1)
    for _ in range(n - 1):
        Xn = np.kron(Xn, X)
    maps_u = [np.array([idx[key(g @ s)] for s in St]) for g in U]
    map_a = np.array([idx[key(Xn @ s.conj())] for s in St])
    print("  C fixes T^n:", all(abs(abs(np.vdot(t, g @ t)) - 1) < 1e-9 for g in U),
          "| X^n K fixes T^n:", abs(abs(np.vdot(t, Xn @ t.conj())) - 1) < 1e-9,
          "| K fixes T^n:", abs(abs(np.vdot(t, t.conj())) - 1) < 1e-9)
    for name, maps in (("unitary <C_i, S_n>", maps_u), ("with X^n K", maps_u + [map_a])):
        left, sizes = set(decs), []
        while left:
            orb, todo = set(), [left.pop()]
            while todo:
                dd = todo.pop()
                if dd in orb: continue
                orb.add(dd); todo += [frozenset(m[list(dd)]) for m in maps]
            assert orb <= set(decs); left -= orb; sizes.append(len(orb))
        print(f"  orbits under {name}: sizes {sorted(sizes)}")

if __name__ == "__main__":
    for n in (2, 3):
        run(n); sys.stdout.flush()
