"""Which squared norms below 3/2 occur in L_4 and L_5?

b = (u, w)/sqrt2 lies in L_n iff u, w in L_{n-1} and u = w mod phi L_{n-1}.
Coset key mod phi L_m: coefficients c_T = mu_g(T)/phi^|T| in the monomial basis, key bit = (Re+Im) c_T mod 2.
"""
import sys
import numpy as np

sys.path.insert(0, "attacks/auto-S45660-bwx-exponent-floor")  # run from the repository root
from bw_short import shell  # noqa: E402


def moebius(G, n):
    re = np.rint(G.real).astype(np.int64)
    im = np.rint(G.imag).astype(np.int64)
    for i in range(n):
        bit = 1 << (n - 1 - i)
        for x in range(2 ** n):
            if x & bit:
                re[:, x] -= re[:, x ^ bit]
                im[:, x] -= im[:, x ^ bit]
    return re, im


def keys(G, n):
    re, im = moebius(G, n)
    out = np.zeros(len(G), dtype=np.int64)
    for x in range(2 ** n):
        a, b = re[:, x].copy(), im[:, x].copy()
        for _ in range(bin(x).count("1")):
            assert np.all((a + b) % 2 == 0)
            a, b = (a + b) // 2, (b - a) // 2
        out |= ((a + b) % 2) << x
    return out


def main():
    G3 = shell(3, 2.0)
    N3 = np.round((np.abs(G3) ** 2).sum(1) / 8, 6)
    K3 = keys(G3, 3)
    S = {v: (G3[N3 == v], K3[N3 == v]) for v in (0.0, 1.0, 1.5, 2.0)}
    # L_4 norm 5/4: pairs (1, 3/2) with equal keys
    k1, k15 = set(S[1.0][1]), set(S[1.5][1])
    print("L_4 norm 1.25 possible:", bool(k1 & k15), flush=True)
    # build L_4 shells 1 and 1.5 as (u, w) pairs with equal keys
    def pairs(a, b):
        Ga, Ka = S[a]
        Gb, Kb = S[b]
        out = []
        order = np.argsort(Kb)
        Kbs = Kb[order]
        for g, k in zip(Ga, Ka):
            lo, hi = np.searchsorted(Kbs, k), np.searchsorted(Kbs, k, side="right")
            W = Gb[order[lo:hi]]
            if len(W):
                out.append(np.hstack([np.tile(g, (len(W), 1)), W]))
        return np.vstack(out) if out else np.zeros((0, 16), complex)
    phi = 1 + 1j
    G4_1 = np.vstack([pairs(1.0, 1.0),
                      np.hstack([np.zeros_like(S[1.0][0]), phi * S[1.0][0]]),
                      np.hstack([phi * S[1.0][0], np.zeros_like(S[1.0][0])])])
    print("L_4 shell 1:", len(G4_1), flush=True)
    K4_1 = set(keys(G4_1, 4))
    found = set()
    count = 0
    for a, b in ((1.5, 1.5), (1.0, 2.0), (2.0, 1.0)):
        Ga, Ka = S[a]
        Gb, Kb = S[b]
        order = np.argsort(Kb)
        Kbs = Kb[order]
        buf, nbuf = [], 0
        for idx, (g, k) in enumerate(zip(Ga, Ka)):
            lo, hi = np.searchsorted(Kbs, k), np.searchsorted(Kbs, k, side="right")
            W = Gb[order[lo:hi]]
            if len(W):
                buf.append(np.hstack([np.tile(g, (len(W), 1)), W]))
                nbuf += len(W)
            if nbuf > 200000 or idx == len(Ga) - 1:
                if buf:
                    P = np.vstack(buf)
                    count += len(P)
                    found |= set(keys(P, 4)) & K4_1
                buf, nbuf = [], 0
        print(f"  pairs {a},{b}: total so far {count}; keys meeting shell 1: {len(found)}", flush=True)
    for side in (0, 1):
        Z = np.zeros_like(S[1.5][0])
        P = np.hstack([Z, phi * S[1.5][0]]) if side else np.hstack([phi * S[1.5][0], Z])
        count += len(P)
        found |= set(keys(P, 4)) & K4_1
    print("L_4 shell 1.5:", count, flush=True)
    print("L_5 norm 1.25 possible:", bool(found), flush=True)


if __name__ == "__main__":
    main()
