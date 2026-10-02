"""R15 (round 7).  Generalised sieve+merge graph tiles, arbitrary junk size.

Family (Lemma M of round 6, generalised).  A = a flat in F_2^v with A = hull(A n W_2);
Q a quadratic on A, T = {Q=1}; E_1 = T n W_2 (the tile's "sieve" edges), J = T \\ W_2 (junk).
Merge terms: flats S_1,..,S_k with J = J_1 u .. u J_k, J_i <= S_i, S_i \\ J_i <= W_2 \\ T,
and 1_{J_i} of algebraic degree <= 2 on S_i.  Then

    1_E = (1/2) 1_A - (1/2)(-1)^Q 1_A + sum_i [ 1_{S_i \\ J_i} - 1_{J_i} ],
    E = E_1 u (u_i S_i \\ J_i),   chi(1_E) <= 2 + k,   |E| = |E_1| + sum_i (|S_i| - |J_i|).

k=1 is the rank-3 family (record T1: |E|=16, eff 16/3).  k=2 is rank 4 (needs |E| >= 22 to beat).

The flats A are the *flat-closed* ones with the most weight-2 points: hull(K_p) = V_even(p)
(dim p-1, C(p,2) edges) and hull(K_{a,b}) = {x : |x_L| odd, |x_R| odd} (dim a+b-2, ab edges).
Quadratics are enumerated by imposing Q=1 on E(H) minus a dropped set D (|D| <= kappa) and
Q=0 on D, then running over the whole affine solution space.

usage: uv run --with numpy python -u scripts/r15_merge.py --v 11 --kind Kp --p 7 --kappa 2 \
           --jmax 24 --mine 17 [--rank4]
"""
import argparse, itertools, sys, time
import numpy as np


# ---------------------------------------------------------------- GF(2) tools
def nullspace_aug(M, rhs):
    """Solve M c = rhs over GF(2).  Returns (particular, list of homogeneous basis vectors) or None."""
    M = np.array(M, dtype=np.uint8)
    rhs = np.array(rhs, dtype=np.uint8)
    m, n = M.shape
    A = np.concatenate([M, rhs[:, None]], axis=1)
    piv = []
    r = 0
    for c in range(n):
        rows = np.flatnonzero(A[r:, c])
        if len(rows) == 0:
            continue
        i = r + rows[0]
        if i != r:
            A[[r, i]] = A[[i, r]]
        sel = np.flatnonzero(A[:, c])
        sel = sel[sel != r]
        if len(sel):
            A[sel] ^= A[r]
        piv.append(c)
        r += 1
        if r == m:
            break
    # inconsistency
    for i in range(r, m):
        if A[i, n] == 1 and not A[i, :n].any():
            return None
    part = np.zeros(n, np.uint8)
    for i, c in enumerate(piv):
        part[c] = A[i, n]
    free = [c for c in range(n) if c not in piv]
    hom = []
    for f in free:
        h = np.zeros(n, np.uint8)
        h[f] = 1
        for i, c in enumerate(piv):
            h[c] = A[i, f]
        hom.append(h)
    return part, hom


def anf_degree(f):
    """Algebraic degree of a boolean function given as a length-2^s array over {0,1}."""
    f = np.array(f, dtype=np.uint8).copy()
    s = int(np.log2(len(f)))
    for i in range(s):
        step = 1 << i
        idx = np.arange(len(f))
        mask = (idx >> i) & 1 == 1
        f[mask] ^= f[idx[mask] - step]
    deg = -1
    for z in np.flatnonzero(f):
        deg = max(deg, bin(int(z)).count("1"))
    return deg


def popc(x):
    return bin(int(x)).count("1")


# ---------------------------------------------------------------- flats
def flat_Kp(p):
    """V_even(p): base 0, basis e_i+e_{p-1}."""
    basis = [(1 << i) | (1 << (p - 1)) for i in range(p - 1)]
    return 0, basis


def flat_Kab(a, b):
    """{x : |x_L| odd, |x_R| odd}, L={0..a-1}, R={a..a+b-1}.  Base e_0+e_a."""
    base = (1 << 0) | (1 << a)
    basis = [(1 << 0) | (1 << i) for i in range(1, a)] + \
            [(1 << a) | (1 << (a + j)) for j in range(1, b)]
    return base, basis


def flat_points(base, basis):
    d = len(basis)
    pts = np.zeros(1 << d, dtype=np.int64)
    for y in range(1 << d):
        x = base
        for i in range(d):
            if (y >> i) & 1:
                x ^= basis[i]
        pts[y] = x
    return pts


