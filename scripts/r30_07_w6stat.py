"""Round 30 route 07: statistics of the W_6 optimal decompositions (logs/r30_07_w6.json):
depth counts, orbits under S_6 x conjugation (acting on y bits 0..5), termwise stabilizers.
usage: uv run --with numpy python scripts/r30_07_w6stat.py [path]
"""
import sys
import json
import itertools
from collections import Counter

fn = sys.argv[1] if len(sys.argv) > 1 else "attacks/round30-structure/logs/r30_07_w6.json"
decs = json.load(open(fn))["decompositions"]
CONJ = [0, 1, 4, 3, 2]                        # codes 0,1,i,-1,-i
MUL = {1: [0, 1, 2, 3, 4], 2: [0, 2, 3, 4, 1], 3: [0, 3, 4, 1, 2], 4: [0, 4, 1, 2, 3]}


def norm(code):
    f = next(c for c in code if c)
    inv = {1: 1, 2: 4, 3: 3, 4: 2}[f]         # multiply by f^{-1}
    return tuple(MUL[inv][c] for c in code)


def act(code, perm, cj):
    out = [0] * 64
    for y in range(64):
        y2 = sum(((y >> i) & 1) << perm[i] for i in range(6))
        out[y2] = CONJ[code[y]] if cj else code[y]
    return tuple(out)


keys = []
for d in decs:
    keys.append(frozenset(norm(c) for c in d["states"]))
index = {k: i for i, k in enumerate(keys)}
print("decompositions", len(decs), "depths", Counter(d["depth"] for d in decs))
seen, orbits = set(), []
perms = list(itertools.permutations(range(6)))
for i, k in enumerate(keys):
    if i in seen:
        continue
    orb, stab = set(), 0
    for p in perms:
        for cj in (False, True):
            k2 = frozenset(norm(act(c, p, cj)) for c in k)
            j = index[k2]
            orb.add(j)
            stab += (j == i)
    seen |= orb
    orbits.append((i, len(orb), stab, decs[i]["depth"], decs[i]["coeffs"]))
print("orbits", len(orbits))
for o in orbits:
    print("  rep", o[0], "size", o[1], "stabilizer", o[2], "depth", o[3], "coeffs", o[4])
