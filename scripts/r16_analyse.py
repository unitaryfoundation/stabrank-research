"""R16: describe the terms of a certificate produced by r16_span*.py.

usage: uv run --with numpy python scripts/r16_analyse.py m file.npz
"""
import collections
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from r16_common import Dict2, weights
from r16_symstab import sym_states


def main():
    m = int(sys.argv[1])
    z = np.load(sys.argv[2], allow_pickle=True)
    ids = [tuple(int(t) for t in a) for a in z["ids"]]
    D = Dict2(m)
    desc = {b: sym_states(b)[1] if b > 0 else ["-"] for b in range(m + 1)}
    w = weights(m)
    hist = collections.Counter()
    print(f"m={m}  terms={len(ids)}", flush=True)
    for (b1, ki, bi) in sorted(ids):
        b2 = m - b1
        B = int(D.subsets[b1][bi])
        _, i1, i2, e, p = D.kdesc[b1][ki]
        v = D.atom(b1, ki, bi)
        supp = np.abs(v) > 1e-9
        wh = [int((supp & (w == k)).sum()) for k in range(m + 1)]
        f = desc[b1][i1] if b1 > 0 else "-"
        g = desc[b2][i2] if b2 > 0 else "-"
        hist[(b1, e, p)] += 1
        print(f"  b1={b1:2d} B={bin(B)[2:].zfill(m)} f=[{f}] g=[{g}] cross={e} par={p} "
              f"|supp|={int(supp.sum()):4d} wh={wh}", flush=True)
    print("profile (b1, cross, parity) -> count:", flush=True)
    for k in sorted(hist):
        print(f"   {k}: {hist[k]}", flush=True)
    print("block sizes used:", sorted(collections.Counter(b for b, _, _ in ids).items()), flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
