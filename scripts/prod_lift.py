"""Lifting filter.  A rank-3 decomposition of g_{k1} tensor g_{k2} restricts, on
the coordinate subspace that maps it to g_2 tensor g_2, to a rank-<=3
decomposition of g_2 tensor g_2; since chi(g_2 tensor g_2) = 3 exactly, all three
terms survive and each restricts to a stabilizer state occurring in SOME rank-3
decomposition of g_2 tensor g_2.  So we may filter the whole stabilizer set of
n = k1+k2 qubits in one streaming pass, keeping only states whose restriction is
proportional to one of those (few) 4-qubit states.

usage: prod_lift.py k1 k2 r3_22.npz out.npz
"""
import sys
import time

import numpy as np

import prod_common as pc
import dtop_common as dc


def keep_indices(k1, k2):
    """Indices of F_2^{k1+k2} with the last coordinate of each block zero,
    together with the induced index in the (k1-1)+(k2-1) cube."""
    """Set coordinates 2..k-1 of each block to zero, so g_{k1} x g_{k2} -> g_2 x g_2."""
    n = k1 + k2
    idx, tgt = [], []
    for z in range(1 << n):
        u = z >> k2
        v = z & ((1 << k2) - 1)
        if u >= 4 or v >= 4:
            continue
        idx.append(z)
        tgt.append((u << 2) | v)
    o = np.argsort(np.array(tgt))
    return np.array(idx)[o]


def main():
    k1, k2, npz, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
    n = k1 + k2
    used = np.load(npz)["used"]
    V4 = pc.load_all(4)
    H4 = set(int(x) for x in dc.ray_hash(V4[used]))
    print(f"{len(used)} 4-qubit states occur in rank-3 decompositions; "
          f"{len(H4)} distinct rays", flush=True)
    ki = keep_indices(k1, k2)
    assert len(ki) == 16, len(ki)
    # sanity: the target restricts to g_2 x g_2
    psi = pc.target(k1, k2)
    assert np.allclose(psi[ki] / np.linalg.norm(psi[ki]), pc.target(2, 2)), "restriction wrong"
    keep_ids, keep_vecs = [], []
    t0 = time.time()
    tot = 0
    for V, ids in dc.iter_stab_chunks(n):
        tot += V.shape[0]
        h = dc.ray_hash(V[:, ki])
        sel = np.array([int(x) in H4 for x in h])
        if sel.any():
            keep_ids.append(ids[sel])
            keep_vecs.append(V[sel])
        if tot % (1 << 24) < (1 << 17):
            print(f"  {tot} scanned, {sum(len(x) for x in keep_ids)} kept "
                  f"[{time.time()-t0:.0f}s]", flush=True)
    ids = np.concatenate(keep_ids) if keep_ids else np.array([], dtype=np.int64)
    Vk = np.concatenate(keep_vecs) if keep_vecs else np.zeros((0, 1 << n))
    print(f"scanned {tot}, kept {len(ids)} [{time.time()-t0:.0f}s]", flush=True)
    np.savez(out, ids=ids, V=Vk)


if __name__ == "__main__":
    main()
