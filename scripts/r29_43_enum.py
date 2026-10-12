"""Route 43: independent enumeration of ALL <= 3-term stabilizer decompositions of a symmetric
0/1 target on n <= 4 qubits (referee check of route 41's r29_41_rank3.py).

For s1 over S_n-orbit representatives: residuals of all states modulo span(s1, t) (orthogonal
projection, floating point); s2, s3 with proportional nonzero residuals (random-functional
key, sorted, neighbour test) and integer Gram det(s1,s2,s3) != 0 are re-solved exactly over
Q(i).  Zero residuals give 2-term decompositions.  Full list = closure under S_n.
Usage: uv run --with numpy python scripts/r29_43_enum.py N mod|layer J [OUTJSON]
"""
import sys, json
from itertools import permutations, combinations
import numpy as np
from r29_43_common import stab_bfs, key, solve_exact, depth


def target(n, kind, J):
    w = np.array([bin(x).count("1") for x in range(1 << n)])
    return ((w % 3 == J % 3) if kind == "mod" else (w == J)).astype(complex)


def main(n, kind, J):
    t = target(n, kind, J)
    S = stab_bfs(n)
    want = 1 << n
    for k in range(1, n + 1):
        want *= (1 << k) + 1
    assert len(S) == want, (len(S), want)
    assert np.all(np.isin(np.round(S, 9), [0, 1, -1, 1j, -1j]))
    idx = {key(r): i for i, r in enumerate(S)}
    # permuted states renormalised (first nonzero entry 1)
    tabs = []
    for p in permutations(range(n)):
        xs = np.array([sum(((x >> k) & 1) << p[k] for k in range(n)) for x in range(1 << n)])
        P = np.zeros_like(S); P[:, xs] = S
        P = P / P[np.arange(len(P)), np.argmax(np.abs(P) > 0.5, axis=1)][:, None]
        tabs.append(np.array([idx[key(r)] for r in P]))
    orb = np.stack(tabs)                     # orb[g, a] = image of state a under g
    reps, seen = [], np.zeros(len(S), bool)
    for a in range(len(S)):
        if not seen[a]:
            reps.append(a); seen[orb[:, a]] = True
    print(f"n={n} {kind} {J}: {len(S)} states (BFS), {len(reps)} S_n-orbit reps", flush=True)
    rng = np.random.default_rng(43)
    u = rng.normal(size=1 << n) + 1j * rng.normal(size=1 << n)
    w = rng.normal(size=1 << n) + 1j * rng.normal(size=1 << n)
    found2, found3 = set(), set()
    for a in reps:
        Q, _ = np.linalg.qr(np.stack([S[a], t], axis=1))
        R = S - (S @ Q.conj()) @ Q.T
        nrm = np.linalg.norm(R, axis=1)
        zero = nrm < 1e-8
        for b in np.nonzero(zero)[0]:
            if b != a and solve_exact([S[a], S[b]], t) is not None:
                found2.add(tuple(sorted((a, int(b)))))
        live = np.nonzero(~zero)[0]
        al = R[live] @ u
        assert np.min(np.abs(al)) > 1e-9
        Rn = R[live] / al[:, None]
        kk = Rn @ w
        order = np.argsort(kk.real, kind="stable")
        close = np.abs(np.diff(kk[order])) < 1e-7
        groups, prev = [], -2
        for p in np.nonzero(close)[0]:
            if p == prev + 1:
                groups[-1].append(order[p + 1])
            else:
                groups.append([order[p], order[p + 1]])
            prev = p
        for g in groups:
            for i, j in combinations(g, 2):
                if np.linalg.norm(Rn[i] - Rn[j]) > 1e-7:
                    continue
                b, c = int(live[i]), int(live[j])
                C = np.stack([S[a], S[b], S[c]], axis=1)
                if abs(np.linalg.det(C.conj().T @ C)) < 0.5:
                    continue
                if solve_exact([S[a], S[b], S[c]], t) is not None:
                    found3.add(tuple(sorted((a, b, c))))
    return S, orb, t, reps, found2, found3


def code(v):
    tab = {(0, 0): 0, (1, 0): 1, (0, 1): 2, (-1, 0): 3, (0, -1): 4}
    return [tab[(int(round(z.real)), int(round(z.imag)))] for z in v]


if __name__ == "__main__":
    n, kind, J = int(sys.argv[1]), sys.argv[2], int(sys.argv[3])
    S, orb, t, reps, f2, f3 = main(n, kind, J)
    out = {"n": n, "target": f"{kind} {J}"}
    for r, found in ((2, f2), (3, f3)):
        full = set()
        for D in found:
            for g in range(len(orb)):
                full.add(tuple(sorted(int(orb[g, i]) for i in D)))
        lst = []
        for D in sorted(full):
            c = solve_exact([S[i] for i in D], t)
            assert c is not None
            if any(z == (0, 0) for z in c):
                continue                      # contains a shorter decomposition
            lst.append({"states": [code(S[i]) for i in D],
                        "coeffs": [f"{z[0]}+{z[1]}i" for z in c], "depth": depth(c)})
        # orbit-weighted count: each decomposition has r choices of s1
        osz = {a: len(set(orb[:, a].tolist())) for a in reps}
        inc = sum(osz[a] * sum(1 for D in found if a in D) for a in reps)
        prof = {}
        for D in lst:
            prof[D["depth"]] = prof.get(D["depth"], 0) + 1
        print(f"rank-{r}: {len(lst)} decompositions (orbit-weighted count {inc}/{r} = {inc / r}); "
              f"depth counts {dict(sorted(prof.items()))}", flush=True)
        out[f"rank{r}"] = lst
    if len(sys.argv) > 4:
        json.dump(out, open(sys.argv[4], "w"))
        print("wrote", sys.argv[4])
