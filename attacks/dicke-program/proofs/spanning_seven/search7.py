"""Exhaustive block-identity search inside a block-symmetric family on n = 7
qubits: (d, r) = (1, 5) and (2, 3).  See blockfam.py and REPORT.md.

usage: search7.py B1 B2 ... [--case d1r5|d2r3|all]
"""
import itertools, sys, time, json
import numpy as np
from blockfam import Family, batched_rank_test, canon_key
from stab import phi_pow, pauli_mul, paulis_commute, stabilizer_codes


def batch_keys(M, tol=1e-9):
    """Canonical ray keys of the rows of M (entries in {0} u units up to a
    common scalar); None for zero rows and for rows that are not unit-entry
    rays.  Vectorized: normalize by the first nonzero entry, read off the
    power of i."""
    absM = np.abs(M) > tol
    has = absM.any(axis=1)
    first = np.argmax(absM, axis=1)
    piv = M[np.arange(len(M)), first]
    piv = np.where(has, piv, 1.0)
    C = M / piv[:, None]
    mag_ok = np.where(absM, np.abs(np.abs(C) - 1.0) < 1e-6, True).all(axis=1)
    q = np.rint(np.angle(C) / (np.pi / 2)).astype(np.int64) % 4
    ang_ok = np.where(absM, np.abs(np.angle(C) - q * (np.pi / 2) + np.pi) % (2 * np.pi) - np.pi, 0.0)
    ang_ok = (np.abs(ang_ok) < 1e-6).all(axis=1)
    k = np.where(absM, q, -1).astype(np.int8)
    good = has & mag_ok & ang_ok
    return [row.tobytes() if g else None for row, g in zip(k, good)]


