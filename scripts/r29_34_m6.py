#!/usr/bin/env python3
"""Round 29 route 34: referee check of route 31 at M = 6 (and the 0/1 enumeration in general).
Rebuild V from the dumped pieces, recompute Sigma(V) (r29_02_rays), enumerate all 0/1 vectors of V
by exact atom-coordinate solves, their depth in the piece basis, and for the depth-4 ones: explicit
<= 2 + 3 term decompositions (level slices a, b), exactly verified, plus chi(a) >= 2, chi(b) >= 3.
Usage: uv run --with numpy python scripts/r29_34_m6.py attacks/round29-depth/data/r29_31_M6.json
"""
import sys, os, json, itertools, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import GQ, I4, atoms_of, pick_pivot_rows, gq_inverse, gval
from r29_02_rays import sigma_amax_rays
from r29_34_lib import (vadd, ind, is_stab_mult, is_flat, all_flats, rank2_witness, two_term,
                        three_term_flat_lines, span_of)


def gqval(z):
    if z.iszero():
        return None
    D = z.re.denominator * z.im.denominator
    n = (int(z.re * D), int(z.im * D))
    return gval(n) - 2 * ((D & -D).bit_length() - 1)


def zero_one_vectors(states):
    """all nonzero 0/1 vectors of span(states), with exact piece coordinates and depth."""
    M = len(states)
    atom, sig = atoms_of(states)
    U = [a for a in range(len(sig)) if any(e >= 0 for e in sig[a])]
    N = {a: [GQ(0) if e < 0 else GQ(*I4[e]) for e in sig[a]] for a in U}
    rows = [N[a] for a in U]
    piv = pick_pivot_rows(rows)
    assert len(piv) == M, "pieces dependent"
    Pinv = gq_inverse([rows[i] for i in piv])
    out = []
    for bits in itertools.product((0, 1), repeat=len(U)):
        if not any(bits):
            continue
        tv = dict(zip(U, bits))
        c = [sum((Pinv[l][j] * GQ(tv[U[piv[j]]]) for j in range(M)), GQ(0)) for l in range(M)]
        ok = all((sum((N[a][l] * c[l] for l in range(M)), GQ(0)) - GQ(tv[a])).iszero() for a in U)
        if not ok:
            continue
        vals = [gqval(z) for z in c if not z.iszero()]
        depth = max(0, -min(vals))
        supp = sorted(x for x in range(len(atom)) if tv.get(atom[x], 0) == 1)
        out.append((supp, depth))
    return out


def decompose_slices(supp, m, FL):
    a = frozenset(x for x in supp if x >> m == 0)
    b = frozenset(x & ((1 << m) - 1) for x in supp if x >> m == 1)
    da = two_term(ind(a), FL)
    db = two_term(ind(b), FL)
    if db is None:
        db = three_term_flat_lines(b, FL)
    lift = lambda v, k: {x | (k << m): c for x, c in v.items()}
    terms = [lift(v, 0) for v in da] + [lift(v, 1) for v in db]
    return a, b, terms


def dirs(P):
    P = sorted(P)
    return span_of([p ^ P[0] for p in P])


if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    for inst in data:
        m, M, states = inst["m"], inst["M"], inst["states"]
        mask = (1 << m) - 1
        rs = sigma_amax_rays(states)
        vecs = zero_one_vectors(states)
        deep = [(s, e) for s, e in vecs if e == max(e for _, e in vecs)]
        dump = sorted(tuple(v["support"]) for v in inst["vectors"] if v["ub"] >= M)
        nf = lambda s: (lambda a: bool(a) and not is_flat(a))([x for x in s if x >> m == 0])
        same = sorted(tuple(s) for s, _ in deep if nf(s)) == dump
        print("  depth-max vectors with non-flat level-0 slice: %d; route 31 list: %d" % (
            sum(1 for s, _ in deep if nf(s)), len(dump)))
        print("trial %d M=%d |Sigma|=%d amax=%s: %d nonzero 0/1 vectors, depths %s; %d of max depth"
              " (= route 31 not-excluded list: %s)" % (inst["trial"], M, rs["nsigma"], rs["amax"],
              len(vecs), sorted({e for _, e in vecs}), len(deep), same))
        # leaf structure: pieces 2, 3 = protrusions B_F (F at level 0, T at level 1)
        T = [frozenset(x & mask for x in range(len(states[0])) if states[j][x] >= 0 and x >> m)
             for j in (2, 3)]
        F = [frozenset(x for x in range(len(states[0])) if states[j][x] >= 0 and not x >> m)
             for j in (2, 3)]
        K = dirs(F[0]) & dirs(F[1])
        print("  |F|=%s |T|=%s, T_j = F_j + c_j: %s, dim(dir T1 & dir T2) = %d" % (
            [len(f) for f in F], [len(t) for t in T], [dirs(F[j]) == dirs(T[j]) for j in (0, 1)],
            len(K).bit_length() - 1))
        FL = all_flats(m)
        worst = 0
        for supp, e in deep:
            a, b, terms = decompose_slices(supp, m, FL)
            t = ind(supp)
            ok_sum = vadd(t, *[{x: (-c[0], -c[1]) for x, c in w.items()} for w in terms]) == {}
            ok_st = all(is_stab_mult(w) for w in terms)
            ra = "a empty" if not a else "a flat" if is_flat(a) else rank2_witness(a, FL)
            rb = None if is_flat(b) else rank2_witness(b, FL)
            Ys = [frozenset(b & Tj) for Tj in T]
            sig = [(lambda Y: (Y[0] ^ Y[1] ^ Y[2] ^ Y[3]) if len(Y) == 4 else None)(sorted(Y))
                   for Y in Ys]
            dfree = [d for d in K if d and d not in sig]
            worst = max(worst, len(terms))
            print("  |a|=%d a: %s | |b|=%d flat %s, rank-2 witness %s; Y sizes %s,"
                  " frames %s, free common dirs %d | %d terms, sum ok %s, all stabilizer %s" % (
                      len(a), ra, len(b), is_flat(b), rb, [len(Y) for Y in Ys],
                      [Y and not is_flat(Y) for Y in Ys], len(dfree), len(terms), ok_sum, ok_st))
        print("  max terms over depth-%d vectors: %d (M - 1 = %d)" % (deep[0][1], worst, M - 1),
              flush=True)
