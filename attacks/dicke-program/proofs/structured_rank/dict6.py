"""Six-qubit dictionary (315,057,600 states) as a sorted double-hash table, and the timing
of the rank-3 enumerator on six qubits, the unit cost C_3(6) of the item recursion.

A six-qubit stabilizer vector normalized by its first nonzero entry has 64 entries in
{0, 1, i, -1, -i}; the 3-bit code of each entry packs into three uint64 words. Memory on
the pod is capped (64 GB cgroup, 12 GB for this project), so the table keeps two
independent 64-bit hashes of the three words (sorted by the first, 5 GB; about 10 GB
peak during the sort) instead of the words themselves: a lookup is a hit when both
hashes match. This is a probabilistic test (two distinct code rows colliding on both
hashes has probability about 2^-128 per pair), adequate for the timing measurement it
serves and for nothing else; the exact exclusions of this project use the five-qubit
exact dictionary or the direct stabilizer test.

`build` constructs the table from the streaming generator of orbits.py and checks the
count; `time-rank3 NAME k` builds the table, takes the item (Q, eps) number k of the
target NAME (a six-qubit g3b target), and times g3b.enumerate_rank3_all on
v = Pi^eps_Q phi, the sub-task whose cost dominates one rank-4 item on six qubits.
"""
import sys, os, time, json
import numpy as np
import sr
import orbits
from stabdict import TOL

MIX = (np.uint64(0x9E3779B97F4A7C15), np.uint64(0xC2B2AE3D27D4EB4F), np.uint64(0x165667B19E3779F9))
MIX2 = (np.uint64(0xD6E8FEB86659FD93), np.uint64(0xA0761D6478BD642F), np.uint64(0xE7037ED1A0B428DB))


def pack3(codes):
    """codes (K, 64) int in 0..4 -> three uint64 words."""
    K, N = codes.shape
    assert N == 64
    w = [np.zeros(K, dtype=np.uint64) for _ in range(3)]
    for j in range(N):
        col = codes[:, j].astype(np.uint64)
        w[j // 22] |= col << np.uint64(3 * (j % 22))
    return w


def hash3(w0, w1, w2):
    return (w0 * MIX[0] + w1 * MIX[1] + w2 * MIX[2]) ^ (w0 >> np.uint64(5)) ^ (w2 << np.uint64(3))


def hash3b(w0, w1, w2):
    x = (w0 ^ (w1 >> np.uint64(13))) * MIX2[0] + (w1 ^ (w2 << np.uint64(7))) * MIX2[1] + w2 * MIX2[2]
    return x ^ (x >> np.uint64(29))


class StabDict6:
    def __init__(self, verbose=True):
        self.n = 6
        t0 = time.time()
        hs, hs2 = [], []
        total = 0
        for codes in orbits.stab_codes(6, chunk_rows=1 << 21):
            w = pack3(codes.astype(np.int64))
            hs.append(hash3(*w))
            hs2.append(hash3b(*w))
            total += len(codes)
            if verbose and total % (1 << 25) < len(codes):
                print(f"  dict6: {total:,} states, {time.time() - t0:.0f}s", flush=True)
        h = np.concatenate(hs); del hs
        h2 = np.concatenate(hs2); del hs2
        order = np.argsort(h, kind="stable")
        self.h = h[order]
        self.h2 = h2[order]
        del order, h, h2
        self.size = total
        assert total == sr.N_stab(6), total
        if verbose:
            print(f"dict6: {total:,} states, {len(np.unique(self.h)):,} distinct first hashes, "
                  f"{time.time() - t0:.0f}s", flush=True)

    def normalize_codes(self, V):
        K, N = V.shape
        mod = np.abs(V)
        nz = mod > TOL
        zero = ~nz.any(axis=1)
        first = np.argmax(nz, axis=1)
        piv = V[np.arange(K), first]
        piv = np.where(zero, 1.0, piv)
        W = V / piv[:, None]
        ang = np.angle(W)
        q = np.rint(ang / (np.pi / 2)).astype(np.int64) % 4
        pred = (1j) ** q
        ok = np.all((~nz) | (np.abs(W - pred) < 1e-7), axis=1)
        codes = np.where(nz, 1 + q, 0)
        return codes, ok, zero

    def is_stab_or_zero(self, V):
        codes, ok, zero = self.normalize_codes(V)
        w = pack3(codes)
        h = hash3(*w)
        h2 = hash3b(*w)
        idx = np.searchsorted(self.h, h)
        idx = np.minimum(idx, len(self.h) - 1)
        found = np.zeros(len(h), dtype=bool)
        for off in range(4):
            j = np.minimum(idx + off, len(self.h) - 1)
            found |= (self.h[j] == h) & (self.h2[j] == h2)
        return zero | (ok & found)

    def is_stab(self, V):
        codes, ok, zero = self.normalize_codes(V)
        return self.is_stab_or_zero(V) & ~zero


def cmd_time_rank3(name, k):
    import g3b
    from rank3 import Rank3
    phi, n = g3b.target(name)
    assert n == 6
    D = StabDict6()
    g3b._DICTS[6] = D
    R = Rank3(6, D)
    # agreement with the direct test on random vectors
    rng = np.random.default_rng(1)
    agree = 0
    for _ in range(200):
        v = np.zeros(64, dtype=complex)
        pts = rng.choice(64, size=int(rng.integers(1, 9)), replace=False)
        v[pts] = sr.ROOTS[rng.integers(0, 4, size=len(pts))]
        agree += int(bool(D.is_stab(v[None, :])[0]) == sr.is_stabilizer_vector(v))
    print(f"dictionary vs direct stabilizer test on 200 random phased indicators: {agree} agree")
    a, b, eps = g3b.items(n)[k]
    cls, v = g3b.precheck_item(R, phi, a, b, eps)
    print(f"{name} item {k}: Q=({a:06b},{b:06b}) eps={eps}, class {cls}, |supp v| = {g3b.support_size(v)}")
    t0 = time.time()
    lk0 = R.stats["lookups"]
    decs = g3b.enumerate_rank3_all(R, v) if cls in (2, 3) else {}
    dt = time.time() - t0
    print(f"enumerate_rank3_all on six qubits: {len(decs)} independent three-term decompositions, {dt:.1f}s, "
          f"{R.stats['lookups'] - lk0:,} dictionary lookups")
    rec = {"target": name, "item": k, "Q": [a, b, eps], "v_class": cls, "triples": len(decs), "seconds": round(dt, 1),
           "lookups": R.stats["lookups"] - lk0}
    os.makedirs(sr.RESULTS, exist_ok=True)
    with open(os.path.join(sr.RESULTS, f"time_rank3_6q_{name}_{k}.json"), "w") as f:
        json.dump(rec, f)
    return rec


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "build":
        StabDict6()
    elif cmd == "time-rank3":
        cmd_time_rank3(sys.argv[2], int(sys.argv[3]))
