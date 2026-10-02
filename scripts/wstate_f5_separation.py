"""F5 check: minimum number k(n) of stabilizer functions on F_2^n whose joint values separate E = {e_i} from its
complement (i.e. 1_E is a function of (s_1(x), ..., s_k(x))).

(a) Verify the brief's construction with 2 ceil(log2 n) coordinate-subspace indicators for n = 3..9.
(b) Exact k(n) for n = 3, 4, 5 by brute force over all stabilizer functions: a stabilizer function
    s = 1_A i^alpha (-1)^Q induces the partition {A^c} u {alpha = a, Q = b}; separation depends only on partitions,
    so enumerate distinct partitions (label vectors), reduce the first by coordinate permutations, and test all
    pairs / triples vectorised with 5-ary joint labels.
Run: uv run --with numpy python -u scripts/wstate_f5_separation.py
"""
import sys, time, itertools, math
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from wstate_common import affine_subspaces, PhaseSpace, gf2_rank


def E_mask(n):
    e = np.zeros(1 << n, dtype=bool)
    for i in range(n):
        e[1 << i] = True
    return e


def construction_check(n):
    L = math.ceil(math.log2(n))
    D = 1 << n
    xs = np.arange(D)
    funcs = []
    for j in range(L):
        S = [i for i in range(n) if (i >> j) & 1]
        Sc = [i for i in range(n) if i not in S]
        for T in (S, Sc):
            mask = sum(1 << i for i in T)
            funcs.append(((xs & mask) == 0).astype(np.int64))   # [x_T = 0], uniform state on a coordinate subspace
    F = np.stack(funcs, axis=1)
    key = F @ (2 ** np.arange(F.shape[1]))
    E = E_mask(n)
    sep = len(set(key[E]) & set(key[~E])) == 0
    return 2 * L, len(funcs), sep


def all_partitions(n):
    """distinct partition label vectors (N, 2^n) int8 in 0..4 of all stabilizer functions on F_2^n."""
    D = 1 << n
    subs = affine_subspaces(n)
    seen = set()
    out = []
    for A in subs:
        d = A.d
        PS = PhaseSpace(A)
        Z = A.Z()
        # alpha in RM(1,d) mod const: 2^d choices; Q in RM(2,d) mod const: 2^{d + C(d,2)}
        alphas = ((np.arange(1 << d)[:, None] >> np.arange(d)[None, :]) & 1).astype(np.int64)  # coefficient vectors
        a_vals = (alphas @ Z.T.astype(np.int64)) % 2                                                # (2^d, 2^d)
        nq = PS.n2 - 1
        Qs = ((np.arange(1 << nq)[:, None] >> np.arange(nq)[None, :]) & 1).astype(np.int64)
        q_vals = (Qs @ PS.F2[:, 1:].T.astype(np.int64)) % 2                                          # (2^nq, 2^d)
        for a in a_vals:
            lab = np.zeros((q_vals.shape[0], D), dtype=np.int8)
            lab[:, A.pts] = (1 + 2 * a[None, :] + q_vals).astype(np.int8)
            for row in lab:
                # canonical relabelling of the 4 cells (partition only): relabel by first occurrence
                key = row.tobytes()
                if key in seen:
                    continue
                seen.add(key)
                out.append(row)
    P = np.array(out, dtype=np.int8)
    # reduce to distinct partitions (relabel cells by order of first occurrence)
    canon = {}
    for row in P:
        m = {}
        c = []
        for v in row:
            m.setdefault(int(v), len(m))
            c.append(m[int(v)])
        canon.setdefault(bytes(c), np.array(c, dtype=np.int8))
    return np.array(list(canon.values()), dtype=np.int8)


def relabel_rows(M):
    """canonical relabelling of each row's cell labels by order of first occurrence (vectorised)."""
    N, D = M.shape
    K = int(M.max()) + 1
    first = np.full((N, K), D, dtype=np.int64)
    for v in range(K):
        hit = (M == v)
        anyv = hit.any(axis=1)
        first[anyv, v] = np.argmax(hit[anyv], axis=1)
    order = np.argsort(first, axis=1, kind='stable')            # labels sorted by first occurrence
    rank = np.empty_like(order)
    np.put_along_axis(rank, order, np.arange(K)[None, :].repeat(N, 0), axis=1)
    return rank[np.arange(N)[:, None], M].astype(np.int8)


