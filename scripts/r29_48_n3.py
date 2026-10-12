"""Route 48: independent n = 3 check.  Search: t in span(a,b,c) iff the images of a,b,c in C^8/Ct have
rank 2 (and a,b,c independent); then exact pi-depth data of every span with own code.
usage: uv run --with numpy python scripts/r29_48_n3.py
"""
import collections, time
from r29_48_span import *


def search(allst, n):
    S = np.array([cplx(c) for c in allst]); S /= np.linalg.norm(S, axis=1)[:, None]
    w = np.exp(1j * np.pi / 4); t = np.array([w ** pc(x) for x in range(1 << n)]); t /= np.linalg.norm(t)
    P = S - np.outer(S @ t.conj(), t)  # components orthogonal to t
    nP = np.linalg.norm(P, axis=1); out = set()
    for a in range(len(S)):
        if nP[a] < 1e-9:
            continue
        e1 = P[a] / nP[a]
        U = P - np.outer(P @ e1.conj(), e1); nU = np.linalg.norm(U, axis=1); ok = nU > 1e-6
        U[ok] /= nU[ok][:, None]
        tot = nP ** 2
        o1 = np.abs(P @ e1.conj()) ** 2  # per c
        o2 = np.abs(U.conj() @ P.T) ** 2  # [b, c]
        hit = (np.abs(tot[None, :] - o1[None, :] - o2) < 1e-8) & ok[:, None]
        for b, c in zip(*np.nonzero(hit)):
            if a < b < c and np.linalg.matrix_rank(np.stack([S[a], S[b], S[c]]), tol=1e-6) == 3:
                out.add((a, b, int(c)))
    return sorted(out)


def main():
    n = 3; t0 = time.time()
    allst = gen_stab(n); Sn = np.array([cplx(c) for c in allst]); Sn /= np.linalg.norm(Sn, axis=1)[:, None]
    print("stabilizer states:", len(allst), "distinct:", len(set(allst)),
          "all pass is_stab:", all(is_stab(c) for c in allst), flush=True)
    trip = search(allst, n)
    exact = [tr for tr in trip if depth([allst[j] for j in tr], n) is not None]
    print("float triples:", len(trip), "exact decompositions:", len(exact), flush=True)
    spans = {}; summ = collections.Counter()
    for tr in exact:
        rep, rays = analyze([allst[j] for j in tr], n, allst, Sn)
        spans.setdefault(frozenset(rays), rep)
        dd = depth([allst[j] for j in tr], n)
        summ[(dd["d"], dd["ep"], dd["em"], dd["delta"])] += 1
    print("distinct spans:", len(spans))
    print("span invariants:", collections.Counter(
        (r["nrays"], tuple(r["exps_pi"]), r["emin"], tuple(r["dist"])) for r in spans.values()))
    print("decompositions (d, e+, e-, delta):", dict(summ), " time %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
