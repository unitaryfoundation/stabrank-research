#!/usr/bin/env python3
"""Round 29 route 17: checks for S0542 (V = V2 x V2 on 8 qubits plus one stabilizer state).
uv run --with numpy python scripts/r29_17_sieve.py SAMPLES SEED
(1) unions of atoms of V that are flats; (2) atom-constant Clifford phases on O x O and on F_2^8;
(3) k_0(V,s) (own Smith of [L_V basis | s] in atom coordinates) and a_max(V + Q(i)s)."""
import itertools, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax, smith_exponents, is_stabilizer, make_state, tensor, popcount, e2, I4  # noqa

odd = lambda x: popcount(x) % 2 == 1
one4, ph4 = make_state(4, odd, lambda x: 0), make_state(4, odd, lambda x: 2 * e2(x))
V = [tensor(a, c, 4) for a in (one4, ph4) for c in (one4, ph4)]
lab = [2 * e2(z >> 4) + e2(z & 15) if odd(z & 15) and odd(z >> 4) else 4 for z in range(256)]
OO = [z for z in range(256) if lab[z] < 4]


def is_flat(U):
    if not U or len(U) & (len(U) - 1):
        return False
    b = min(U)
    D = {u ^ b for u in U}
    return all((d ^ e) in D for d in D for e in D)


def k0(s):
    """k_0(V,s): largest elementary divisor of [1_cell (4 cells) | s] in atom coordinates of V+s."""
    sig = {}
    for z in range(256):
        sig.setdefault((lab[z], int(s[z])), z)
    reps = list(sig.values())
    cols = [[(1, 0) if lab[z] == c else (0, 0) for z in reps] for c in range(4)]
    cols.append([I4[s[z]] if s[z] >= 0 else (0, 0) for z in reps])
    return max(smith_exponents(cols))


def report(name, s):
    try:
        r = sigma_and_amax(V + [s])
    except ValueError:
        return name + ": s in V"
    return "%s: k0=%d a_max=%s exps=%s |Sigma|=%d K=%d" % (name, k0(s), r["amax"], r["exps"], r["nsigma"], r["K"])


if __name__ == "__main__":
    ns, seed = int(sys.argv[1]), int(sys.argv[2])
    rV = sigma_and_amax(V)
    print("V2xV2: exps", rV["exps"], "|Sigma|", rV["nsigma"], "K", rV["K"])
    fl = [S for k in range(1, 6) for S in itertools.combinations(range(5), k)
          if is_flat([z for z in range(256) if lab[z] in S])]
    print("unions of atoms (labels 0..3 cells, 4 = zero atom) that are flats:", fl)
    cc = [f for f in itertools.product(range(4), repeat=4)
          if is_stabilizer(OO, {z: f[lab[z]] for z in OO})]
    print("atom-constant Clifford phases on OxO (values on cells 00,01,10,11):", len(cc), cc)
    cf = [f for f in itertools.product(range(4), repeat=5)
          if is_stabilizer(list(range(256)), {z: f[lab[z]] for z in range(256)})]
    print("atom-constant Clifford phases on F_2^8 (values on cells, zero atom):", len(cf), cf)
    print(report("s = 1 on F_2^8", make_state(8, lambda z: True, lambda z: 0)))
    print(report("s = (-1)^{p1 p2} on F_2^8", make_state(8, lambda z: True, lambda z: 2 * (lab[z] < 4))))
    rng = random.Random(seed)
    for even in (True, False):
        hist = {}
        for _ in range(ns):
            a = [rng.choice((0, 2) if even else range(4)) for _ in range(8)]
            B = {p: rng.randrange(2) for p in itertools.combinations(range(8), 2)}
            ph = lambda z: sum(a[j] for j in range(8) if z >> j & 1) + 2 * sum(
                v for (j, l), v in B.items() if z >> j & 1 and z >> l & 1)
            line = report("", make_state(8, lambda z: lab[z] < 4, ph))
            key = line.split(" exps")[0]
            hist[key] = hist.get(key, 0) + 1
        print("s = i^lambda (-1)^q 1_OxO, lambda %s:" % ("constant" if even else "random"), hist)
