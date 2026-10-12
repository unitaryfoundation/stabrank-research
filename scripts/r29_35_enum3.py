"""Route 35: all rank-3 decompositions of T^3 (exhaustive over the 1080 stabilizer states), then the
exact pi-adic depth, rays and Smith exponents of every 3-dim span containing t_3.
usage: uv run --with numpy python scripts/r29_35_enum3.py
"""
import collections
from r29_35_lib import *


def rank3_triples(S, psi):
    """all index triples a<b<c with psi in span(S[a],S[b],S[c]) and the three independent (float)."""
    Sc = S.conj(); M = len(S); out = set()
    for a in range(M):
        u1 = S[a]; U2 = S - np.outer(S @ u1.conj(), u1); n2 = np.linalg.norm(U2, axis=1)
        ok = n2 > 1e-7; U2[ok] /= n2[ok][:, None]
        t = psi - (u1.conj() @ psi) * u1
        U3 = t[None, :] - (U2.conj() @ t)[:, None] * U2; n3 = np.linalg.norm(U3, axis=1)
        ok3 = n3 > 1e-7; U3[ok3] /= n3[ok3][:, None]
        ov1 = np.abs(Sc @ u1) ** 2; ov2 = np.abs(U2 @ Sc.T) ** 2; ov3 = np.abs(U3 @ Sc.T) ** 2
        resid = 1 - ov1[None, :] - ov2 - ov3; indep = (1 - ov1[None, :] - ov2) > 1e-6
        bb, cc = np.nonzero((resid < 1e-7) & indep & ok[:, None] & ok3[:, None])
        for b, c in zip(bb, cc):
            if a < b < c:
                out.add((a, b, c))
    return sorted(out)


def main():
    n = 3
    codes = all_stab(n)
    S = np.array([code_to_complex(s) for s in codes]); S /= np.linalg.norm(S, axis=1)[:, None]
    w = np.exp(1j * np.pi / 4)
    psi = np.array([w ** popcount(x) for x in range(8)]); psi /= np.linalg.norm(psi)
    trip = rank3_triples(S, psi)
    tp, tm = tpm(n)
    good = [tr for tr in trip if basis_depth([codes[j] for j in tr], tp, tm) is not None]
    print("float triples: %d, exactly verified decompositions: %d" % (len(trip), len(good)), flush=True)
    spans = {}
    for tr in good:
        rep, rays = span_report([codes[j] for j in tr], n)
        key = frozenset(tuple(r) for r in rays)
        spans.setdefault(key, (rep, tr))
    print("distinct spans:", len(spans))
    dist = collections.Counter()
    for key, (rep, tr) in spans.items():
        print(" span", tr, {k: rep[k] for k in ("nrays", "exps", "pres", "emin", "emin_pm", "nbases", "dist")})
    for tr in good:
        dist[basis_depth([codes[j] for j in tr], tp, tm)["d"]] += 1
    print("pi-depth distribution over the %d decompositions:" % len(good), dict(dist))


if __name__ == "__main__":
    main()
