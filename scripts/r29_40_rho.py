"""Route 40 (referee of route 37): independent exact F2 flat rank rho_2.

rho_2(f) = least r with f = XOR of r flat indicators (affine subspaces of F_2^n).
n <= 5: meet in the middle with all XORs of <= 2 flats (exact for r <= 4).
n = 6:  anchored test of r <= 3 only (the least support point lies in a flat).
Usage: uv run --with numpy python scripts/r29_40_rho.py N TARGET...
TARGET in: mod3_0 mod3_1 maj ring layer2
"""
import sys
import numpy as np


def subspaces(n):
    """All linear subspaces of F_2^n as int masks over the 2^n points."""
    N = 1 << n
    start = 1  # mask of {0}
    seen = {start}
    frontier = [start]
    while frontier:
        new = []
        for S in frontier:
            elems = [x for x in range(N) if S >> x & 1]
            for v in range(N):
                if S >> v & 1:
                    continue
                T = S
                for x in elems:
                    T |= 1 << (x ^ v)
                if T not in seen:
                    seen.add(T)
                    new.append(T)
        frontier = new
    return sorted(seen)


def flats(n):
    N = 1 << n
    out = set()
    for S in subspaces(n):
        elems = [x for x in range(N) if S >> x & 1]
        for t in range(N):
            m = 0
            for x in elems:
                m |= 1 << (x ^ t)
            out.add(m)
    return sorted(out)


def target(n, name):
    N = 1 << n
    m = 0
    for x in range(N):
        w = bin(x).count("1")
        bits = [(x >> i) & 1 for i in range(n)]
        if name == "mod3_0":
            v = w % 3 == 0
        elif name == "mod3_1":
            v = w % 3 == 1
        elif name == "maj":
            v = 2 * w >= n
        elif name == "layer2":
            v = w == 2
        elif name == "layer3":
            v = w == 3
        elif name == "ring":
            c = sum(bits[i] * bits[(i + 1) % n] * bits[(i + 2) % n]
                    for i in range(n)) % 2
            v = c == 0
        else:
            raise ValueError(name)
        if v:
            m |= 1 << x
    return m


def member(sorted_arr, q):
    q = np.atleast_1d(q)
    idx = np.searchsorted(sorted_arr, q)
    idx = np.minimum(idx, len(sorted_arr) - 1)
    return sorted_arr[idx] == q


def split2(g, P1, P1s):
    """g as XOR of <= 2 flats (or None)."""
    if g == 0:
        return []
    if member(P1s, np.uint64(g))[0]:
        return [g]
    hit = member(P1s, np.uint64(g) ^ P1)
    if hit.any():
        F = int(P1[np.argmax(hit)])
        return [F, g ^ F]
    return None


def rho_small(n, f, P1):
    """Exact rho_2 for n <= 5 if <= 4, else returns 5 meaning '> 4'."""
    P1s = np.sort(P1)
    X = (P1[:, None] ^ P1[None, :]).ravel()
    P2 = np.unique(np.concatenate([X, P1, np.zeros(1, np.uint64)]))
    fu = np.uint64(f)
    if f == 0:
        return 0, []
    if member(P1s, fu)[0]:
        return 1, [f]
    if member(P2, fu)[0]:
        return 2, split2(f, P1, P1s)
    hit = member(P2, fu ^ P1)
    if hit.any():
        F = int(P1[np.argmax(hit)])
        return 3, [F] + split2(f ^ F, P1, P1s)
    hit = member(P2, fu ^ P2)
    if hit.any():
        p = int(P2[np.argmax(hit)])
        return 4, split2(p, P1, P1s) + split2(f ^ p, P1, P1s)
    return 5, None


def le3_anchored(n, f, P1):
    """n = 6: (rho_2 <= 2, rho_2 <= 3) by the anchored test."""
    P1s = np.sort(np.concatenate([P1, np.zeros(1, np.uint64)]))
    a = (f & -f).bit_length() - 1
    le2 = le3 = False
    for F in P1:
        F = int(F)
        if not (F >> a) & 1:
            continue
        g = f ^ F
        if member(P1s, np.uint64(g))[0]:
            le2 = le3 = True
            break
        if member(P1s, np.uint64(g) ^ P1).any():
            le3 = True
    return le2, le3


def permute_mask(m, pm, N):
    out = 0
    for x in range(N):
        if m >> x & 1:
            out |= 1 << pm[x]
    return out


def le4_anchored(n, f, P1):
    """n = 6: is rho_2(f) <= 4?  First flat through the anchor, taken up to
    the coordinate permutations fixing f and the anchor; then <= 3 by a
    second anchored step and a vector test for <= 2."""
    from itertools import permutations
    N = 1 << n
    P1s = np.sort(np.concatenate([P1, np.zeros(1, np.uint64)]))
    a = (f & -f).bit_length() - 1
    G = []
    for s in permutations(range(n)):
        pm = [sum(((x >> i) & 1) << s[i] for i in range(n)) for x in range(N)]
        if pm[a] == a and permute_mask(f, pm, N) == f:
            G.append(pm)
    through = {}
    for F in P1:
        F = int(F)
        for x in range(N):
            if F >> x & 1:
                through.setdefault(x, []).append(F)
    reps = {}
    for F in through[a]:
        reps.setdefault(min(permute_mask(F, pm, N) for pm in G), F)
    print(f"    |G|={len(G)} orbits={len(reps)}", flush=True)
    for F1 in reps.values():
        g = f ^ F1
        if g == 0 or member(P1s, np.uint64(g))[0]:
            return True, [F1]
        b = (g & -g).bit_length() - 1
        for F2 in through[b]:
            h = g ^ F2
            hit = member(P1s, np.uint64(h) ^ P1)
            if hit.any():
                F3 = int(P1[np.argmax(hit)])
                return True, [F1, F2, F3, h ^ F3]
    return False, None


def main():
    n = int(sys.argv[1])
    names = sys.argv[2:]
    fl = flats(n)
    P1 = np.array(fl, dtype=np.uint64)
    flset = set(fl)
    print(f"n={n} flats={len(fl)}")
    for name in names:
        if name.endswith("@4"):
            f = target(n, name[:-2])
            ok4, wit = le4_anchored(n, f, P1)
            if wit is not None:
                wit = [F for F in wit if F != 0]
                acc = 0
                for F in wit:
                    acc ^= F
                ok = acc == f and all(F in flset for F in wit)
            else:
                ok = None
            print(f"  {name}: rho_2<=4: {ok4} witness_ok={ok} terms={None if wit is None else len(wit)}")
            continue
        f = target(n, name)
        supp = bin(f).count("1")
        if n <= 5:
            r, wit = rho_small(n, f, P1)
            ok = None
            if wit is not None:
                acc = 0
                for F in wit:
                    acc ^= F
                ok = acc == f and all(F in flset for F in wit)
                dims = [bin(F).count("1").bit_length() - 1 for F in wit]
            else:
                dims = None
            lab = r if r <= 4 else ">4"
            print(f"  {name}: |supp|={supp} rho_2={lab} witness_ok={ok} dims={dims}")
        else:
            le2, le3 = le3_anchored(n, f, P1)
            print(f"  {name}: |supp|={supp} rho_2<=2: {le2}  rho_2<=3: {le3}")


if __name__ == "__main__":
    main()
