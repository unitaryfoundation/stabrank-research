"""nc4_tiles.py (round 52, NC4): block-sieve tiles for the layer constants c*_k.

A tile is a k-uniform hypergraph H with an exact decomposition of 1_H; by S0309,
c*_k <= (number of terms)/|H|.  Star tiles: coordinates = edges of a (multi)graph or
hypergraph Gamma, blocks B_v = edges at v (size k+4), sieve pair on each block
(S34132-type: 1_{x in 2^B, |x| = k mod 4} = 1_{binom(B,k)} + |1_B>), and cleaners for
the junk points j_v = 1_{B_v}, computed in the span of the junk (nc4_anneal).

Commands:
  build                      exact hand tiles (2xK6, K8-M chain, hexad) -> records
  target NAME                write the junk target of a star family for nc4_anneal
  lift NAME HITFILE          exact solve of an annealer hit, lift to the tile, verify
"""
import sys, json, os
from fractions import Fraction as Fr
from itertools import combinations
import nc4_lib as L

HERE = os.path.dirname(os.path.abspath(__file__))
REC = os.path.join(HERE, "nc4_records")


def sieve_pair(B, k):
    """two compact terms and coefficients with sum = 1_{x in 2^B, |x| = k (mod 4)}.
    Flat: vectors in 2^B of parity k; values 1 and i^{|x|}; coefficients 1/2, i^{-k}/2."""
    B = sorted(B)
    pts = [0]
    for b in B:
        pts += [x | (1 << b) for x in pts]
    pts = [x for x in pts if L.pc(x) % 2 == k % 2]
    v1 = {x: (1, 0) for x in pts}
    v2 = {x: L.UNIT[L.pc(x) % 4] for x in pts}
    t1, t2 = L.stab_form(v1), L.stab_form(v2)
    w = L.UNIT[(-k) % 4]
    c1 = (Fr(1, 2), Fr(0))
    u2 = v2[t2["a0"]]                      # build() normalises the value at a0 to 1
    c2 = L.gmul((Fr(w[0], 2), Fr(w[1], 2)), u2)
    return [t1, t2], [c1, c2]


def plane_term(points, values):
    """compact stabilizer term with the given +-1 values on 4 points with zero sum."""
    assert len(set(points)) == 4 and points[0] ^ points[1] ^ points[2] ^ points[3] == 0
    v = {p: (val, 0) for p, val in zip(points, values)}
    t = L.stab_form(v)                     # build(t) is v / v[a0]
    return t, (Fr(v[t["a0"]][0]), Fr(0))


def stars(edges, nv):
    """blocks B_v = indices of the (hyper)edges containing v."""
    return [[c for c, e in enumerate(edges) if v in e] for v in range(nv)]


def layer_of(blocks, k):
    H = set()
    for B in blocks:
        for T in combinations(sorted(B), k):
            H.add(sum(1 << c for c in T))
    return H


def check_tile(name, ncoord, k, blocks, cterms, ccoeffs, note):
    """assemble sieve pairs + cleaners, verify exactly against 1_H, save."""
    H = layer_of(blocks, k)
    assert len(H) == sum(len(list(combinations(B, k))) for B in blocks), "blocks share a k-set"
    terms, coeffs = [], []
    for B in blocks:
        t, c = sieve_pair(B, k); terms += t; coeffs += c
    terms += cterms; coeffs += ccoeffs
    target = {x: (1, 0) for x in H}
    ok = L.check_identity([L.build(t) for t in terms], coeffs, target)
    r = len(terms)
    print(f"{name}: k={k} coords={ncoord} |H|={len(H)} terms={r} ratio={Fr(r, len(H))}"
          f" = {r / len(H):.6f} exact identity: {ok}")
    if ok:
        os.makedirs(REC, exist_ok=True)
        L.save_decomp(os.path.join(REC, f"{name}.json"), ncoord, f"1_H, k={k}, |H|={len(H)}",
                      terms, coeffs, note)
    return ok, r, len(H)


def junk(blocks):
    return [sum(1 << c for c in B) for B in blocks]


