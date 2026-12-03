"""Close the norm interval (1, 3/2) for L_5: the remaining candidate is 11/8 from (1, 7/4) pairs of L_4.

L_4 norm 7/4 needs L_3 pairs with norm sum 7/2 and equal keys mod phi L_3: (1, 5/2), (3/2, 2) and swaps.
"""
import sys
import numpy as np

sys.path.insert(0, "attacks/auto-S45660-bwx-exponent-floor")  # run from the repository root
sys.path.insert(0, "attacks/auto-S45660-second-shell")
from bw_short import shell  # noqa: E402
from bw_shells import keys  # noqa: E402


def stream_pairs(Sa, Sb, n_out, sink):
    Ga, Ka = Sa
    Gb, Kb = Sb
    order = np.argsort(Kb)
    Kbs = Kb[order]
    buf, nbuf, total = [], 0, 0
    for idx, (g, k) in enumerate(zip(Ga, Ka)):
        lo, hi = np.searchsorted(Kbs, k), np.searchsorted(Kbs, k, side="right")
        if hi > lo:
            W = Gb[order[lo:hi]]
            buf.append(np.hstack([np.tile(g, (len(W), 1)), W]))
            nbuf += len(W)
        if buf and (nbuf > 200000 or idx == len(Ga) - 1):
            P = np.vstack(buf)
            total += len(P)
            sink(P)
            buf, nbuf = [], 0
    return total


def main():
    G3 = shell(3, 2.5)
    N3 = np.round((np.abs(G3) ** 2).sum(1) / 8, 6)
    print("L_3 shells:", {v: int(np.sum(N3 == v)) for v in sorted(set(N3))}, flush=True)
    K3 = keys(G3, 3)
    S = {v: (G3[N3 == v], K3[N3 == v]) for v in (0.0, 1.0, 1.5, 2.0, 2.5)}
    phi = 1 + 1j
    K4_1 = set()
    stream_pairs(S[1.0], S[1.0], 4, lambda P: K4_1.update(keys(P, 4)))
    Z = np.zeros_like(S[1.0][0])
    K4_1.update(keys(np.hstack([Z, phi * S[1.0][0]]), 4))
    K4_1.update(keys(np.hstack([phi * S[1.0][0], Z]), 4))
    print("L_4 shell-1 keys:", len(K4_1), flush=True)
    hits = set()
    total = 0
    for a, b in ((1.0, 2.5), (2.5, 1.0), (1.5, 2.0), (2.0, 1.5)):
        t = stream_pairs(S[a], S[b], 4, lambda P: hits.update(set(keys(P, 4)) & K4_1))
        total += t
        print(f"  pairs {a},{b}: {t}", flush=True)
    print("L_4 shell 7/4:", total, flush=True)
    print("L_5 norm 11/8 possible:", bool(hits), flush=True)


if __name__ == "__main__":
    main()
