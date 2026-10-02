"""R16: expand a grid certificate (from r16_grid.py) to dense vectors on F_2^m, so that
r16_verify.py / r16_exact.py can certify it.

usage: uv run --with numpy python scripts/r16_gridexpand.py in.npz out.npz
"""
import sys

import numpy as np


def main():
    z = np.load(sys.argv[1])
    sel = z["sel"]
    K = z["K"]
    prof = [int(t) for t in z["prof"]]
    m = sum(prof)
    shape = tuple(b + 1 for b in prof)
    t = len(prof)
    strides = [int(np.prod([shape[l] for l in range(j + 1, t)])) for j in range(t)]
    x = np.arange(1 << m)
    off = 0
    gi = np.zeros(1 << m, dtype=np.int64)
    for j, b in enumerate(prof):
        n = np.zeros(1 << m, dtype=np.int64)
        for i in range(off, off + b):
            n += (x >> i) & 1
        gi += n * strides[j]
        off += b
    # r16_grid dropped zero/duplicate rows before indexing, so re-derive the same filtering
    vecs = np.array([K[s][gi] for s in sel])
    print(f"m={m} profile {prof} terms {len(sel)} -> vectors of length {1 << m}", flush=True)
    np.savez(sys.argv[2], ids=np.array([[0, 0, 0]] * len(sel)), vecs=vecs)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
