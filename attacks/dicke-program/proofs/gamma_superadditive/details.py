"""Details for the report: type-A Paulis (theta imaginary? minimal |J_-| over the
coset versus the fixed part J_-^fixed = {j in block : M_s(p,j) = M_s(q,j)}), the
Paulis that annihilate two terms, and the decompositions whose best single kill keeps
only ab/2 edges.  Orbit representatives only (the quantities are S_a x S_b invariant)."""
import sys, os, json, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kills import *  # noqa

def run(a, b):
    n = a + b; N = 1 << n
    listfile, anafile = LISTS[(a, b)]
    rec, decs = load_list(os.path.join(RES, listfile))
    ana = json.load(open(os.path.join(RES, anafile)))
    psi = sr.psi_uncompressed(a, b).astype(complex)
    lay = layer_indices(a, b)
    idx = np.arange(N)
    B = np.array([[(x >> k) & 1 for k in range(n)] for x in range(N)], dtype=np.int64)
    maskL = (1 << a) - 1
    kills = json.load(open(os.path.join(HERE, f"kills_{a}{b}.json")))["rows"]
    stats = collections.Counter(); fixed_ok = True; theta_imag = 0; typeA_total = 0
    double = collections.Counter(); double_dims = collections.Counter()
    worst = []
    for row, krow in zip(ana["rows"], kills):
        dec = decs[row["representative"]]
        terms = [sr.decompress(t, a, b) for t in dec]
        r = len(terms)
        M = np.stack([t / t[np.flatnonzero(np.abs(t) > TOL)[0]] for t in terms], axis=1)
        for k in range(r):
            s = M[:, k]
            supp = np.flatnonzero(np.abs(s) > TOL); x0, D = direction_space(supp)
            sset = set(int(x) for x in supp)
            for u, zs, theta in lagrangian_elements(s, n, supp, x0, D):
                uL, uR = pc(u & maskL), pc(u >> a)
                # double kills (any u)
                for z in zs:
                    sign = 1 - 2 * ((B @ B[z]) & 1)
                    w = sign * s[idx ^ u]; lam = w[x0] / s[x0]; eta = int(np.rint((theta * lam).real))
                    PM = (M - eta * theta * (sign[:, None] * M[idx ^ u, :])) / 2
                    killed = int(np.sum(np.sum(np.abs(PM) ** 2, axis=0) < 1e-9))
                    if killed >= 2:
                        kl = [kk for kk in range(r) if np.sum(np.abs(PM[:, kk]) ** 2) < 1e-9]
                        dims = tuple(sorted(int(len(np.flatnonzero(np.abs(M[:, kk]) > TOL))).bit_length() - 1 for kk in kl))
                        double[(uL, uR, killed)] += row["size"]; double_dims[(uL, uR, dims)] += row["size"]
                if not ((uL, uR) == (2, 0) or (uL, uR) == (0, 2)):
                    continue
                typeA_total += 1
                if theta == 1j: theta_imag += 1
                if uL == 2:
                    p, q = [i for i in range(a) if (u >> i) & 1]; cols = [(j, a + j) for j in range(b)]
                    pt = lambda i, j: (1 << i) | (1 << (a + j))
                    fixed = [j for j, _ in cols if pt(p, j) in sset and abs(s[pt(p, j)] - s[pt(q, j)]) < 1e-9]
                    blockcols = [j for j, _ in cols if pt(p, j) in sset]
                else:
                    p, q = [a + j for j in range(b) if (u >> (a + j)) & 1]; cols = [(i, i) for i in range(a)]
                    pt = lambda i, jj: (1 << i) | (1 << jj)
                    fixed = [i for i, _ in cols if pt(i, p) in sset and abs(s[pt(i, p)] - s[pt(i, q)]) < 1e-9]
                    blockcols = [i for i, _ in cols if pt(i, p) in sset]
                Jm_sizes = []
                for z in zs:
                    sign = 1 - 2 * ((B @ B[z]) & 1)
                    w = sign * s[idx ^ u]; lam = w[x0] / s[x0]; eta = int(np.rint((theta * lam).real))
                    c = -eta * theta; zp = (z >> q) & 1
                    Jm = [j for j, bit in cols if abs(1 + c * (-1) ** (zp + ((z >> bit) & 1))) < 1e-9]
                    Jm_sizes.append(len(Jm))
                    if theta == 1.0 and not set(fixed) <= set(Jm): fixed_ok = False
                mn = min(Jm_sizes)
                stats[("L" if uL == 2 else "R", len(blockcols), len(fixed), mn)] += row["size"]
                if mn != len(fixed): stats[("minJ>fixed", "L" if uL == 2 else "R")] += row["size"]
        if krow["best_edges_any"]["edges"] == a * b // 2:
            worst.append((row["orbit"], row["size"], row["dims"], krow["min_Jminus_L"], krow["min_Jminus_R"], krow["max_killed_L"], krow["max_killed_R"]))
    print(f"({a},{b}): typeA Paulis (reps) {typeA_total}, theta imaginary {theta_imag}, fixed subset of J- always: {fixed_ok}")
    print("  (side, |block cols|, |J-fixed|, min|J-| over coset) -> weighted count:")
    for k, v in sorted(stats.items(), key=str): print("   ", k, v)
    print("  double kills (uL,uR,killed) weighted:", sorted(double.items()))
    print("  double kills (uL,uR,dims of killed terms) weighted:", sorted(double_dims.items()))
    print("  decompositions whose best single kill keeps ab/2 edges (orbit,size,dims,minJL,minJR,maxkillL,maxkillR):")
    for w in worst: print("   ", w)

if __name__ == "__main__":
    run(int(sys.argv[1]), int(sys.argv[2]))
