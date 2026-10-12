"""Route 41 (round 29): ALL decompositions of a target t into <= 3 stabilizer states (small n).

Double-quotient method: for each s1 (orbit representatives under coordinate permutations
fixing t), map every state s to the canonical representative of its class in
C^(2^n) / span(s1, t) (the unique element vanishing at two pivot coordinates p, q, scaled by
d = det, so all entries are Gaussian integers), normalise projectively (exact integers, gcd),
and collect classes with >= 2 members: [s2] ~ [s3] iff s3 - lam s2 in span(s1, t), i.e. iff
t in span(s1, s2, s3) or the triple is dependent; every candidate is re-solved exactly
(r29_41_exact.solve).  Zero classes give 2-term decompositions.  Complete for rank <= 3.
Usage: uv run --with numpy python scripts/r29_41_rank3.py N TARGET J [--all]
  TARGET mod: t = 1_{|x| = J mod 3};  maj: |x| >= J;  layer: |x| = J
"""
import sys, json, os
from itertools import permutations
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_41_stab import stab_states, count_states
from r29_41_exact import solve, depth, cstr


LIMIT = int(os.environ.get("R41_LIMIT", "0"))   # timing only; 0 = all representatives
CHUNK = tuple(int(z) for z in os.environ["R41_CHUNK"].split(",")) if "R41_CHUNK" in os.environ else None


def make_target(n, name, J):
    w = np.array([bin(x).count("1") for x in range(1 << n)])
    if name == "mod":
        return (w % 3 == J % 3).astype(np.complex128)
    if name == "maj":
        return (w >= J).astype(np.complex128)
    return (w == J).astype(np.complex128)


def keys_of(S):
    re = np.rint(S.real).astype(np.int64); im = np.rint(S.imag).astype(np.int64)
    return [bytes(r.tobytes() + i.tobytes()) for r, i in zip(re, im)]


def perm_maps(n, S, idx):
    maps = []
    for p in permutations(range(n)):
        xs = np.array([sum(((x >> k) & 1) << p[k] for k in range(n)) for x in range(1 << n)])
        P = np.zeros_like(S); P[:, xs] = S       # (P s)[pi(x)] = s[x]
        first = P[np.arange(len(P)), np.argmax(P != 0, axis=1)]
        maps.append(np.array([idx[k] for k in keys_of(P / first[:, None])]))
    return maps


def canon(R):
    """exact projective canonical form of the rows of a Gaussian-integer matrix R."""
    nz = np.any(R != 0, axis=1)
    piv = R[np.arange(len(R)), np.argmax(R != 0, axis=1)]
    Rp = R * np.conj(piv)[:, None]
    Nn = np.rint(np.abs(piv) ** 2).astype(np.int64)
    M = np.concatenate([np.rint(Rp.real).astype(np.int64), np.rint(Rp.imag).astype(np.int64),
                        Nn[:, None]], axis=1)
    gg = np.gcd.reduce(np.abs(M), axis=1); gg[gg == 0] = 1
    return M // gg[:, None], nz


def run(n, t, use_sym=True):
    S = stab_states(n)
    assert len(S) == count_states(n), (len(S), count_states(n))
    idx = {k: i for i, k in enumerate(keys_of(S))}
    maps = perm_maps(n, S, idx) if use_sym else [np.arange(len(S))]
    tperm = [m for m, p in zip(maps, permutations(range(n)))] if use_sym else maps
    # keep permutations fixing t (t is permutation invariant for the targets used here)
    seen, reps = np.zeros(len(S), bool), []
    for a in range(len(S)):
        if not seen[a]:
            reps.append(a)
            for m in tperm:
                seen[m[a]] = True
    rng = np.random.default_rng(1)
    hv = rng.integers(-2**62, 2**62, size=2 * (1 << n) + 1, dtype=np.int64)
    found2, found3 = set(), set()
    print(f"{len(S)} states, {len(reps)} orbit representatives", flush=True)
    if LIMIT:
        reps = reps[:LIMIT]
    if CHUNK:
        ci, ck = CHUNK
        reps = reps[ci::ck]
    for ia, a in enumerate(reps):
        if ia % 200 == 0:
            print(f"  rep {ia}/{len(reps)}: found3 so far {len(found3)}", flush=True)
        s1 = S[a]
        pq = next(((p, q) for p in range(1 << n) for q in range(p + 1, 1 << n)
                   if abs(s1[p] * t[q] - s1[q] * t[p]) > 0.5), None)
        if pq is None:
            continue                               # s1 proportional to t
        p, q = pq
        d = s1[p] * t[q] - s1[q] * t[p]
        A = S[:, p] * t[q] - S[:, q] * t[p]
        B = s1[p] * S[:, q] - s1[q] * S[:, p]
        R = d * S - A[:, None] * s1[None, :] - B[:, None] * t[None, :]
        M, nz = canon(R)
        for b in np.nonzero(~nz)[0]:
            if b != a:
                found2.add(tuple(sorted((a, int(b)))))
        h = M @ hv
        live = np.nonzero(nz)[0]
        order = live[np.argsort(h[live], kind="stable")]
        hs = h[order]
        brk = np.nonzero(np.diff(hs))[0] + 1
        for grp in np.split(order, brk):
            if len(grp) < 2:
                continue
            for i in range(len(grp)):
                for j in range(i + 1, len(grp)):
                    b, c = int(grp[i]), int(grp[j])
                    if a not in (b, c) and np.array_equal(M[b], M[c]):
                        # s3 = lam s2 + alpha s1 + beta t; independent triple <=> beta != 0
                        C3 = np.stack([s1, S[b], S[c]], axis=1)
                        if abs(np.linalg.det(C3.conj().T @ C3)) > 0.5:   # integer Gram det
                            found3.add(tuple(sorted((a, b, c))))
    return S, maps, found2, found3


def codes(v):
    tab = {(0, 0): 0, (1, 0): 1, (0, 1): 2, (-1, 0): 3, (0, -1): 4}
    return [tab[(int(round(z.real)), int(round(z.imag)))] for z in v]


if __name__ == "__main__":
    n, name, J = int(sys.argv[1]), sys.argv[2], int(sys.argv[3])
    t = make_target(n, name, J)
    S, maps, f2, f3 = run(n, t, use_sym="--all" not in sys.argv)
    out = {"n": n, "target": f"{name} {J}", "rank1": None, "rank2": [], "rank3": []}
    for r, found in ((2, f2), (3, f3)):
        full = set()
        for D in found:                            # orbit closure under the permutations
            for m in maps:
                full.add(tuple(sorted(int(m[i]) for i in D)))
        good = []
        for D in sorted(full):
            c = solve([S[i] for i in D], t)
            if c is not None and all(z != (0, 0) for z in c):
                good.append({"states": [codes(S[i]) for i in D],
                             "coeffs": [cstr(z) for z in c], "depth": depth(c)})
        out[f"rank{r}"] = good
        print(f"rank-{r} decompositions: {len(good)} (candidates {len(full)}); "
              f"depth profile {sorted(set(g['depth'] for g in good))}", flush=True)
    os.makedirs("attacks/round29-depth/data", exist_ok=True)
    fn = f"attacks/round29-depth/data/r29_41_rank3_n{n}_{name}{J}.json"
    if CHUNK:
        fn = fn.replace(".json", f"_c{CHUNK[0]}of{CHUNK[1]}.json")
    if LIMIT:
        fn = fn.replace(".json", "_limit.json")
    with open(fn, "w") as fh:
        json.dump(out, fh)
    print("wrote", fn)