def chain_cleaners(J, signs_last=-1):
    """planes {J0,J1,J2,l1}, {J3,J4,l1,l2}, ..., last {.., .., .., l} for a zero-sum list J
    of length 2t+2; values -1 on junk, links cancel.  Returns terms, coeffs."""
    assert len(J) % 2 == 0 and len(J) >= 6
    x = 0
    for j in J:
        x ^= j
    assert x == 0
    terms, coeffs = [], []
    l = J[0] ^ J[1] ^ J[2]
    t, c = plane_term([J[0], J[1], J[2], l], [-1, -1, -1, 1]); terms.append(t); coeffs.append(c)
    i = 3
    while len(J) - i > 3:
        l2 = J[i] ^ J[i + 1] ^ l
        t, c = plane_term([J[i], J[i + 1], l, l2], [-1, -1, -1, 1]); terms.append(t); coeffs.append(c)
        l, i = l2, i + 2
    assert J[i] ^ J[i + 1] ^ J[i + 2] == l
    t, c = plane_term([J[i], J[i + 1], J[i + 2], l], [-1, -1, -1, -1]); terms.append(t); coeffs.append(c)
    return terms, coeffs


def circulant(m, jumps):
    E = set()
    for v in range(m):
        for s in jumps:
            E.add(tuple(sorted((v, (v + s) % m))))
    return sorted(E)


def build_hand():
    # (1) two disjoint K_6, one 2-point cleaner: c*_2 <= 1/6
    blocks = [list(range(6)), list(range(6, 12))]
    J = junk(blocks)
    t = L.stab_form({J[0]: (-1, 0), J[1]: (-1, 0)})
    check_tile("k2_two_K6", 12, 2, blocks, [t], [(Fr(-1), Fr(0))],
               "two disjoint K_6 (k=2): sieve pairs + one line cleaner")
    # (2) stars of K_8 minus a perfect matching, chain of three planes: c*_2 <= 19/120
    edges = [e for e in combinations(range(8), 2) if e not in [(0, 1), (2, 3), (4, 5), (6, 7)]]
    blocks = stars(edges, 8)
    ct, cc = chain_cleaners(junk(blocks))
    check_tile("k2_K8minusM_chain", len(edges), 2, blocks, ct, cc,
               "coordinates = 24 edges of K_8 - M; blocks = 8 vertex stars (6-sets, pairwise <= 1);"
               " junk = 8 star vectors (zero sum) cleaned by a chain of 3 planes")
    # (3) the hexad tile of S34761 (k=3), re-verified: c*_3 <= 1/15
    edges = list(combinations(range(6), 2)) + [tuple(sorted((a, (a + 1) % 6))) for a in range(6)]
    blocks = stars(edges, 6)
    ct, cc = chain_cleaners(junk(blocks))
    check_tile("k3_hexad_S34761", len(edges), 3, blocks, ct, cc,
               "S34761 hexad tile: K_6 + C_6 stars, 6 sieve pairs + 2 planes sharing a link")


def pg32_lines():
    pts = list(range(1, 16))
    return [tuple(sorted((a, b, a ^ b))) for a, b in combinations(pts, 2) if a < b < (a ^ b)]


