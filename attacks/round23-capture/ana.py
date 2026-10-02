"""Round 23 agent 01: structural analysis of the best capturing sets written by capsa (sets_*.txt).
Usage: python3 ana.py n k sets_file [Mmin]
Per set: capture, R = cap/(M F1), overlap-graph components (|<s_i,s_j>| > 1e-9); per component: size,
number of distinct supports, affine hull dim of the union of supports, max term dim, hull codim,
component-alone capture, Cor 2.2 quantity sum_l |A_l cap L| / binom(n,k); per term: d, a_l, private
fraction pi_l = |A_l minus union of the other supports| / |A_l|."""
import sys
from math import comb

import numpy as np

n, k = int(sys.argv[1]), int(sys.argv[2])
fn = sys.argv[3]
Mmin = int(sys.argv[4]) if len(sys.argv) > 4 else 1
N = 1 << n
Lam = np.array([bin(x).count("1") == k for x in range(N)])
psi = Lam / np.sqrt(Lam.sum())
pc = np.array([bin(x).count("1") for x in range(N)])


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
            st["L0"] = b2i(t[0][3:])
            st["L1"] = b2i(t[1][3:])
            st["Q"] = [tuple(map(int, w.split("-"))) for w in t[3:]]
    return sets


def vec(s):
    G = s["G"]
    d = len(G)
    pts = []
    for y in range(1 << d):
        x = s["x0"]
        for a in range(d):
            if y >> a & 1:
                x ^= G[a]
        pts.append(x)
    pts = np.array(pts, dtype=np.int64)
    bits = (pts[:, None] >> np.arange(n)) & 1
    e = ((bits * ((s["L0"] >> np.arange(n)) & 1)).sum(1) + 2 * (bits * ((s["L1"] >> np.arange(n)) & 1)).sum(1))
    q = np.zeros(len(pts), dtype=np.int64)
    for (j, l) in s["Q"]:
        q += bits[:, j] * bits[:, l]
    e = (e + 2 * q) % 4
    v = np.zeros(N, dtype=complex)
    v[pts] = (1j) ** e * 2.0 ** (-d / 2)
    return v, set(pts.tolist()), d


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


def capture(V):
    if not V:
        return 0.0
    A = np.array(V).T
    Qm, R = np.linalg.qr(A)
    keep = np.abs(np.diag(R)) > 1e-9
    Qm = Qm[:, keep]
    return float(np.linalg.norm(Qm.conj().T @ psi) ** 2)


sets = parse(fn)
F1 = sets[0]["cap"]
print(f"n={n} k={k} F1={F1:.6f} binom={comb(n, k)}")
for S in sets:
    M = S["M"]
    if M < Mmin:
        continue
    data = [vec(s) for s in S["st"]]
    V = [d[0] for d in data]
    supp = [d[1] for d in data]
    dims = [d[2] for d in data]
    a = [int(Lam[list(sp)].sum()) for sp in supp]
    G = np.array([[np.vdot(u, w) for w in V] for u in V])
    cap = capture(V)
    priv = []
    for j in range(M):
        others = set().union(*[supp[i] for i in range(M) if i != j]) if M > 1 else set()
        priv.append(len(supp[j] - others) / len(supp[j]))
    # components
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
    print(f"\nM={M} cap={cap:.6f} R=cap/(M F1)={cap / (M * F1):.4f} lambda_min(G)={lam:.4f} "
          f"sum_l a_l/binom={sum(a) / comb(n, k):.3f} components={len(comp)}")
    for c in comp:
        su = [frozenset(supp[j]) for j in c]
        U = set().union(*[supp[j] for j in c])
        hd = hull_dim(U)
        md = max(dims[j] for j in c)
        cc = capture([V[j] for j in c])
        sf = sum(abs(np.vdot(V[j], psi)) ** 2 for j in c)
        print(f"  comp size={len(c)} distinct_supports={len(set(su))} hull_dim={hd} max_d={md} hull_codim={hd - md} "
              f"|union|={len(U)} comp_cap={cc:.5f} comp_cap/(|c| F1)={cc / (len(c) * F1):.3f} sum_fid={sf:.5f}")
        for j in c:
            wts = np.bincount(pc[list(supp[j])], minlength=n + 1)
            wstr = " ".join(f"{w}:{c_}" for w, c_ in enumerate(wts) if c_)
            print(f"    term {j}: d={dims[j]} a={a[j]} a^2/2^d={a[j] ** 2 / 2 ** dims[j]:.3f} fid={abs(np.vdot(V[j], psi)) ** 2:.5f} "
                  f"private={priv[j]:.3f} weights[{wstr}]")