class Solver:
    def __init__(self, F):
        self.F = F
        self.n = F.n
        self.Phi = lambda x: phi_pow(self.n, x)
        self.xs = [complex(0.37, 0.81), complex(-1.3, 0.22), complex(0.05, -2.1)]
        self.groups = {}

    def group(self, i):
        if i not in self.groups:
            self.groups[i] = stabilizer_codes(self.n, self.F.V[i])
        return self.groups[i]

    def pencils(self, C, allowed_all=False):
        """All pencils (i, j, c): V[i] + x c V[j] with c V[j] = P V[i] for a Pauli
        P with phase, i in C and j in C (or anywhere if allowed_all).  Returns dict (i,j,c)->code."""
        Cset = None if allowed_all else set(C)
        out = {}
        for i in C:
            for codes, img in self.F.pauli_images_iter(self.F.V[i]):
                keys = batch_keys(img)
                for row, (code, k) in enumerate(zip(codes, keys)):
                    if k is None:
                        continue
                    j = self.F.index.get(k)
                    if j is None or j == i or (Cset is not None and j not in Cset):
                        continue
                    nz = np.flatnonzero(np.abs(self.F.V[j]) > 1e-9)[0]
                    s = img[row][nz] / self.F.V[j][nz]
                    for a in range(4):
                        c = complex(np.round((1j) ** a * s, 9))
                        out.setdefault((i, j, c), int(code))
        return out

    def triples(self, C, pencil_dict, allowed_all=False):
        """All d = 2 terms (i, c1, j, c2, k): V[i] + x c1 V[j] + x^2 c2 V[k] equal to
        u + x (P1 + P2) u + x^2 P1 P2 u with [P1, P2] = 0 and P1, P2, P1 P2
        outside the stabilizer group of u (up to phase); u = V[i] for i in C,
        v and w anywhere in the family if allowed_all, else in C."""
        F = self.F
        Cset = None if allowed_all else set(C)
        out = set()
        by_i = {}
        for (i, j, c), code in pencil_dict.items():
            by_i.setdefault(i, []).append((j, c, code))
        for i in C:
            u = F.V[i]
            G = self.group(i)
            supp_u = np.abs(u) > 1e-9
            for (k, c2, P) in by_i.get(i, []):
                w = c2 * F.V[k]                      # = P u with the phase i^a absorbed in c2
                if np.any(supp_u & (np.abs(w) > 1e-9)):
                    continue                          # supports must be disjoint
                # v = P1 (u + w') with w' = i^b P u for some b; w' = (i^b) w up to the phase already in c2:
                # enumerate b through the four candidates u + i^b w
                for b in range(4):
                    cat = u + (1j) ** b * w
                    img = F.pauli_images(cat)
                    keys = batch_keys(img)
                    for P1, key in enumerate(keys):
                        if key is None:
                            continue
                        j = F.index.get(key)
                        if j is None or (Cset is not None and j not in Cset):
                            continue
                        if P1 in G or not paulis_commute(F.n, P1, P):
                            continue
                        P2, _ = pauli_mul(F.n, P1, P)
                        if P2 in G:
                            continue
                        # term: u + x P1 (u + i^b w) + x^2 P1 P2 u; P1 P2 u = P1 (i^b P) u  (phase of P2 := i^b P1 P) ->
                        # x^2 coefficient = P1 P1 i^b P u = i^b w ; x coefficient = img[P1] = c1 V[j]
                        nz = np.flatnonzero(np.abs(F.V[j]) > 1e-9)[0]
                        c1 = complex(np.round(img[P1][nz] / F.V[j][nz], 9))
                        c2b = complex(np.round((1j) ** b * c2, 9))
                        out.add((i, c1, j, c2b, k))
        return sorted(out, key=str)

    # ---- combination tests
    def test_combos(self, vec_fns, combos, label):
        """vec_fns: list of callables x -> vector (one per term); combos: iterable of index tuples."""
        hits = []
        combos = list(combos)
        if not combos:
            return hits
        B = 2000
        for s in range(0, len(combos), B):
            chunk = combos[s:s + B]
            ok = np.ones(len(chunk), dtype=bool)
            for x in self.xs:
                vals = np.stack([fn(x) for fn in vec_fns])          # T x N
                G = np.stack([vals[list(cmb)].T for cmb in chunk])  # B x N x k
                ok &= batched_rank_test(G, self.Phi(x))
                if not ok.any():
                    break
            for cmb, good in zip(chunk, ok):
                if good:
                    hits.append(cmb)
        print(f"    {label}: {len(combos)} combinations tested, {len(hits)} hits", flush=True)
        return hits

    def pencil_fn(self, p):
        i, j, c = p
        return lambda x, i=i, j=j, c=c: self.F.V[i] + x * c * self.F.V[j]

    def triple_fn(self, t):
        i, c1, j, c2, k = t
        return lambda x: self.F.V[i] + x * c1 * self.F.V[j] + x * x * c2 * self.F.V[k]


def classes(F, e):
    """Candidate state sets: for e = 1 the ray classes of nu; for e = 2 the plane
    classes spanned by nu of an orbit representative s1 and another state."""
    nonsym = np.flatnonzero(~F.symmetric)
    sym = list(np.flatnonzero(F.symmetric))
    nu = F.nu
    out = []
    if e == 1:
        keys = {}
        for i in nonsym:
            v = nu[i]
            nz = np.flatnonzero(np.abs(v) > 1e-9)[0]
            keys.setdefault(tuple(np.round(v / v[nz], 6)), []).append(int(i))
        for ray in keys.values():
            if len(ray) >= 3:
                out.append((None, sorted(ray), sym))
    else:
        reps = F.orbit_reps(~F.symmetric)
        print(f"  e=2: {len(reps)} orbit representatives of non-symmetric states", flush=True)
        seen = set()
        for s1 in reps:
            v1 = nu[s1] / np.linalg.norm(nu[s1])
            R = nu[nonsym] - np.outer(nu[nonsym] @ v1.conj(), v1)       # residuals mod nu_1
            norms = np.linalg.norm(R, axis=1)
            keys = {}
            for idx, (i, rv, nr) in enumerate(zip(nonsym, R, norms)):
                if nr < 1e-9:
                    continue  # proportional to nu_1: belongs to every plane through nu_1
                nz = np.flatnonzero(np.abs(rv) > 1e-9)[0]
                keys.setdefault(tuple(np.round(rv / rv[nz], 6)), []).append(int(i))
            base = [int(i) for i, nr in zip(nonsym, norms) if nr < 1e-9]   # includes s1
            for ray in keys.values():
                cls = sorted(base + ray)
                if len(cls) < 4:
                    continue
                key = tuple(cls)
                if key in seen:
                    continue
                seen.add(key)
                out.append((int(s1), cls, sym))
    return out


