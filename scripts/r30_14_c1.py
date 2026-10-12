#!/usr/bin/env python3
"""Round 30 route 14: independent test of Theorem C1 (card S1722) of route 06.
Builds V' literally as in the proof: for every atom a(T, zeta) and every T' >= T with A_T' nonempty,
the level sets A_T' n {tau_l = zeta_l} (l in T) are written as quadric level sets on flats
(clifford_parts), each is expanded by an independent ladder (r30_14_lib.ladder), the ladders are
multiplied pointwise, and the signed sum is compared with 1_a pointwise.  Every product state is
tested with r26_04_amax.is_stabilizer.  Finally Smith exponents over R (r26_04_amax) check that
the pieces, every atom indicator and the target lie in the R-span of the product states.
Usage: r30_14_c1.py chain L seed m maxflats bias      (sign chain of r29_02_chain.py)
       r30_14_c1.py rand n M mu seed                  (random complex family, multiplicity <= mu)
"""
import itertools
import os
import random
import sys
import time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_14_lib import flat_basis, clifford_parts, ladder
from r26_04_amax import is_stabilizer, smith_exponents, sigma_and_amax

I4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def intersections(supp, mu):
    out, stack = {}, [((l,), supp[l]) for l in range(len(supp))]
    while stack:
        T, S = stack.pop()
        out[T] = S
        for l in range(T[-1] + 1, len(supp)):
            S2 = S & supp[l]
            if S2:
                stack.append((T + (l,), S2))
    assert max(len(T) for T in out) <= mu
    return out


