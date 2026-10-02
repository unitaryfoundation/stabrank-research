"""Round 23 agent 01: sparse structural analysis of capsp output (sp_*.txt), any n <= 31.
Usage: python3 ana_sp.py n k sets_file [Mmin]
Same quantities as ana.py: capture (recomputed from the Gram matrix), R, overlap components, distinct
supports, hull dims, private fractions, and per-term d, a_l, weight profile. Also the coordinate sets
(active coordinates) of each component, to see whether terms sit on few m-sets or drift."""
import sys
from math import comb

import numpy as np

n, k = int(sys.argv[1]), int(sys.argv[2])
fn = sys.argv[3]
Mmin = int(sys.argv[4]) if len(sys.argv) > 4 else 1
PSI = 1 / np.sqrt(comb(n, k))


def b2i(s):
    return sum(1 << j for j, c in enumerate(s) if c == "1")


def parse(fn):
    sets, cur, st = [], None, None
    for line in open(fn):
        t = line.split()
        if not t:
            continue
        if t[0] == "SET":
            cur = {"M": int(t[1].split("=")[1]), "cap": float(t[2].split("=")[1]), "st": []}
            sets.append(cur)
        elif t[0].startswith("S") and t[0][1:].isdigit():
            st = {"x0": b2i([w for w in t if w.startswith("x0=")][0][3:])}
            cur["st"].append(st)
        elif t[0] == "G:":
            st["G"] = [b2i(w) for w in t[1:]]
        elif t[0].startswith("L0="):
            st["L0"], st["L1"] = b2i(t[0][3:]), b2i(t[1][3:])
            st["Q"] = [tuple(map(int, w.split("-"))) for w in t[3:]]
    return sets


def pc(x):
    return bin(x).count("1")


def vec(s):
    G = s["G"]
    d = len(G)
    out = {}
    for y in range(1 << d):
        x = s["x0"]
        for a in range(d):
            if y >> a & 1:
                x ^= G[a]
        e = pc(x & s["L0"]) + 2 * pc(x & s["L1"]) + 2 * sum((x >> j & 1) * (x >> l & 1) for (j, l) in s["Q"])
        out[x] = (1j) ** (e % 4) * 2.0 ** (-d / 2)
    return out, d


def ip(u, v):
    if len(u) > len(v):
        return np.conj(ip(v, u))
    return sum(np.conj(a) * v[x] for x, a in u.items() if x in v)


def hull_dim(points):
    pts = list(points)
    p0 = pts[0]
    basis = []
    for p in pts[1:]:
        v = p ^ p0
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    return len(basis)


def cap_of(idx, G, b):
    Gs = G[np.ix_(idx, idx)]
    bs = b[idx]
    return float(np.real(bs.conj() @ np.linalg.solve(Gs, bs)))


sets = parse(fn)
F1 = sets[0]["cap"]
print(f"n={n} k={k} F1={F1:.6f}")
for S in sets:
    M = S["M"]
    if M < Mmin:
        continue
    V, dims = zip(*[vec(s) for s in S["st"]])
    G = np.array([[ip(u, w) for w in V] for u in V])
    b = np.array([sum(np.conj(a) * PSI for x, a in u.items() if pc(x) == k) for u in V])
    a = [sum(1 for x in u if pc(x) == k) for u in V]
    cap = cap_of(list(range(M)), G, b)
    priv = []
    for j in range(M):
        others = set().union(*[set(V[i]) for i in range(M) if i != j]) if M > 1 else set()
        priv.append(len(set(V[j]) - others) / len(V[j]))
    comp, seen = [], set()
    for j in range(M):
        if j in seen:
            continue
        stack, c = [j], []
        seen.add(j)
        while stack:
            u = stack.pop()
            c.append(u)
            for w in range(M):
                if w not in seen and abs(G[u, w]) > 1e-9:
                    seen.add(w)
                    stack.append(w)
        comp.append(sorted(c))
    lam = np.linalg.eigvalsh(G).min()
    sizes = sorted([len(c) for c in comp], reverse=True)
    print(f"\nM={M} cap={cap:.6f} R={cap / (M * F1):.4f} lambda_min(G)={lam:.4f} sumfid={np.sum(np.abs(b) ** 2):.5f} "
          f"n_comp={len(comp)} comp_sizes={sizes} mean_private={np.mean(priv):.3f}")
    for c in comp:
        U = set().union(*[set(V[j]) for j in c])
        act = 0
        for j in c:
            for x in V[j]:
                act |= x
        su = set(frozenset(V[j]) for j in c)
        cc = cap_of(c, G, b)
        print(f"  comp size={len(c)} supports={len(su)} hull_dim={hull_dim(U)} max_d={max(dims[j] for j in c)} "
              f"coords={pc(act)} cap={cc:.5f} R_comp={cc / (len(c) * F1):.4f} "
              f"terms(d,a,private)={[(dims[j], a[j], round(priv[j], 2)) for j in c]}")