def run(profile, case):
    F = Family(profile)
    S = Solver(F)
    results = {"profile": profile, "states": len(F.V), "symmetric": int(F.symmetric.sum()), "cases": {}}
    t0 = time.time()
    if case in ("d1r5", "all"):
        # (a) 5 pencils, e = 1 or 2 ; (b) 4 pencils + 1 single state, e = 1
        hits_all = []
        ncls = {1: 0, 2: 0}
        for e in (1, 2):
            for s1, cls, sym in classes(F, e):
                ncls[e] += 1
                C = cls + sym
                pd = S.pencils(C)
                P = sorted(pd, key=str)
                if not P:
                    continue
                fns = [S.pencil_fn(p) for p in P]
                if e == 2:
                    # 5 pencils, at least one containing s1 (either slot)
                    with_s1 = [a for a, p in enumerate(P) if s1 in (p[0], p[1])]
                    others = [a for a in range(len(P)) if a not in set(with_s1)]
                    combos = []
                    for a in with_s1:
                        for rest in itertools.combinations([b for b in range(len(P)) if b > a or b in others and b > a], 4):
                            pass
                    # simpler: all 5-subsets of P that meet with_s1
                    W1 = set(with_s1)
                    combos = [c for c in itertools.combinations(range(len(P)), 5) if W1 & set(c)]
                    hits = S.test_combos(fns, combos, f"e=2 class(s1={s1}, |cls|={len(cls)}, pencils={len(P)}) 5 pencils")
                    hits_all += [("5p", [P[a] for a in h]) for h in hits]
                else:
                    combos = list(itertools.combinations(range(len(P)), 5))
                    hits = S.test_combos(fns, combos, f"e=1 class(|cls|={len(cls)}, pencils={len(P)}) 5 pencils")
                    hits_all += [("5p", [P[a] for a in h]) for h in hits]
                    # 4 pencils + single state from C
                    singles = [(lambda x, i=i: F.V[i]) for i in C]
                    fns2 = fns + singles
                    combos2 = [c + (len(P) + q,) for c in itertools.combinations(range(len(P)), 4) for q in range(len(C))]
                    hits2 = S.test_combos(fns2, combos2, f"e=1 class 4 pencils + 1 single")
                    hits_all += [("4p1s", [P[a] for a in h[:4]] + [C[h[4] - len(P)]]) for h in hits2]
        results["cases"]["d1r5"] = {"classes": ncls, "hits": [str(h) for h in hits_all]}
        print(f"  d1r5 done: classes {ncls}, hits {len(hits_all)}, {time.time()-t0:.0f}s", flush=True)
    if case in ("d2r3", "all"):
        hits_all = []
        ncls = 0
        for s1, cls, sym in classes(F, 1):
            ncls += 1
            C = cls + sym
            pd = S.pencils(C)
            T = S.triples(C, pd)
            if len(T) < 3:
                continue
            fns = [S.triple_fn(t) for t in T]
            combos = list(itertools.combinations(range(len(T)), 3))
            hits = S.test_combos(fns, combos, f"e=1 class(|cls|={len(cls)}, triples={len(T)}) 3 triples")
            hits_all += [[T[a] for a in h] for h in hits]
        results["cases"]["d2r3"] = {"classes": ncls, "hits": [str(h) for h in hits_all]}
        print(f"  d2r3 done: classes {ncls}, hits {len(hits_all)}, {time.time()-t0:.0f}s", flush=True)
    return results


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    case = "all"
    for a in sys.argv[1:]:
        if a.startswith("--case="):
            case = a.split("=", 1)[1]
    profile = [int(a) for a in args]
    res = run(profile, case)
    name = "results_" + "_".join(map(str, profile)) + ".json"
    with open(name, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", name)
