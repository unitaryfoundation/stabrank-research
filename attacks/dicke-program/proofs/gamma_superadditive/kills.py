"""Single-kill analysis of the complete lists at (3,3), (3,4), (4,4).

For every orbit representative (S_a x S_b orbits of analysis_psi*.json) and every
Hermitian Pauli Q = theta X^u Z^z (u != 0) in the Lagrangian of a term s, the projector
Pi = (1 - eta Q)/2 annihilates s.  We record

  * the type of u: (|u_L|, |u_R|);
  * killed (terms annihilated by Pi), drop (r - dim span Pi T);
  * for every coordinate restriction x_S = 0 with |S| <= 2: whether the restriction of
    Pi psi is supported in the layer Lambda^{(1,1)}, and if so its number of nonzero
    layer entries ("edges kept"); the best over S;
  * for type-A Paulis (|u_L| = 2, u_R = 0, or the mirror) the set J_- of Lemma A and
    the check that the restriction x_p = 0 of Pi psi equals the predicted layer vector;
  * the rank of the layer restriction M_s of every term (route 3).

Conventions: sr.py (psi = kron(w_b, w_a), L on the low a bits).  Operator convention:
(M_{u,z} s)(x) = (-1)^{z.x} s(x ^ u), Q = theta M with theta = 1 if z.u even, i if odd.
"""
import sys, os, json, itertools, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SR = os.path.join(HERE, "..", "structured_rank")
sys.path.insert(0, SR)
import sr  # noqa: E402
from avlift import load_list  # noqa: E402

TOL = 1e-9
RES = os.path.join(SR, "results")
LISTS = {(3, 3): ("list_gg_2_2_rank3.json", "analysis_psi33.json"),
         (3, 4): ("oneup_gg_2_3.json", "analysis_psi34.json"),
         (4, 4): ("avlift_oneup_gg_3_3.json", "analysis_psi44.json")}


def pc(x):
    return bin(int(x)).count("1")


def layer_indices(a, b):
    return [(i, j, (1 << i) | (1 << (a + j))) for i in range(a) for j in range(b)]


def direction_space(supp):
    x0 = int(supp[0])
    D = sorted(set(int(x) ^ x0 for x in supp))
    return x0, D


def lagrangian_elements(s, n, supp, x0, D):
    """Yield (u, zcoset_list, eta, theta) for u in D \\ {0}: all z with M_{u,z} s = lam s,
    theta the Hermitian phase, eta = theta * lam in {+1, -1}."""
    N = 1 << n
    B = np.array([[(x >> k) & 1 for k in range(n)] for x in range(N)], dtype=np.int64)
    sabs = np.zeros(N, dtype=bool)
    sabs[supp] = True
    for u in D:
        if u == 0:
            continue
        # character: rho(x) = s(x) / s(x^u) over supp; c(d) = rho(x0^d)/rho(x0) must be +-1
        rho = s[supp] / s[supp ^ u]
        c = rho / (s[x0] / s[x0 ^ u])
        if np.max(np.abs(np.abs(c) - 1)) > 1e-7:
            continue
        sgn = np.rint(c.real).astype(int)
        if np.max(np.abs(c - sgn)) > 1e-7:
            continue
        # need z with (-1)^{z.(x - x0)} = c(x) for all x in supp  <=>  (-1)^{z.x} s(x^u) = lam s(x)
        # solve by brute force over z (N <= 256): vectorised
        want = {int(x): int(v) for x, v in zip(supp, sgn)}
        xs = np.array(supp) ^ x0                       # directions d
        target = np.array([want[int(x)] for x in supp])
        # (-1)^{z.d} for all z, d
        Zd = 1 - 2 * ((B @ B[xs].T) & 1)                # N x |supp|
        ok = np.all(Zd == target[None, :], axis=1)
        zs = np.flatnonzero(ok)
        if len(zs) == 0:
            continue
        z = int(zs[0])
        w = (1 - 2 * (B @ B[z] & 1)) * s[np.arange(N) ^ u]
        lam = w[x0] / s[x0]
        assert np.max(np.abs(w - lam * s)) < 1e-7
        theta = 1.0 if pc(z & u) % 2 == 0 else 1j
        eta = theta * lam
        assert abs(abs(eta) - 1) < 1e-7 and abs(eta.imag) < 1e-7, (eta,)
        eta = int(np.rint(eta.real))
        # eta may depend on z within the coset: recompute per z below
        yield u, [int(t) for t in zs], theta


