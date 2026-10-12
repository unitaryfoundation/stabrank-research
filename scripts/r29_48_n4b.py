"""Route 48: more rank-4 spans of T^4 by one-kill lifts through Pi_{eps Q} for a Pauli Q = X^a Z^b
(own code; the projected target's rank-3 decompositions inside the eps-eigenstate family are found by
the quotient-by-target search of r29_48_n3), closed under the symmetry group, exact invariants.
usage (watchdog): scripts/r29_48_n4b.py XMASK ZMASK EPS
"""
import sys, collections, time
from r29_48_span import *
from r29_48_n4 import gens, ccode, fkey, n, NN, w


def triples(S, t):
    t = t / np.linalg.norm(t)
    P = S - np.outer(S @ t.conj(), t); nP = np.linalg.norm(P, axis=1); out = set()
    for a in range(len(S)):
        if nP[a] < 1e-9:
            continue
        e1 = P[a] / nP[a]
        U = P - np.outer(P @ e1.conj(), e1); nU = np.linalg.norm(U, axis=1); ok = nU > 1e-6
        U[ok] /= nU[ok][:, None]
        o1 = np.abs(P @ e1.conj()) ** 2; o2 = np.abs(U.conj() @ P.T) ** 2
        hit = (np.abs(nP[None, :] ** 2 - o1[None, :] - o2) < 1e-8) & ok[:, None]
        for b, c in zip(*np.nonzero(hit)):
            if a < b < c and np.linalg.matrix_rank(np.stack([S[a], S[b], S[c]]), tol=1e-6) == 3:
                out.add((a, int(b), int(c)))
    return sorted(out)


def main(xm, zm, eps):
    t0 = time.time()
    allst = gen_stab(n); D = {c: j for j, c in enumerate(allst)}
    Sraw = np.array([cplx(c) for c in allst]); Sn = Sraw / np.linalg.norm(Sraw, axis=1)[:, None]
    sign = np.array([(-1) ** pc(x & zm) for x in range(NN)])
    Qv = lambda v: (sign * v)[np.arange(NN) ^ xm]  # (Q v)(x) = (-1)^{z.(x^xm)} v(x^xm)  (X then Z)
    t4 = np.array([w ** pc(x) for x in range(NN)])
    E = [j for j in range(len(allst)) if np.allclose(Qv(Sraw[j]), eps * Sraw[j])]
    A = 0.5 * (t4 + eps * Qv(t4))
    fib = collections.defaultdict(list)
    for i in range(len(allst)):
        p = 0.5 * (Sraw[i] + eps * Qv(Sraw[i])); key = fkey(p)
        if key is not None and key in D:
            fib[D[key]].append((i, p[np.flatnonzero(np.abs(p) > 1e-7)[0]]))
    SE = Sraw[E]
    tr = triples(SE / np.linalg.norm(SE, axis=1)[:, None], A)
    print("Q x=%d z=%d eps=%+d: family %d, rank-3 decompositions of the projection %d (%.0fs)"
          % (xm, zm, eps, len(E), len(tr), time.time() - t0), flush=True)
    spans = set()
    for t_ in tr:
        js = [E[k] for k in t_]
        c = np.linalg.lstsq(np.stack([Sraw[j] for j in js], 1), A, rcond=None)[0]
        if np.any(np.abs(c) < 1e-7):
            continue
        F = [fib[j] for j in js]
        for (i0, m0) in F[0]:
            for (i1, m1) in F[1]:
                base = t4 - c[0] / m0 * Sraw[i0] - c[1] / m1 * Sraw[i1]
                for (i2, m2) in F[2]:
                    key = fkey(base - c[2] / m2 * Sraw[i2])
                    if key is not None and key in D:
                        dec = [allst[i0], allst[i1], allst[i2], key]
                        if depth(dec, n) is not None:
                            spans.add(frozenset(ccode(r) for r in rays_of(dec, allst, Sn)))
    print("distinct lifted spans:", len(spans), " (%.0fs)" % (time.time() - t0), flush=True)
    return spans, allst, Sn


def orbits_report(spans, allst, Sn):
    G = gens(); orbits = []; seen = set()
    for sp in sorted(spans, key=sorted):
        if sp in seen:
            continue
        orb = {sp}; fr = [sp]
        while fr:
            x = fr.pop()
            for g in G:
                y = frozenset(g(r) for r in x)
                if y not in orb:
                    orb.add(y); fr.append(y)
        seen |= orb; orbits.append(orb)
    print("orbits:", sorted(len(o) for o in orbits), " spans:", len(seen), flush=True)
    tot = collections.Counter(); em = collections.Counter()
    for orb in sorted(orbits, key=len):
        rows = collections.Counter(); dd = collections.Counter()
        for sp in orb:
            rl = sorted(sp)
            basis = next(list(B) for B in itertools.combinations(rl, 4) if depth(list(B), n) is not None)
            rep, rays = analyze(basis, n, allst, Sn)
            assert frozenset(ccode(r) for r in rays) == sp
            rows[(rep["nrays"], tuple(rep["exps_pi"]), rep["emin"])] += 1; em[rep["emin"]] += 1
            for B in itertools.combinations(rl, 4):
                r = depth(list(B), n)
                if r is not None:
                    dd[(r["d"], r["ep"], r["em"], r["delta"])] += 1; tot[r["d"]] += 1
        print("orbit size %d: (nrays, pi-exps, emin) %s; bases (d,e+,e-,delta) %s" % (len(orb), dict(rows), dict(dd)),
              flush=True)
    print("decompositions:", sum(tot.values()), dict(tot), " e_min over spans:", dict(em), flush=True)


if __name__ == "__main__":
    sp, allst, Sn = main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
    orbits_report(sp, allst, Sn)
