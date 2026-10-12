#!/usr/bin/env python3
"""Round 29 route 31: describe the dumped fan instances (r29_31_inst.py JSON): pieces (support,
levels), and for every not-excluded 0/1 vector its two level slices (sizes, affine hull dims).
Usage: uv run --with numpy python scripts/r29_31_show.py file.json [trial]
"""
import sys, json


def hull_dim(P):
    P = sorted(P)
    if not P:
        return -1
    x0 = P[0]
    basis = []
    for p in P:
        v = p ^ x0
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)


def is_flat(P):
    return len(P) == 2 ** hull_dim(P)


if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    for inst in data:
        if len(sys.argv) > 2 and inst["trial"] != int(sys.argv[2]):
            continue
        m, M = inst["m"], inst["M"]
        print("trial", inst["trial"], "m", m, "M", M)
        for j, v in enumerate(inst["states"]):
            sup = [p for p, c in enumerate(v) if c >= 0]
            lv = sorted({p >> m for p in sup})
            print("  piece %d: |supp|=%d levels %s hull %d" % (j, len(sup), lv, hull_dim(sup)),
                  "per level:", [(k, sorted(p & ((1 << m) - 1) for p in sup if p >> m == k))
                                 for k in lv if len([p for p in sup if p >> m == k]) <= 8])
        for v in inst["vectors"]:
            if v["ub"] < M:
                continue
            S = v["support"]
            lev = {}
            for p in S:
                lev.setdefault(p >> m, []).append(p & ((1 << m) - 1))
            desc = []
            for k in sorted(lev):
                P = sorted(lev[k])
                comp = [x for x in range(1 << m) if x not in P]
                desc.append("L%d |S|=%d hull %d flat %s comp |%d| hull %d flat %s; pts %s" % (
                    k, len(P), hull_dim(P), is_flat(P), len(comp), hull_dim(comp), is_flat(comp),
                    P if len(P) <= 16 else "..."))
            print("  vec emin %d ub %d |S|=%d hull6 %d" % (v["emin"], v["ub"], len(S), hull_dim(S)))
            for d in desc:
                print("     ", d)
