#!/usr/bin/env python3
"""Round 29 route 37: rho_2 at n = 6 with symmetry reduction of the first anchored flat.

Same complete search as scripts/r29_37_rho.py (leaf table = single flats at n = 6), except that
at the top level the flats F through the anchor x (least point of supp g) are taken up to the
coordinate permutations that fix g and x (S_n for weight targets, the dihedral group for ring):
if g = F_1 + ... + F_r with x in F_1 and pi fixes g and x, then g = pi F_1 + ... + pi F_r.
Usage: uv run --with numpy python scripts/r29_37_rho6.py RMAX TARGET [ARGS]
"""
import sys
import itertools
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from r29_37_rho import Fast, target, wt

N = 6


def point_perm(pi):
    return [sum(((p >> i) & 1) << pi[i] for i in range(N)) for p in range(1 << N)]


def mask_perm(m, pp):
    out = 0
    for p in range(1 << N):
        if m >> p & 1:
            out |= 1 << pp[p]
    return out


def group(name):
    if name == "ring":
        rots = [[(i + s) % N for i in range(N)] for s in range(N)]
        return rots + [[(s - i) % N for i in range(N)] for s in range(N)]
    return [list(p) for p in itertools.permutations(range(N))]


if __name__ == "__main__":
    rmax, name, args = int(sys.argv[1]), sys.argv[2], sys.argv[3:]
    g = target(name, N, args)
    Fa = Fast(N)
    x = (g & -g).bit_length() - 1
    G = [point_perm(pi) for pi in group(name)]
    G = [pp for pp in G if pp[x] == x and mask_perm(g, pp) == g]
    reps, seen = [], set()
    for F in Fa.thr[x]:
        F = int(F)
        if F in seen:
            continue
        orb = {mask_perm(F, pp) for pp in G}
        seen |= orb
        reps.append(F)
    print("%s %s n=6 |supp|=%d anchor=%d |G_x|=%d flats through anchor %d, orbits %d"
          % (name, " ".join(args), wt(g), x, len(G), len(Fa.thr[x]), len(reps)), flush=True)
    for r in range(1, rmax + 1):
        w = None
        if r <= 3:
            w = Fa.le(g, r)
        else:
            for F in reps:
                w = Fa.le(g ^ F, r - 1)
                if w is not None:
                    w = [F] + w
                    break
        if w is not None:
            acc = 0
            for F in w:
                assert F in Fa.R.ok_last
                acc ^= F
            assert acc == g and len(w) <= r
        print("  rho_2 <= %d: %s  (calls %d)" % (r, w is not None, Fa.calls), flush=True)
        if w is not None:
            break
