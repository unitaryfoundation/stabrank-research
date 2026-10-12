"""r30_19_lib.py -- round 30 route 19 (referee of route 04): independent lift-in-V machinery.
Chains: route 03 builder via route 50's refereed cell/coordinate code (r29_50_lib).  Own: slice
options, stabilizer test, parity tuple sets (plain meet in the middle), columns W(beta)."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r29_50_lib as lib

MU = [(1, 0), (0, 1), (-1, 0), (0, -1)]
par = lambda v: bin(v).count("1") & 1


def chain(trial, m=4, L=1, seed=1):
    ch = lib.chains(m, L, seed, trial)[-1]
    atoms, L_ = lib.cells(ch)
    P = lib.piece_matrix(ch, atoms)
    w = lib.relation(P)
    rows, Ninv, den = lib.coords(P, w)
    NP, M = 1 << ch["n"], len(ch["states"])
    R = np.array([[0 if s[p] < 0 else lib.GV[int(s[p])][0] for p in range(NP)] for s in ch["states"]])
    for s in ch["states"]:
        assert all(s[p] < 0 or lib.GV[int(s[p])][1] == 0 for p in range(NP))
    apt = -np.ones(NP, dtype=np.int64)
    for a, A in enumerate(atoms):
        for p in A:
            apt[p] = a
    return dict(ch=ch, atoms=atoms, L=L_, w=w, rows=rows, Ninv=Ninv, den=den, NP=NP, M=M, R=R, apt=apt)


def point_vec(C, cr, ci):
    a = C["apt"]
    return np.where(a >= 0, np.asarray(cr)[a], 0), np.where(a >= 0, np.asarray(ci)[a], 0)


def scaled_coords(C, cr, ci):
    """X = den * x (Gaussian integers); asserts sum_l X_l r_l = den c pointwise."""
    Xr = C["Ninv"] @ np.asarray(cr)[C["rows"]]
    Xi = C["Ninv"] @ np.asarray(ci)[C["rows"]]
    pr, pi = point_vec(C, cr, ci)
    assert (Xr @ C["R"] == C["den"] * pr).all() and (Xi @ C["R"] == C["den"] * pi).all()
    return Xr, Xi


def options(C, l):
    """(re, im) arrays (n_opt, NP): row 0 = zero, then mu (-1)^{b.x} r_l(x+a), deduplicated."""
    NP, r = C["NP"], C["R"][l]
    rows, seen = [np.zeros(NP, np.int64)], set()
    ims = [np.zeros(NP, np.int64)]
    for a in range(NP):
        for b in range(NP):
            s = np.array([(1 - 2 * par(b & x)) * r[x ^ a] for x in range(NP)])
            for mr, mi in MU:
                key = (tuple(mr * s), tuple(mi * s))
                if key not in seen:
                    seen.add(key)
                    rows.append(mr * s); ims.append(mi * s)
    return np.array(rows), np.array(ims)


def is_stab(re, im):
    """exact test: entries in {0} u mu_4, affine support, phase i^f with
    f(u) = f0 + sum a_j u_j + 2 sum_{j<k} q_jk u_j u_k (mod 4) at every point of the support."""
    supp = [p for p in range(len(re)) if re[p] or im[p]]
    if not supp or len(supp) & (len(supp) - 1):
        return False
    p0, lead = supp[0], {}
    for p in supp:                       # basis of the direction space (leading-bit elimination)
        d = p ^ p0
        while d:
            hb = d.bit_length() - 1
            if hb in lead:
                d ^= lead[hb]
            else:
                lead[hb] = d
                break
    basis = list(lead.values())
    r = len(basis)
    if (1 << r) != len(supp) or any(re[p] == 0 and im[p] == 0 for p in supp):
        return False
    try:
        f = {p: MU.index((int(re[p]), int(im[p]))) for p in supp}
    except ValueError:
        return False
    def pt(u):
        x = p0
        for j in range(r):
            if u >> j & 1:
                x ^= basis[j]
        return x
    f0 = f[p0]
    a = [(f[p0 ^ basis[j]] - f0) % 4 for j in range(r)]
    q = {}
    for j, k in itertools.combinations(range(r), 2):
        d = (f[p0 ^ basis[j] ^ basis[k]] - f[p0 ^ basis[j]] - f[p0 ^ basis[k]] + f0) % 4
        if d % 2:
            return False
        q[j, k] = d
    for u in range(1 << r):
        g = f0 + sum(a[j] for j in range(r) if u >> j & 1) + sum(d for (j, k), d in q.items() if u >> j & 1 and u >> k & 1)
        if (g - f[int(pt(u))]) % 4:
            return False
    return True