def build(states, n):
    M, N = len(states), 1 << n
    supp = [frozenset(x for x in range(N) if s[x] >= 0) for s in states]
    mult = max(sum(1 for A in supp if x in A) for x in range(N))
    for A in supp:
        assert flat_basis(A) is not None
    parts = [clifford_parts(states[l], supp[l]) for l in range(M)]
    inter = intersections(supp, mult)
    atoms = {}
    for x in range(N):
        sg = tuple(int(s[x]) for s in states)
        if any(v >= 0 for v in sg):
            atoms.setdefault(sg, set()).add(x)
    prod_states, nprod = {}, 0
    for sg, a in atoms.items():
        T = tuple(l for l in range(M) if sg[l] >= 0)
        tot = [0] * N
        for T2, S in inter.items():
            if not set(T) <= set(T2):
                continue
            sign = (-1) ** (len(T2) - len(T))
            lads = []
            for l in T:
                z0, lam, q = parts[l]
                av = (sg[l] - z0) % 2
                bv = ((sg[l] - z0 - av) % 4) // 2
                E = frozenset(x for x in S if lam[x] == av)
                lads.append(ladder(n, E, {x: q[x] for x in E}, bv) if E else [])
            for combo in itertools.product(*lads):
                p = [0] * N
                for x in range(N):
                    vals = [s[x] for s in combo]
                    p[x] = -1 if min(vals) < 0 else sum(vals) % 4
                sp = [x for x in range(N) if p[x] >= 0]
                if not sp:
                    continue
                assert is_stabilizer(sp, {x: p[x] for x in sp})
                nprod += 1
                prod_states[tuple(p)] = p
                for x in sp:
                    tot[x] += sign * (1 if p[x] == 0 else -1 if p[x] == 2 else 0)
                    assert p[x] in (0, 2)       # ladders of real level sets are real
        assert all(tot[x] == (1 if x in a else 0) for x in range(N)), "inclusion-exclusion fails"
    bound = sum((4 * (n // 2) + 5) ** len(T2) - 1 for T2 in inter)
    return dict(atoms=atoms, inter=inter, mult=mult, prod=list(prod_states.values()),
                nprod=nprod, bound=bound)


def col(s, pts):
    return [I4[s[x]] if s[x] >= 0 else (0, 0) for x in pts]


def lattice_check(states, res, extra):
    """True iff pieces, atom indicators and extra vectors lie in the R-span of res['prod']."""
    pts = sorted(set().union(*res["atoms"].values()))
    P = [col(p, pts) for p in res["prod"]]
    ex0 = smith_exponents(P)
    more = [col(s, pts) for s in states]
    more += [[(1, 0) if x in a else (0, 0) for x in pts] for a in res["atoms"].values()]
    more += [[(v.get(x, 0), 0) for x in pts] for v in extra]
    ex1 = smith_exponents(P + more)
    return len(ex0) == len(ex1) and sum(ex0) == sum(ex1), len(ex0), max(ex0 + [0])


def report(tag, states, n, extra, t0):
    res = build(states, n)
    ok, rk, emax = lattice_check(states, res, extra)
    print("%s: n=%d M=%d mult=%d atoms=%d N=%d product states %d (distinct %d, rank %d) "
          "<= bound %d: %s; inclusion-exclusion exact; L_V in L_S(V'): %s  %.1fs"
          % (tag, n, len(states), res["mult"], len(res["atoms"]), len(res["inter"]), res["nprod"],
             len(res["prod"]), rk, res["bound"], res["nprod"] <= res["bound"], ok,
             time.time() - t0), flush=True)


def rand_family(rnd, n, M, mu):
    fam, cnt = [], [0] * (1 << n)
    while len(fam) < M:
        d = rnd.randrange(1, n)
        A = {rnd.randrange(1 << n)}
        for _ in range(d):
            v = rnd.randrange(1, 1 << n)
            A |= {x ^ v for x in A}
        if any(cnt[x] >= mu for x in A):
            continue
        lam = rnd.randrange(1 << n)
        Q = [(i, j) for i in range(n) for j in range(i + 1, n) if rnd.random() < 0.4]
        k0, L0 = rnd.randrange(4), rnd.randrange(1 << n)
        s = [-1] * (1 << n)
        for x in A:
            q = sum((x >> i) & (x >> j) & 1 for i, j in Q) + bin(x & L0).count("1")
            s[x] = (k0 + (bin(x & lam).count("1") & 1) + 2 * q) % 4
            cnt[x] += 1
        fam.append(s)
    return fam


def main(argv):
    t0 = time.time()
    if argv[0] == "rand":
        n, M, mu, seed = (int(a) for a in argv[1:5])
        rnd = random.Random(seed)
        fam = rand_family(rnd, n, M, mu)
        r = sigma_and_amax([__import__("numpy").array(s) for s in fam])
        print("random family: a_max(V) = %s, exps %s" % (r["amax"], r["exps"]))
        report("rand", fam, n, [], t0)
        return
    import numpy as np
    from r29_02_chain import build_chain_rec, emin_list
    from r29_02_rays import sigma_amax_rays
    L, seed, m, maxflats, bias = int(argv[1]), int(argv[2]), int(argv[3]), int(argv[4]), \
        float(argv[5])
    rng = random.Random(seed)
    for tr in range(500):
        ch = build_chain_rec(L, rng, m=m, maxflats=maxflats, same_T=True, bias=bias)
        if ch is None:
            continue
        try:
            res = sigma_amax_rays(ch["states"], return_sigma=True, flat_limit=200000)
        except (ValueError, RuntimeError):
            continue
        if res["amax"] is None:
            continue
        tgt = ch["levels"][L][1]
        e = emin_list(res, [tgt])[0]
        if e is None or e < min(2 * L, 4):
            continue
        print("chain trial %d: L=%d n=%d M=%d a_max(V)=%s e^min(V, eps_L 1_{Z_L})=%s"
              % (tr, L, ch["n"], len(ch["states"]), res["amax"], e), flush=True)
        report("chain", [list(map(int, s)) for s in ch["states"]], ch["n"], [tgt], t0)
        return
    print("no deep chain found")


if __name__ == "__main__":
    main(sys.argv[1:])