def family(name):
    """(k, ncoord, blocks) of a named star family."""
    if name.startswith("c") and "_" in name:          # c<m>_k<k>: star scheme on m vertices
        m, k = int(name[1:].split("_")[0]), int(name.split("_k")[1])
        if k == 2:
            edges = circulant(m, [1, 2, 3])
        elif m == 6:
            edges = list(combinations(range(6), 2)) + [tuple(sorted((a, (a + 1) % 6))) for a in range(6)]
        else:
            edges = circulant(m, [1, 2, 3, m // 2])
        assert all(sum(v in e for e in edges) == k + 4 for v in range(m))
        return k, len(edges), stars(edges, m)
    if name == "pg32":                                 # k=3: lines of PG(3,2), stars of points
        lines = pg32_lines()
        return 3, len(lines), [[c for c, l in enumerate(lines) if p in l] for p in range(1, 16)]
    if name == "pg32r":                                # k=2: PG(3,2) minus the point 15
        lines = [l for l in pg32_lines() if 15 not in l]
        return 2, len(lines), [[c for c, l in enumerate(lines) if p in l] for p in range(1, 15)]
    if name == "pg32s":                                # k=2: PG(3,2) minus a Desarguesian spread
        spread = spread16()
        lines = [l for l in pg32_lines() if l not in spread]
        return 2, len(lines), [[c for c, l in enumerate(lines) if p in l] for p in range(1, 16)]
    raise ValueError(name)


def gf16_mul(a, b):
    r = 0
    for i in range(4):
        if (b >> i) & 1:
            r ^= a << i
    for i in (7, 6, 5, 4):                             # reduce mod x^4 + x + 1
        if (r >> i) & 1:
            r ^= 0b10011 << (i - 4)
    return r


def spread16():
    w = 1
    for _ in range(5):
        w = gf16_mul(w, 2)                             # w = g^5, a cube root of unity
    S = set()
    for x in range(1, 16):
        l = tuple(sorted((x, gf16_mul(w, x), gf16_mul(gf16_mul(w, w), x))))
        assert l[0] ^ l[1] == l[2]
        S.add(l)
    assert len(S) == 5
    return S


def reduced(J):
    """coordinates for the span of J: basis list (original ints) and par.  If some
    functional is 1 on all of J (weight parity), pick a basis with that functional 1
    on every basis vector, so J is odd in reduced coordinates (par = 1); else par = 2."""
    basis = []                                # a maximal independent subset of J
    for j in J:
        if len(L.f2_basis(basis + [j])) > len(basis):
            basis.append(j)
    # the functional psi with psi(b) = 1 on the basis is 1 on all of J iff J has no
    # odd-size zero-sum subset; then J is odd in these coordinates
    par = 1 if all(L.pc(coords_of(j, basis)) % 2 == 1 for j in J) else 2
    return basis, par


def coords_of(x, basis):
    """reduced coordinates y with x = sum y_i basis_i (exact, by elimination)."""
    piv = {}                                  # leading bit -> (vector, tag)
    for i, b in enumerate(basis):
        v, t = b, 1 << i
        while v and (v.bit_length() - 1) in piv:
            pv, pt = piv[v.bit_length() - 1]
            v ^= pv; t ^= pt
        assert v, "basis dependent"
        piv[v.bit_length() - 1] = (v, t)
    y = 0
    while x:
        p = x.bit_length() - 1
        assert p in piv, "x not in span"
        x ^= piv[p][0]; y ^= piv[p][1]
    return y


TGT = os.path.join(HERE, "nc4_targets")


def write_target(name):
    k, ncoord, blocks = family(name)
    J = junk(blocks)
    assert len(layer_of(blocks, k)) == sum(len(list(combinations(B, k))) for B in blocks)
    basis, par = reduced(J)
    Y = [coords_of(j, basis) for j in J]
    os.makedirs(TGT, exist_ok=True)
    with open(os.path.join(TGT, name + ".txt"), "w") as f:
        for y in Y:
            f.write(f"{y} 1 0\n")
    meta = {"name": name, "k": k, "ncoord": ncoord, "n": len(basis), "par": par,
            "basis": basis, "Y": Y, "blocks": blocks}
    json.dump(meta, open(os.path.join(TGT, name + ".json"), "w"))
    H = sum(len(list(combinations(B, k))) for B in blocks)
    print(f"{name}: k={k} coords={ncoord} blocks={len(blocks)} |H|={H} junk={len(J)}"
          f" span dim={len(basis)} par={par}; tile beats ratio R iff cleaners <= "
          f"{H}/R - {2 * len(blocks)}")


def lift(name, hitfile):
    meta = json.load(open(os.path.join(TGT, name + ".json")))
    n, par, vecs = L.parse_hit(hitfile)
    assert n == meta["n"]
    cols = [L.build(L.stab_form(v)) for v in vecs]
    target = {y: (1, 0) for y in meta["Y"]}
    sol = L.solve_exact(cols, target)
    if sol is None:
        print("no exact solution"); return
    Jidx, c = sol
    basis = meta["basis"]

    def M(y):
        x = 0
        for i, b in enumerate(basis):
            if (y >> i) & 1:
                x ^= b
        return x
    cterms, ccoeffs = [], []
    for j, cj in zip(Jidx, c):
        t = L.stab_form(vecs[j])
        cterms.append({"a0": M(t["a0"]), "gens": [M(g) for g in t["gens"]], "L": t["L"], "Q": t["Q"]})
        u = vecs[j][t["a0"]]                  # vecs[j] = u * build(t); cols[j] = build(t)
        ccoeffs.append((-cj[0], -cj[1]))
    print(f"junk rank <= {len(Jidx)} (exact, reduced coordinates)")
    check_tile(f"{name}_c{len(Jidx)}", meta["ncoord"], meta["k"], meta["blocks"], cterms, ccoeffs,
               f"star family {name}; junk cleaned by {len(Jidx)} terms from {os.path.basename(hitfile)}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "build":
        build_hand()
    elif cmd == "target":
        for nm in sys.argv[2:]:
            write_target(nm)
    elif cmd == "lift":
        lift(sys.argv[2], sys.argv[3])