def monomials(d):
    """(2^d, N) GF(2) matrix of 1, y_i, y_i y_j."""
    cols = [np.ones(1 << d, np.uint8)]
    y = np.arange(1 << d)
    bits = [((y >> i) & 1).astype(np.uint8) for i in range(d)]
    for i in range(d):
        cols.append(bits[i])
    for i in range(d):
        for j in range(i + 1, d):
            cols.append(bits[i] & bits[j])
    return np.stack(cols, axis=1)


# ---------------------------------------------------------------- merge search
def hull_of(points):
    """Affine hull of a set of ints: (base, basis of direction space, all points)."""
    pts = sorted(set(int(p) for p in points))
    base = pts[0]
    dirs = []
    for p in pts[1:]:
        u = p ^ base
        for g in dirs:
            u = min(u, u ^ g)
        if u:
            dirs.append(u)
            dirs.sort(reverse=True)
            # re-reduce
            red = []
            for g in sorted(dirs, reverse=True):
                for h in red:
                    g = min(g, g ^ h)
                if g:
                    red.append(g)
            dirs = sorted(red, reverse=True)
    allp = [base]
    for g in dirs:
        allp = allp + [x ^ g for x in allp]
    return base, dirs, allp


def span(dirs):
    out = [0]
    for g in dirs:
        out = out + [x ^ g for x in out]
    return out


def best_merge_one(J, Tset, W2set, maxdim=8):
    """Best single merge flat S for junk set J.  Returns (bonus, S_points, extra_edges) or None."""
    if not J:
        return 0, [], []
    Jset = set(int(x) for x in J)
    base, dirs, Hpts = hull_of(J)
    for x in Hpts:
        if x not in Jset and (x not in W2set or x in Tset):
            return None
    dH = span(dirs)
    # degree check on the hull itself
    def deg_ok(Spts_by_coord):
        f = np.array([1 if x in Jset else 0 for x in Spts_by_coord], dtype=np.uint8)
        return anf_degree(f) <= 2
    Hcoord = [base]
    for g in dirs:
        Hcoord = Hcoord + [x ^ g for x in Hcoord]
    best = None
    if deg_ok(Hcoord):
        best = (len(Hpts) - len(Jset), list(Hpts), [x for x in Hpts if x not in Jset])
    # candidate extension directions
    cands = []
    for w in W2set:
        t = base ^ w
        if t == 0 or t in dH:
            continue
        ok = True
        for x in Hpts:
            y = x ^ t
            if y not in W2set or y in Tset or y in Jset:
                ok = False
                break
        if ok:
            cands.append(t)
    cands = sorted(set(cands))
    # subspaces U inside cands u {0}
    cs = set(cands)
    found = [[c] for c in cands]
    layers = [found]
    for _ in range(3):
        nxt = []
        for bl in layers[-1]:
            hi = max(bl)
            sp = span(bl)
            for c in cands:
                if c <= hi:
                    continue
                newsp = [c ^ x for x in sp]
                if all((z in cs) for z in newsp):
                    nxt.append(bl + [c])
        if not nxt:
            break
        layers.append(nxt)
    for lay in layers:
        for bl in lay:
            U = span(bl)
            Scoord = list(Hcoord)
            for u in bl:
                Scoord = Scoord + [x ^ u for x in Scoord]
            Spts = set(Scoord)
            if len(Spts) != len(Hpts) * len(U):
                continue
            if not deg_ok(Scoord):
                continue
            bonus = len(Spts) - len(Jset)
            if best is None or bonus > best[0]:
                best = (bonus, sorted(Spts), sorted(x for x in Spts if x not in Jset))
    return best


def best_merge_two(J, Tset, W2set):
    """Best pair of merge flats: partition J = J1 u J2 (both nonempty)."""
    J = sorted(set(int(x) for x in J))
    n = len(J)
    if n < 2 or n > 20:
        return None
    best = None
    for mask in range(1, (1 << (n - 1))):
        J1 = [J[i] for i in range(n) if (mask >> i) & 1] + []
        J2 = [J[i] for i in range(n) if not ((mask >> i) & 1)]
        if not J1 or not J2:
            continue
        r1 = best_merge_one(J1, Tset, W2set)
        if r1 is None:
            continue
        r2 = best_merge_one(J2, Tset, W2set)
        if r2 is None:
            continue
        f1, f2 = set(r1[2]), set(r2[2])
        if f1 & f2:
            continue
        tot = r1[0] + r2[0]
        if best is None or tot > best[0]:
            best = (tot, r1, r2)
    return best


