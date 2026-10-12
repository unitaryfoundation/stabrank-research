#!/usr/bin/env python3
"""Round 30 route 17: dual-hyperoval exact 2-covers.  For an o-polynomial f on GF(q), q = 2^e,
H = {(1,t,f(t))} + {(0,1,0),(0,0,1)}; for P0 in H the q+1 lines P^perp (P in H, P != P0) of the
affine plane {Q : P0.Q = 1} = AG(2,q) = F_2^{2e} form an exact 2-cover of U (points on two lines).
Prints: o-polynomial check, exactness, |U|, F2 degree of 1_U, and for every F_q parallel class the
line sections U cap M (how many are flats, sum of their rho_2 = a column upper bound).
Usage: r30_17_hyper.py E NAME [P0INDEX|all] [--rho R]   (NAME: reg tr<i> segre glynn1 glynn2 payne
cherowitzo ls)"""
import sys
from r30_17_lib import gmul, gpow, ginv, f2_degree, is_flat_mask, check_exact_cover, rho2_exact


def opoly(e, name):
    q = 1 << e
    s = 1 << ((e + 1) // 2)
    terms = {"reg": [2], "segre": [6], "glynn1": [3 * s + 4], "cherowitzo": [s, s + 2, 3 * s + 4]}
    if name.startswith("tr"):
        terms[name] = [1 << int(name[2:])]
    if name == "glynn2":
        g = 1 << ((3 * e + 1) // 4) if e % 4 == 1 else 1 << ((e + 1) // 4)
        terms[name] = [s + g]
    if name == "payne":
        i6 = pow(6, -1, q - 1)
        terms[name] = [i6 % (q - 1), 3 * i6 % (q - 1), 5 * i6 % (q - 1)]
    if name == "ls":  # Lunelli-Sce, q = 16, eta^4 = eta + 1 (MOD[4]); eta = 2
        assert e == 4
        c = {12: 0, 10: 0, 8: 11, 6: 0, 4: 2, 2: 9}
        return [0] + [_ls(t, c, e) for t in range(1, q)]
    return [0] + [_sum(gpow(t, k, e) for k in terms[name]) for t in range(1, q)]


def _sum(it):
    r = 0
    for v in it:
        r ^= v
    return r


def _ls(t, c, e):
    return _sum(gmul(gpow(2, c[k], e), gpow(t, k, e), e) for k in c)


def is_opoly(f, e):
    q = 1 << e
    if sorted(f) != list(range(q)):
        return False
    for s in range(q):
        sl = set()
        for t in range(q):
            if t != s:
                sl.add(gmul(f[t] ^ f[s], ginv(t ^ s, e), e))
        if len(sl) != q - 1:
            return False
    return True


def dot(P, Q, e):
    return gmul(P[0], Q[0], e) ^ gmul(P[1], Q[1], e) ^ gmul(P[2], Q[2], e)


def cover(f, e, i0):
    """pieces (bitmasks over F_2^{2e}, index alpha + q*beta), plus the affine chart (Q0, u, v)."""
    q = 1 << e
    H = [(1, t, f[t]) for t in range(q)] + [(0, 1, 0), (0, 0, 1)]
    P0 = H[i0]
    k = next(j for j in range(3) if P0[j])
    Q0 = [0, 0, 0]
    Q0[k] = ginv(P0[k], e)
    others = [j for j in range(3) if j != k]
    basis = []
    for j in others:  # u_j = e_j - (P0_j / P0_k) e_k  lies in P0^perp
        w = [0, 0, 0]
        w[j] = 1
        w[k] = gmul(P0[j], ginv(P0[k], e), e)
        basis.append(w)
    u, v = basis
    pieces = []
    for P in H:
        if P == P0:
            continue
        m = 0
        for a in range(q):
            for b in range(q):
                Q = [Q0[j] ^ gmul(a, u[j], e) ^ gmul(b, v[j], e) for j in range(3)]
                if dot(P, Q, e) == 0:
                    m |= 1 << (a + q * b)
        pieces.append(m)
    return pieces


def sections(U, e):
    """for each F_q direction w: list of section masks (in gamma coordinates) of the q lines."""
    q = 1 << e
    dirs = [(1, m) for m in range(q)] + [(0, 1)]
    out = []
    for wa, wb in dirs:
        seen, secs = set(), []
        for a in range(q):
            for b in range(q):
                line = [(a ^ gmul(g, wa, e)) + q * (b ^ gmul(g, wb, e)) for g in range(q)]
                key = min(line)
                if key in seen:
                    continue
                seen.add(key)
                secs.append(sum(1 << g for g in range(q) if (U >> line[g]) & 1))
        out.append(((wa, wb), secs))
    return out


def main(argv):
    import r30_17_lib as L
    e, name = int(argv[0]), argv[1]
    if name == "ls2":
        L.MOD[4] = 0b11001
        name = "ls"
    sel = argv[2] if len(argv) > 2 and not argv[2].startswith("--") else "all"
    rho = int(argv[argv.index("--rho") + 1]) if "--rho" in argv else 0
    q = 1 << e
    f = opoly(e, name)
    ok = is_opoly(f, e)
    print("e=%d q=%d %s: o-polynomial %s" % (e, q, argv[1], ok), flush=True)
    if not ok:
        return
    cache = {}
    for i0 in (range(q + 2) if sel == "all" else [int(sel)]):
        pieces = cover(f, e, i0)
        U = check_exact_cover(pieces)
        assert U is not None and all(bin(m).count("1") == q for m in pieces)
        vals = [(U >> x) & 1 for x in range(q * q)]
        deg = f2_degree(vals, 2 * e)
        line = "P0=%d: K=%d |U|=%d deg=%d |" % (i0, len(pieces), bin(U).count("1"), deg)
        if "--nosec" in argv:
            secs = sections(U, e)
            nflat = [sum(1 for s in ss if s == 0 or is_flat_mask(s)) for w, ss in secs]
            print(line, "flat sections per class:", nflat, flush=True)
            continue
        secs = sections(U, e)
        best = None
        for w, ss in secs:
            nf = sum(1 for s in ss if s == 0 or is_flat_mask(s))
            tot = 0
            for s in ss:
                if s not in cache:
                    cache[s] = rho2_exact(e, s, 8, 120)[0] if s else 0
                tot += cache[s] if cache[s] is not None else 99
            best = tot if best is None else min(best, tot)
            line += " %d/%d:%d" % (nf, len(ss), tot)
        print(line, "| best column bound %d" % best, flush=True)
        if rho:
            r, st = rho2_exact(2 * e, U, rho, 3600)
            print("   rho_2(1_U) = %s (%s)" % (r, st), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