def analyze_cell(a, b, max_orbits=None):
    n = a + b
    N = 1 << n
    listfile, anafile = LISTS[(a, b)]
    rec, decs = load_list(os.path.join(RES, listfile))
    ana = json.load(open(os.path.join(RES, anafile)))
    psi = sr.psi_uncompressed(a, b).astype(complex)
    lay = layer_indices(a, b)
    layer_set = {x for _, _, x in lay}
    layer_mask = np.zeros(N, dtype=bool)
    layer_mask[[x for _, _, x in lay]] = True
    idx = np.arange(N)
    B = np.array([[(x >> k) & 1 for k in range(n)] for x in range(N)], dtype=np.int64)
    maskL = (1 << a) - 1
    subsets = [()] + [(p,) for p in range(n)] + list(itertools.combinations(range(n), 2))
    sub_masks = []
    for S in subsets:
        m = np.ones(N, dtype=bool)
        for p in S:
            m &= ((idx >> p) & 1) == 0
        sub_masks.append(m)
    rows_out = []
    t0 = time.time()
    rows = ana["rows"] if max_orbits is None else ana["rows"][:max_orbits]
    for row in rows:
        dec = decs[row["representative"]]
        terms = [sr.decompress(t, a, b) for t in dec]
        r = len(terms)
        tot = sum(terms)
        assert np.max(np.abs(tot - psi)) < 1e-7, "decomposition does not sum to psi"
        M = np.stack([t / t[np.flatnonzero(np.abs(t) > TOL)[0]] for t in terms], axis=1)
        term_info = []
        best = {"edges": -1}
        typeA = []
        layer_ranks = []
        for k, s in enumerate(terms):
            supp = np.flatnonzero(np.abs(s) > TOL)
            x0, D = direction_space(supp)
            d = len(D).bit_length() - 1
            # layer restriction rank
            Ms = np.zeros((a, b), dtype=complex)
            for i, j, x in lay:
                Ms[i, j] = s[x]
            layer_ranks.append(int(np.linalg.matrix_rank(Ms, tol=1e-8)))
            s_norm = M[:, k]
            for u, zs, theta in lagrangian_elements(s_norm, n, supp, x0, D):
                uL, uR = pc(u & maskL), pc(u >> a)
                for z in zs:
                    sign = 1 - 2 * ((B @ B[z]) & 1)
                    Mop = lambda v: (sign * v[idx ^ u].T).T if v.ndim == 1 else sign[:, None] * v[idx ^ u, :]
                    w = Mop(s_norm)
                    lam = w[x0] / s_norm[x0]
                    eta = int(np.rint((theta * lam).real))
                    assert abs(theta * lam - eta) < 1e-7
                    # projector killing s: (1 - eta theta M)/2
                    PM = (M - eta * theta * Mop(M)) / 2
                    pn = np.sum(np.abs(PM) ** 2, axis=0)
                    killed = int(np.sum(pn < 1e-9))
                    drop = r - int(np.linalg.matrix_rank(PM, tol=1e-8))
                    Ppsi = (psi - eta * theta * Mop(psi)) / 2
                    # restrictions
                    bestS = None
                    for S, m in zip(subsets, sub_masks):
                        v = np.where(m, Ppsi, 0)
                        nz = np.abs(v) > TOL
                        if np.any(nz & ~layer_mask):
                            continue
                        e = int(np.sum(nz))
                        if bestS is None or e > bestS[0]:
                            bestS = (e, S)
                    # type A
                    JA = None
                    if (uL, uR) == (2, 0) or (uL, uR) == (0, 2):
                        if uL == 2:
                            p, q = [i for i in range(a) if (u >> i) & 1]
                            others = [(j, a + j) for j in range(b)]
                            zp = (z >> q) & 1   # bit of z at the kept row q
                        else:
                            p, q = [a + j for j in range(b) if (u >> (a + j)) & 1]
                            others = [(i, i) for i in range(a)]
                            zp = (z >> q) & 1   # bit of z at the kept column q
                        c = -eta * theta
                        Jm = [j for j, bit in others if abs(1 + c * (-1) ** (zp + ((z >> bit) & 1))) < 1e-9]
                        # predicted restriction x_p = 0
                        pred = np.zeros(N, dtype=complex)
                        for i, j, x in lay:
                            if (x >> p) & 1:
                                continue
                            if (x >> q) & 1:
                                other_bit = (a + j) if uL == 2 else i
                                pred[x] = (1 + c * (-1) ** (zp + ((z >> other_bit) & 1))) / 2
                            else:
                                pred[x] = 0.5
                        v = np.where(sub_masks[1 + p], Ppsi, 0)
                        okA = bool(np.max(np.abs(v - pred)) < 1e-9)
                        JA = {"p": p, "q": q, "Jminus": len(Jm), "theta_imag": bool(theta == 1j),
                              "pred_ok": okA, "killed": killed, "drop": drop,
                              "edges_pred": (a - 1) * b - len(Jm) if uL == 2 else a * (b - 1) - len(Jm)}
                        typeA.append(JA)
                    info = {"term": k, "dim": d, "uL": uL, "uR": uR, "killed": killed, "drop": drop,
                            "best_edges": None if bestS is None else bestS[0],
                            "best_S": None if bestS is None else list(bestS[1])}
                    term_info.append(info)
                    if bestS is not None and bestS[0] > best["edges"]:
                        best = {"edges": bestS[0], "S": list(bestS[1]), "uL": uL, "uR": uR, "term": k,
                                "killed": killed, "drop": drop, "dim": d}
        # summaries
        def mx(cond):
            vals = [t["best_edges"] for t in term_info if cond(t) and t["best_edges"] is not None]
            return max(vals) if vals else None
        summ = {
            "orbit": row["orbit"], "size": row["size"], "representative": row["representative"],
            "dims": row["dims"], "layer_ranks": layer_ranks,
            "n_paulis": len(term_info),
            "best_edges_any": best,
            "best_edges_drop2": mx(lambda t: t["drop"] >= 2),
            "best_edges_killed2": mx(lambda t: t["killed"] >= 2),
            "max_killed_L": max([t["killed"] for t in term_info if t["uL"] >= 2] or [0]),
            "max_killed_R": max([t["killed"] for t in term_info if t["uR"] >= 2] or [0]),
            "max_drop_L": max([t["drop"] for t in term_info if t["uL"] >= 2] or [0]),
            "max_drop_R": max([t["drop"] for t in term_info if t["uR"] >= 2] or [0]),
            "has_typeA_L": any(t["uL"] == 2 and t["uR"] == 0 for t in term_info),
            "has_typeA_R": any(t["uL"] == 0 and t["uR"] == 2 for t in term_info),
            "has_typeB": any(t["uL"] == 2 and t["uR"] == 2 for t in term_info),
            "min_Jminus_L": min([J["Jminus"] for J in typeA if J["p"] < a] or [None]) if any(J["p"] < a for J in typeA) else None,
            "min_Jminus_R": min([J["Jminus"] for J in typeA if J["p"] >= a] or [None]) if any(J["p"] >= a for J in typeA) else None,
            "typeA_pred_ok": all(J["pred_ok"] for J in typeA),
            "typeA_count": len(typeA),
            "utypes": sorted(set((t["uL"], t["uR"]) for t in term_info)),
            "utype_best_edges": {f"{uL},{uR}": mx(lambda t, uL=uL, uR=uR: (t["uL"], t["uR"]) == (uL, uR))
                                 for (uL, uR) in sorted(set((t["uL"], t["uR"]) for t in term_info))},
        }
        rows_out.append(summ)
        if row["orbit"] % 50 == 0:
            print(f"({a},{b}) orbit {row['orbit']} {time.time() - t0:.0f}s best {best['edges']} typeA L/R "
                  f"{summ['has_typeA_L']}/{summ['has_typeA_R']} Jmin {summ['min_Jminus_L']}/{summ['min_Jminus_R']} "
                  f"layer ranks {layer_ranks}", flush=True)
    out = {"cell": [a, b], "list": listfile, "list_sha256": rec.get("sha256"), "analysis": anafile,
           "orbits": len(rows_out), "rows": rows_out, "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, f"kills_{a}{b}.json"), "w") as f:
        json.dump(out, f)
    return out


if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2])
    mo = int(sys.argv[3]) if len(sys.argv) > 3 else None
    analyze_cell(a, b, mo)
