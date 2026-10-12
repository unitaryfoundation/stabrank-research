"""Route 35: pi-adic depth data for the known optimal decompositions of T^5, T^6, T^7 and of cat_6, cat_7.
usage: uv run --with numpy python scripts/r29_35_big.py cat|t5|t6|t7
Constructions (all exact): QPG cat_6 = 2(|0^6>-i|1^6>) + (i-1)/2 1_ev + (-1-i)/2 (-1)^{e2} 1_ev (unnormalised);
T^n = cat_n + w C_1 cat_n (Prop 1.2); the contraction recursion S0014 <cat_2|(T^m (x) cat_6) for m = 1,2,3;
the SA rank-9 decomposition of T^7 (attacks/round11-fibre-sa/n7/T7_rank9_exact.json); restrictions.
"""
import sys, json, itertools, collections
from r29_35_lib import *


def e2(x):
    w = popcount(x); return (w * (w - 1) // 2) % 2


def cat6_terms():
    n = 6; N = 64
    s1 = -np.ones(N, dtype=np.int64); s1[0] = 0; s1[63] = 3
    E = np.array([0 if popcount(x) % 2 == 0 else -1 for x in range(N)], dtype=np.int64)
    Kq = np.array([2 * e2(x) if popcount(x) % 2 == 0 else -1 for x in range(N)], dtype=np.int64)
    return [s1, E, Kq]


def C1(s, n):
    """(C_1 s)(x) = (S^dag s)(x ^ hi), qubit 0 = most significant bit."""
    hi = 1 << (n - 1); out = -np.ones(len(s), dtype=np.int64)
    for x in range(len(s)):
        y = x ^ hi
        if s[y] >= 0: out[x] = (s[y] + (3 if y & hi else 0)) % 4
    return out


def gvec(s):
    return [gq_of(int(c)) for c in s]


def unit_code(vec):
    """GQ vector proportional to a stabilizer state -> code array (exact)."""
    nz = [x for x, z in enumerate(vec) if not z.iszero()]
    if not nz: return None
    inv = vec[nz[0]].inv(); out = -np.ones(len(vec), dtype=np.int64)
    for x in nz:
        r = vec[x] * inv
        k = [j for j in range(4) if (r - GQ(*I4[j])).iszero()]
        assert len(k) == 1, "not a mu_4 multiple"
        out[x] = k[0]
    assert is_stabilizer(nz, {x: int(out[x]) for x in nz})
    return out


def contract(v, nv, s, ns):
    """<cat_2| = <00| - i<11| on (last qubit of v, first qubit of s); returns a GQ vector on nv+ns-2 qubits."""
    out = []
    for y in range(1 << (nv - 1)):
        for z in range(1 << (ns - 1)):
            a = gq_of(int(v[2 * y])) * gq_of(int(s[z]))
            b = gq_of(int(v[2 * y + 1])) * gq_of(int(s[(1 << (ns - 1)) + z]))
            out.append(a - GQ(0, 1) * b)
    return out


def restrict(s, n, q, b):
    """restriction x_q = b (qubit q, 0 = MSB) -> n-1 qubits."""
    sh = n - 1 - q; out = []
    for y in range(1 << (n - 1)):
        hi, lo = y >> sh, y & ((1 << sh) - 1)
        out.append(s[(hi << (sh + 1)) | (b << sh) | lo])
    return np.array(out, dtype=np.int64)


def show(label, states, n):
    rep, rays = span_report(states, n)
    keys = ("M", "nrays", "exps", "exps_B", "pres", "pres_pm", "emin", "emin_lat", "emin_latmax", "emin_pm",
            "nbases", "bases_enumerated")
    print(label, {k: rep.get(k) for k in keys}, flush=True)
    return rep


def show_single(label, states, target):
    """Q(i)-rational target (cat): rays, exponents, varpi-depth over all bases of the span."""
    M = len(states)
    r = sigma_and_amax(states, return_sigma=True)
    rays = [full_code(col, r["atom"]) for col in r["sigma"]]
    pres = single_depth(states, target)
    ds = []
    for B in itertools.combinations(range(len(rays)), M):
        sts = [rays[j] for j in B]
        res = single_depth(sts, target)
        if res is None: continue
        ex = smith_exponents([[I4[c] if c >= 0 else (0, 0) for c in s] for s in sts])
        ds.append((res[0], sum(ex) == sum(r["exps"])))
    print(label, dict(M=M, nrays=len(rays), exps=r["exps"], pres=pres, nbases=len(ds),
                      emin=min(d[0] for d in ds), emin_latmax=sorted(set(d[0] for d in ds if d[1]))), flush=True)


def t3_decomps():
    from r29_35_enum3 import rank3_triples
    codes = all_stab(3)
    S = np.array([code_to_complex(s) for s in codes]); S /= np.linalg.norm(S, axis=1)[:, None]
    w = np.exp(1j * np.pi / 4)
    psi = np.array([w ** popcount(x) for x in range(8)]); psi /= np.linalg.norm(psi)
    return [[codes[j] for j in tr] for tr in rank3_triples(S, psi)]


def recursion(dec, m):
    """S0014: terms <cat_2|(t_k (x) s_j) for a decomposition `dec` of T^m -> T^(m+4)."""
    out = []
    for s in cat6_terms():
        for tk in dec:
            u = unit_code(contract(tk, m, s, 6))
            if u is not None: out.append(u)
    return out


def main(mode):
    if mode == "cat":
        c6 = cat6_terms(); tp6, _ = tpm(6)
        show_single("cat_6 QPG (rank 3):", c6, tp6)
        tp7, _ = tpm(7)
        c7 = [np.array([s[x >> 1] if x % 2 == 0 else -1 for x in range(128)], dtype=np.int64) for s in c6]
        c7 += [np.array([-1 if x % 2 == 0 else (C1(s, 6)[x >> 1] + 1) % 4 if C1(s, 6)[x >> 1] >= 0 else -1
                         for x in range(128)], dtype=np.int64) for s in c6]
        show_single("cat_7 = cat_6|0> + i C_1cat_6|1> (rank 6):", c7, tp7)
    if mode == "t6":
        c6 = cat6_terms()
        show("T^6 QPG cat-adapted {s_j, C_1 s_j}:", c6 + [C1(s, 6) for s in c6], 6)
        show("T^6 recursion <cat_2|(T^2 (x) cat_6):", recursion([np.array([0, -1, -1, 1]), np.array([-1, 0, 0, -1])], 2), 6)
    if mode == "t5":
        c6 = cat6_terms(); q6 = c6 + [C1(s, 6) for s in c6]
        show("T^5 recursion <cat_2|(T (x) cat_6):", recursion([np.array([0, -1]), np.array([-1, 0])], 1), 5)
        for q in (0, 1):
            for b in (0, 1):
                show("T^5 restriction of QPG T^6, qubit %d = %d:" % (q, b), [restrict(s, 6, q, b) for s in q6], 5)
        for k, d3 in enumerate(t3_decomps()):
            prod = [np.array([-1 if (a[x >> 2] < 0 or c[x & 3] < 0) else (a[x >> 2] + c[x & 3]) % 4 for x in range(32)])
                    for a in d3 for c in (np.array([0, -1, -1, 1]), np.array([-1, 0, 0, -1]))]
            show("T^5 product T^3[%d] (x) T^2:" % k, prod, 5)
    if mode == "mkt7":
        # embed the round-11 SA decomposition as a data module for the box (no JSON there)
        d = json.load(open("attacks/round11-fibre-sa/n7/T7_rank9_exact.json"))
        terms = [list(zip(t_["support"], t_["phase_exponents"])) for t_ in d["terms"]]
        open("scripts/r29_35_t7data.py", "w").write(
            '"""T7_rank9_exact.json (round 11) terms as (point, phase exponent) lists."""\nTERMS = %r\n' % terms)
        print("wrote scripts/r29_35_t7data.py with", len(terms), "terms")
    if mode == "t7sa":
        from r29_35_t7data import TERMS
        sa = []
        for tl in TERMS:
            s = -np.ones(128, dtype=np.int64)
            for x, e in tl: s[x] = e % 4
            sa.append(s)
        show("T^7 SA rank 9 (round 11):", sa, 7)
    if mode == "t7rec":
        for k, d3 in enumerate(t3_decomps()):
            show("T^7 recursion <cat_2|(T^3[%d] (x) cat_6):" % k, recursion(d3, 3), 7)


if __name__ == "__main__":
    main(sys.argv[1])
