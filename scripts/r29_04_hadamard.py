#!/usr/bin/env python3
"""Round 29 route 04: a_max along Hadamard layers.  For a span V (builders of r29_04_slice) and
every subset S of qubits, compute a_max(H_S V) exactly, where H_S = prod_{j in S} H_j (unnormalised).
Each H_S s is c * s_hat with s_hat an unnormalised stabilizer state; s_hat is recovered by dividing
by the value at the first nonzero point (then all values lie in mu_4).  Prop 3.1 of the route file
says |a_max(H_S V) - a_max(V)| <= 2|S|.
Usage: uv run --with numpy python scripts/r29_04_hadamard.py NAME"""
import itertools
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax  # noqa: E402
from r29_04_slice import build  # noqa: E402

UNIT = {(1, 0): 0, (0, 1): 1, (-1, 0): 2, (0, -1): 3}


def to_complex(s):
    return [0 if e < 0 else 1j ** e for e in s]


def hadamard(vec, n, j):
    out = list(vec)
    for x in range(1 << n):
        if not (x >> j) & 1:
            a, b = vec[x], vec[x | (1 << j)]
            out[x], out[x | (1 << j)] = a + b, a - b
    return out


def normalise(vec):
    x0 = next(x for x, v in enumerate(vec) if abs(v) > 1e-9)
    c = vec[x0]
    out = []
    for v in vec:
        if abs(v) < 1e-9:
            out.append(-1)
            continue
        w = v / c
        key = (round(w.real), round(w.imag))
        assert abs(w - complex(*key)) < 1e-9 and key in UNIT, (w, "not a unit ratio")
        out.append(UNIT[key])
    return out


def layer_profile(n, states):
    """returns {S: a_max(H_S V)} over all subsets S."""
    prof = {}
    for k in range(n + 1):
        for S in itertools.combinations(range(n), k):
            vs = [to_complex(s) for s in states]
            for j in S:
                vs = [hadamard(v, n, j) for v in vs]
            prof[S] = sigma_and_amax([normalise(v) for v in vs])["amax"]
    return prof


def random_mode(trials, seed):
    """random 3-qubit families {1, (-1)^{x0x1+x2}, i^{u3}, i^{u4}} with a_max >= 2: report the
    least |S| with a_max(H_S V) = 0 (None if no Hadamard layer trivialises V)."""
    import random
    from r29_04_r3 import clifford_exp
    from r29_04_slice import bit, rank_gq
    rng = random.Random(seed)
    s1 = [0] * 8
    s2 = [(2 * (bit(x, 0) * bit(x, 1) + bit(x, 2))) % 4 for x in range(8)]
    tally = {}
    for _ in range(trials):
        sts = [s1, s2, clifford_exp(rng), clifford_exp(rng)]
        if rank_gq(sts) < 4:
            continue
        prof = layer_profile(3, sts)
        a = prof[()]
        if a < 2:
            continue
        zero = [len(S) for S, v in prof.items() if v == 0]
        key = (a, min(zero) if zero else None)
        tally[key] = tally.get(key, 0) + 1
    print("random 3-qubit, (a_max, least |S| trivialising):", dict(sorted(tally.items(),
          key=lambda kv: (kv[0][0], -1 if kv[0][1] is None else kv[0][1]))))


def random_monomial(states, n, rng, clifford_exp):
    """apply a random monomial Clifford: x -> A x + b (A invertible over F_2), then a random
    diagonal Clifford phase i^{u} (u from clifford_exp, n = 3 only)."""
    while True:
        cols = [rng.randrange(1, 1 << n) for _ in range(n)]
        img = set()
        for y in range(1 << n):
            v = 0
            for k in range(n):
                if (y >> k) & 1:
                    v ^= cols[k]
            img.add(v)
        if len(img) == 1 << n:
            break
    b = rng.randrange(1 << n)

    def amap(x):
        v = b
        for k in range(n):
            if (x >> k) & 1:
                v ^= cols[k]
        return v
    u = clifford_exp(rng)
    out = []
    for s in states:
        t = [-1] * (1 << n)
        for x in range(1 << n):
            if s[x] >= 0:
                t[amap(x)] = (s[x] + u[amap(x)]) % 4
        out.append(t)
    return out


def hunt(trials, seed, tries):
    """re-run random_mode's sampling; for spans with no trivialising H_S, search H_S F V over
    random monomial F."""
    import random
    from r29_04_r3 import clifford_exp
    from r29_04_slice import bit, rank_gq
    rng = random.Random(seed)
    rng2 = random.Random(seed + 1000)
    s1 = [0] * 8
    s2 = [(2 * (bit(x, 0) * bit(x, 1) + bit(x, 2))) % 4 for x in range(8)]
    for _ in range(trials):
        sts = [s1, s2, clifford_exp(rng), clifford_exp(rng)]
        if rank_gq(sts) < 4:
            continue
        prof = layer_profile(3, sts)
        if prof[()] < 2 or 0 in prof.values():
            continue
        print("hard span: a_max", prof[()], "u3", "".join(map(str, sts[2])), "u4",
              "".join(map(str, sts[3])), "layer profile", prof, flush=True)
        best = None
        for t in range(tries):
            p = layer_profile(3, random_monomial(sts, 3, rng2, clifford_exp))
            z = [len(S) for S, v in p.items() if v == 0]
            if z and (best is None or min(z) < best):
                best = min(z)
                print("  trivialised by H_S F with |S| =", best, "after", t + 1, "monomials",
                      flush=True)
                if best <= 1:
                    break
        if best is None:
            print("  not trivialised by", tries, "random monomials")


def main():
    name = sys.argv[1]
    if name == "hunt":
        hunt(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
        return
    if name == "random3":
        random_mode(int(sys.argv[2]), int(sys.argv[3]))
        return
    n, states = build(name)
    for k in range(n + 1):
        for S in itertools.combinations(range(n), k):
            vs = [to_complex(s) for s in states]
            for j in S:
                vs = [hadamard(v, n, j) for v in vs]
            r = sigma_and_amax([normalise(v) for v in vs])
            print("%s S=%s a_max=%s exps=%s |Sigma|=%d" % (name, S, r["amax"], r["exps"],
                                                         r["nsigma"]), flush=True)


if __name__ == "__main__":
    main()