def row_keys(M):
    """two int64 keys (hi, lo) per row from base-5 digits."""
    D = M.shape[1]
    h = D // 2
    w = (5 ** np.arange(h)).astype(np.int64)
    return (M[:, :h].astype(np.int64) @ w), (M[:, h:h + h].astype(np.int64) @ w[:D - h])


def perm_reps(P, n):
    """representatives of rows of P under coordinate permutations of F_2^n (vectorised)."""
    D = 1 << n
    xs = np.arange(D)
    hi, lo = row_keys(P)
    best_hi, best_lo = hi.copy(), lo.copy()
    for p in itertools.permutations(range(n)):
        img = np.zeros(D, dtype=np.int64)
        for i in range(n):
            img |= ((xs >> i) & 1) << p[i]
        M = np.zeros_like(P)
        M[:, img] = P
        M = relabel_rows(M)
        h2, l2 = row_keys(M)
        better = (h2 < best_hi) | ((h2 == best_hi) & (l2 < best_lo))
        best_hi[better], best_lo[better] = h2[better], l2[better]
    own = (hi == best_hi) & (lo == best_lo)
    return P[own]


def separates(joint, E):
    """joint: (N, D) integer labels (< 62). True where the label sets on E and off E are disjoint."""
    on = np.zeros(joint.shape[0], dtype=np.int64)
    off = np.zeros(joint.shape[0], dtype=np.int64)
    Ei = np.nonzero(E)[0]
    Ni = np.nonzero(~E)[0]
    one = np.int64(1)
    for y in Ei:
        on |= one << joint[:, y]
    for y in Ni:
        off |= one << joint[:, y]
    return (on & off) == 0


def exact_min(n, kmax=3):
    t0 = time.time()
    D = 1 << n
    E = E_mask(n)
    P = all_partitions(n)
    print(f"n = {n}: {P.shape[0]} distinct stabilizer partitions of F_2^{n}   [{time.time()-t0:.1f}s]")
    # k = 1
    s1 = separates(P.astype(np.int64), E)
    if s1.any():
        print(f"  k(n) = 1: {int(s1.sum())} single stabilizer functions separate E; example labels {P[np.nonzero(s1)[0][0]].tolist()}")
        return 1
    print(f"  no single stabilizer function separates E   [{time.time()-t0:.1f}s]")
    reps = perm_reps(P, n)
    print(f"  {reps.shape[0]} representatives under S_{n}")
    P64 = P.astype(np.int64)
    found = None
    for r in reps:
        joint = 5 * r.astype(np.int64)[None, :] + P64
        ok = separates(joint, E)
        if ok.any():
            found = (r, P[np.nonzero(ok)[0][0]])
            break
    if found is not None:
        print(f"  k(n) = 2: example partitions\n    {found[0].tolist()}\n    {found[1].tolist()}   [{time.time()-t0:.1f}s]")
        return 2
    print(f"  no pair separates E   [{time.time()-t0:.1f}s]")
    if kmax >= 3:
        # triples: rep x all pairs is too big; use rep x P x P with pruning: for each (rep, second), the joint
        # fibres meeting E must be shrunk to inside E by the third; try all third for pairs whose joint labels leave
        # few E-fibres unresolved
        cnt = 0
        for r in reps:
            joint = 5 * r.astype(np.int64)[None, :] + P64
            # number of "bad" label collisions
            for idx in range(P64.shape[0]):
                j2 = joint[idx]
                bad = set(j2[E]) & set(j2[~E])
                if len(bad) > 1:
                    continue
                j3 = 5 * j2[None, :] + P64
                ok = separates(j3, E)
                if ok.any():
                    print(f"  k(n) = 3: example partitions\n    {r.tolist()}\n    {P[idx].tolist()}\n    {P[np.nonzero(ok)[0][0]].tolist()}   [{time.time()-t0:.1f}s]")
                    return 3
                cnt += 1
        print(f"  no triple with <=1 collision found ({cnt} pairs tried) -- triple search incomplete")
    return None


if __name__ == "__main__":
    print("(a) construction with 2 ceil(log2 n) coordinate-subspace indicators:")
    for n in range(3, 10):
        k, nf, ok = construction_check(n)
        print(f"  n = {n}: {nf} functions (= 2 ceil(log2 n) = {k}), separates E: {ok}")
    print("(b) exact minimum k(n):")
    for n in (3, 4, 5):
        exact_min(n)
