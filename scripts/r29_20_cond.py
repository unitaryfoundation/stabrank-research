#!/usr/bin/env python3
"""Round 29 route 20: check conditions (i), (ii), (iii) of route 16's Definition 1.1 (card S0920)
and the flip types (S0922) on a dumped sign chain (route 02 format: one line per piece,
'coef p:e ...' with value i^e).  Level of a point p = p >> m.
Usage: uv run --with numpy python scripts/r29_20_cond.py DUMPFILE m
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_20_lib import is_flat


def load(path):
    out = []
    for line in open(path):
        if line.startswith("#") or not line.strip():
            continue
        parts = line.split()
        out.append({int(a): int(b) for a, b in (w.split(":") for w in parts[1:])})
    return out


def main(path, m):
    P = load(path)
    lev = lambda p: p >> m
    one = [(d, lev(next(iter(d)))) for d in P if len({lev(p) for p in d}) == 1]
    two = [d for d in P if len({lev(p) for p in d}) == 2]
    L = max(lev(p) for d in P for p in d)
    blocks = {}
    for d, k in one:
        blocks.setdefault(k, set()).add(frozenset(d))
    ok_disj = all(sum(len(b) for b in bs) == len(set().union(*bs)) for bs in blocks.values())
    ok_i, ok_iii, ok_const, flips = True, True, True, {}
    parent = {}
    for d in two:
        k = min(lev(p) for p in d)
        lo = {p: e for p, e in d.items() if lev(p) == k}
        up = {p: e for p, e in d.items() if lev(p) == k + 1}
        if len(set(lo.values())) != 1 or len(set(up.values())) != 1:
            ok_const = False
        if frozenset(up) not in blocks.get(k + 1, set()):
            ok_i = False
        else:
            parent[frozenset(up)] = parent.get(frozenset(up), []) + [next(iter(up.values()))]
        if sum(1 for b in blocks.get(k, ()) if set(lo) & b) != 1 or \
                not any(set(lo) <= b for b in blocks.get(k, ())):
            ok_iii = False
    for k in range(1, L + 1):
        for b in blocks.get(k, ()):
            if len(parent.get(b, [])) != 1:
                ok_i = False
                continue
            eb = parent[b][0]
            u = next(d for d, kk in one if kk == k and frozenset(d) == b)
            Nset = [p for p in b if u[p] != eb]
            if not Nset:
                t = "empty"
            elif len(Nset) == len(b):
                t = "all"
            elif is_flat(Nset) and 2 * len(Nset) == len(b):
                t = "codim1"
            elif is_flat(Nset) and 4 * len(Nset) == len(b):
                t = "codim2"
            else:
                t = "other(|N|=%d,|T|=%d)" % (len(Nset), len(b))
            flips.setdefault(k, {}).setdefault(t, 0)
            flips[k][t] += 1
    aff = all(t in ("empty", "all", "codim1") for f in flips.values() for t in f)
    c2 = all(t in ("empty", "all", "codim1", "codim2") for f in flips.values() for t in f)
    print("%s: M=%d L=%d blocks/level=%s disjoint=%s consts=%s (i)=%s (iii)=%s flips=%s" %
          (os.path.basename(path), len(P), L, [len(blocks.get(k, ())) for k in range(L + 1)],
           ok_disj, ok_const, ok_i, ok_iii, flips))
    print("   S0921 applies: %s   S0922 applies: %s" %
          (ok_i and ok_iii and aff and ok_const, ok_i and ok_iii and c2 and ok_const and L >= 2))


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