# ---------------------------------------------------------------- main sweep
def run(v, base, basis, label, kappa, jmax, mine, rank4, kmax, chunk=8192):
    d = len(basis)
    pts = flat_points(base, basis)
    N = 1 + d + d * (d - 1) // 2
    Mon = monomials(d)
    pc = np.array([popc(int(x)) for x in pts])
    W2idx = np.flatnonzero(pc == 2)
    Zidx = np.flatnonzero(pc != 2)
    W2set = set(int((1 << i) | (1 << j)) for i in range(v) for j in range(i + 1, v))
    nE = len(W2idx)
    print(f"[{label}] dim A = {d}, |A| = {1<<d}, |A n W2| = {nE}, quadratic space dim {N}", flush=True)
    results = []
    t0 = time.time()
    for nd in range(0, kappa + 1):
        if nE - nd + 21 < mine:
            break
        for D in itertools.combinations(range(nE), nd):
            keep = [i for i in range(nE) if i not in set(D)]
            rows = np.concatenate([Mon[W2idx[keep]], Mon[W2idx[list(D)]]]) if nd else Mon[W2idx]
            rhs = np.concatenate([np.ones(len(keep), np.uint8), np.zeros(nd, np.uint8)])
            sol = nullspace_aug(rows, rhs)
            if sol is None:
                continue
            part, hom = sol
            k = len(hom)
            if k > kmax:
                print(f"  skip drop={D}: free dim {k} > {kmax}", flush=True)
                continue
            bv = (Mon @ part) % 2
            Hb = np.stack(hom).astype(np.uint8) if k else np.zeros((0, N), np.uint8)
            hv = ((Mon @ Hb.T) % 2).astype(np.uint8) if k else None
            nE1 = len(keep)
            total_codes = 1 << k
            for c0 in range(0, total_codes, chunk):
                c1 = min(total_codes, c0 + chunk)
                codes = np.arange(c0, c1)
                if k:
                    sel = ((codes[:, None] >> np.arange(k)[None, :]) & 1).astype(np.uint8)
                    vals = (bv[None, :] + sel @ hv.T) % 2
                else:
                    vals = bv[None, :].copy()
                jcount = vals[:, Zidx].sum(axis=1)
                good = np.flatnonzero((jcount <= jmax) & (jcount >= 0))
                for gi in good:
                    val = vals[gi]
                    Jpts = [int(pts[z]) for z in Zidx if val[z]]
                    Tpts = set(int(pts[z]) for z in np.flatnonzero(val))
                    if len(Jpts) == 0:
                        if nE1 >= mine:
                            results.append((nE1, nE1, 0, 0, 2, label, []))
                        continue
                    r1 = best_merge_one(Jpts, Tpts, W2set)
                    if r1 is not None and nE1 + r1[0] >= mine:
                        results.append((nE1 + r1[0], nE1, len(Jpts), r1[0], 3, label, r1[2]))
                    if rank4:
                        r2 = best_merge_two(Jpts, Tpts, W2set)
                        if r2 is not None and nE1 + r2[0] >= mine:
                            results.append((nE1 + r2[0], nE1, len(Jpts), r2[0], 4, label,
                                            r2[1][2] + r2[2][2]))
    results.sort(key=lambda t: (-(t[0] / t[4]), -t[0]))
    print(f"[{label}] {len(results)} tiles with |E| >= {mine}   [{time.time()-t0:.0f}s]", flush=True)
    seen = set()
    shown = 0
    for t in results:
        key = (t[0], t[4], t[2])
        if key in seen:
            continue
        seen.add(key)
        print(f"  |E|={t[0]} rank<={t[4]} eff={t[0]/t[4]:.4f} |E1|={t[1]} |J|={t[2]} bonus={t[3]} "
              f"fresh={[bin(x) for x in t[6]]}", flush=True)
        shown += 1
        if shown >= 12:
            break
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--v", type=int, default=11)
    ap.add_argument("--kind", default="Kp")
    ap.add_argument("--p", type=int, default=7)
    ap.add_argument("--a", type=int, default=4)
    ap.add_argument("--b", type=int, default=4)
    ap.add_argument("--kappa", type=int, default=2)
    ap.add_argument("--jmax", type=int, default=24)
    ap.add_argument("--mine", type=int, default=17)
    ap.add_argument("--kmax", type=int, default=16)
    ap.add_argument("--rank4", action="store_true")
    a = ap.parse_args()
    if a.kind == "Kp":
        base, basis = flat_Kp(a.p)
        label = f"K{a.p}"
    else:
        base, basis = flat_Kab(a.a, a.b)
        label = f"K{a.a},{a.b}"
    print(f"universe v={a.v} qubits; largest array ~ {8192*(1<<len(basis))/1e6:.1f} MB", flush=True)
    run(a.v, base, basis, label, a.kappa, a.jmax, a.mine, a.rank4, a.kmax)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
