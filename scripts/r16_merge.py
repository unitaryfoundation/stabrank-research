"""R16: merge several certificates (npz with 'ids' and 'vecs') into one, dedup by ray,
drop linear dependencies, and report the size.

usage: uv run --with numpy python scripts/r16_merge.py out.npz in1.npz in2.npz ...
"""
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from r16_symstab import ray_key


def main():
    out = sys.argv[1]
    ids, vecs, seen = [], [], set()
    for f in sys.argv[2:]:
        z = np.load(f, allow_pickle=True)
        for a, v in zip(z["ids"], z["vecs"]):
            k = ray_key(np.asarray(v, dtype=np.complex128))
            if k in seen:
                continue
            seen.add(k)
            ids.append(tuple(int(t) for t in a))
            vecs.append(np.asarray(v, dtype=np.complex128))
    A = np.array(vecs)
    An = A / np.linalg.norm(A, axis=1)[:, None]
    # greedily keep an independent subset
    keep = []
    Q = np.zeros((0, A.shape[1]), dtype=np.complex128)
    for i in range(len(An)):
        r = An[i] - (Q.T @ (Q.conj() @ An[i])) if len(Q) else An[i]
        n = np.linalg.norm(r)
        if n > 1e-8:
            keep.append(i)
            Q = np.concatenate([Q, (r / n)[None, :]])
    print(f"merged {len(sys.argv)-2} files: {len(A)} distinct rays, {len(keep)} independent",
          flush=True)
    np.savez(out, ids=np.array([ids[i] for i in keep], dtype=np.int64),
             vecs=np.array([vecs[i] for i in keep]))
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
