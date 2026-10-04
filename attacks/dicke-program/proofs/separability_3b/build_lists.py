"""Partial lists of five-term (optimal) decompositions of psi_{3,5} and psi_{3,6}.

Complete lists are out of reach here: the complete (3,5) list needs AllDec(g_2 (x) g_3, 5)
(case B1 of the one-up trichotomy; ../structured_rank/DESIGN.md, Section 5, estimates
1e4 to 6e4 CPU-hours), and the complete (3,6) list is the all-visible lift of the
complete (3,5) list. This script produces the closure of a set of seeds under two exact
operations:
  restriction  (3,6) -> (3,5): set one qubit of R to 0 (five independent rays remain
               because gamma(3,5) = 5);
  lift         (3,5) -> (3,6): the complete all-visible lift of a decomposition along a
               new qubit of R (every five-term decomposition of psi_{3,6} whose
               restriction is the given one; gamma(3,5) = gamma(3,6) = 5).
Seeds: the block decomposition of psi_{3,6}; the sums of an optimal decomposition of
psi_{3,3} and one of psi_{3,2} on disjoint columns (3 + 2 = 5 terms); the case-A
one-up lifts of the complete (3,4) list (seeds35_caseA.json, from oneup_caseA_35.py);
and the images of all of these under S^{(x)3} on L, S on every qubit of R, and complex
conjugation.
Everything is exact up to the final float comparison of Gaussian-integer vectors; every
decomposition is re-verified (stabilizer terms, exact sum, independence).

Usage: build_lists.py [MAX_LIFTS [TIME_BUDGET_SECONDS]]   (caps on the lifts of (3,5) orbits)
Writes list_psi35_partial.json and list_psi36_partial.json.
"""
import sys, os, json, time, itertools
import numpy as np
import sep
from sep import sr, slice_bit, unslice, dec_key, record_dec, exact_scaled, lifts_int, Paulis
import g3b
from stabdict import StabDict

A = 3
T0 = time.time()


def log(*x):
    print(f"[{time.time() - T0:7.0f}s]", *x, flush=True)


# ----------------------------------------------------------------------------- seeds

def odd3():
    """u (indicator of odd strings), w (sign (-1)^binom(|x|,2)), p = |111> on 3 qubits."""
    u = np.zeros(8, complex); w = np.zeros(8, complex); p = np.zeros(8, complex)
    for x in (1, 2, 4):
        u[x] = 1; w[x] = 1
    u[7] = 1; w[7] = -1; p[7] = 1
    return u, w, p


def block36():
    u, w, p = odd3()
    z = np.zeros(8, complex); z[0] = 1
    # index = xL + 8 * xB1 + 64 * xB2  -> kron(B2, B1, L)
    k = lambda B2, B1, L: np.kron(B2, np.kron(B1, L))
    terms = [0.5 * k(z, u, u), 0.5 * k(z, w, w), 0.5 * k(u, z, u), 0.5 * k(w, z, w),
             -k(z, p, p) - k(p, z, p)]
    return terms


def two_term_decs_g2():
    """All two-term decompositions of g_2 = |00> + |01> + |10> (compressed W_3)."""
    D = StabDict(2)
    S = [g3b.decode_state(D, i) for i in range(D.size)]
    g = sr.target_compressed(3, 1)  # g_2 on 2 qubits (g_0 = 1)
    out = []
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            M = np.stack([S[i], S[j]], axis=1)
            c, *_ = np.linalg.lstsq(M, g, rcond=None)
            if np.max(np.abs(M @ c - g)) < 1e-9 and np.min(np.abs(c)) > 1e-9:
                out.append([c[0] * S[i], c[1] * S[j]])
    return out


def seeds35():
    """(3,3) on columns 0,1,2 plus (3,2) on columns 3,4."""
    rec, d33 = sep.load_list(os.path.join(sr.RESULTS, "list_gg_2_2_rank3.json"))
    d33u = [sep.to_uncompressed(t, 3, 3) for t in d33]
    plus = np.array([1, 1], complex)
    d32 = []
    for t2 in two_term_decs_g2():
        comp = [np.kron(plus, t) for t in t2]          # compressed (3,2): g_1 (x) g_2
        d32.append(sep.to_uncompressed(comp, 3, 2))
    out = []
    for X in d33u:
        for Y in d32:
            terms = []
            for t in X:
                v = np.zeros(256, complex); v[:64] = t
                terms.append(v)
            for t in Y:
                v = np.zeros(256, complex)
                for x in range(32):
                    v[(x & 7) | ((x >> 3) << 6)] = t[x]
                terms.append(v)
            out.append(terms)
    return out, len(d32)


def local_images(terms_u, a, b):
    """Images under S^{(x)a} on L (0 to 3 times), S^{(x)b} on R (0 to 3 times), conjugation."""
    n = a + b
    x = np.arange(1 << n)
    wl = sep.PC[x & ((1 << a) - 1)]
    wr = sep.PC[x >> a]
    out = []
    for kl in range(4):
        for kr in range(4):
            ph = (1j) ** ((kl * wl + kr * wr) % 4)
            scal = (1j) ** ((kl + kr) % 4)             # psi -> i^{kl + kr} psi
            img = [ph * t / scal for t in terms_u]
            out.append(img)
            out.append([np.conj(t) for t in img])
    return out


# ----------------------------------------------------------------------------- lift

RNG = np.random.default_rng(7)


def lift_all_hash(terms_c, phi, n, p):
    """All r-term decompositions of phi (n qubits) whose slice at x_p = 0 is the given
    decomposition; meet in the middle on a 64-bit linear hash, exact verification."""
    phi0, phi1 = slice_bit(phi, n, p)
    T, co, den, scaled = exact_scaled(terms_c, phi0)
    r = len(scaled)
    N = 1 << (n - 1)
    P = Paulis(n - 1)
    Ls = [lifts_int(P, t) for t in scaled]
    ra = RNG.integers(-(1 << 62), 1 << 62, size=N, dtype=np.int64)
    rb = RNG.integers(-(1 << 62), 1 << 62, size=N, dtype=np.int64)
    Li = [(np.rint(L.real).astype(np.int64), np.rint(L.imag).astype(np.int64)) for L in Ls]
    hs = [re @ ra + im @ rb for re, im in Li]
    tgt = den * phi1
    th = np.rint(tgt.real).astype(np.int64) @ ra + np.rint(tgt.imag).astype(np.int64) @ rb
    h = r // 2
    left = np.zeros(1, dtype=np.int64)
    for q in range(h):
        left = (left[:, None] + hs[q][None, :]).ravel()
    right = np.zeros(1, dtype=np.int64)
    for q in range(h, r):
        right = (right[:, None] + hs[q][None, :]).ravel()
    need = th - right
    order = np.argsort(left, kind="stable")
    ls = left[order]
    lo = np.searchsorted(ls, need, side="left")
    hi = np.searchsorted(ls, need, side="right")
    hits = np.flatnonzero(hi > lo)
    patterns = len(left) * len(right)
    found = {}
    shapeL = [len(x) for x in hs[:h]]
    shapeR = [len(x) for x in hs[h:]]
    for j in hits:
        jr = np.unravel_index(int(j), shapeR)
        for i in order[lo[j]:hi[j]]:
            il = np.unravel_index(int(i), shapeL)
            sel = list(il) + list(jr)
            Lsol = [Ls[q][sel[q]] for q in range(r)]
            if np.max(np.abs(sum(Lsol) - tgt)) > 1e-9:
                continue                                 # hash collision
            full = [unslice(s, L, n, p) / den for s, L in zip(scaled, Lsol)]
            assert np.max(np.abs(sum(full) - phi)) < 1e-9
            assert all(sr.is_stabilizer_vector(v) for v in full)
            if np.linalg.matrix_rank(np.array(full).T, tol=1e-7) < r:
                continue
            found.setdefault(dec_key(full), full)
    return list(found.values()), patterns


# ----------------------------------------------------------------------------- closure

def restrict_R(terms_u, a, b, j):
    n = a + b
    out = [slice_bit(t, n, a + j)[0] for t in terms_u]
    assert all(np.max(np.abs(t)) > 1e-9 for t in out)
    return out


def main():
    max_lifts = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 9
    budget = float(sys.argv[2]) if len(sys.argv) > 2 else 5400.0
    phi36, n36 = g3b.target("gg_2_5")
    pool35, pool36 = {}, {}          # canonical key -> (terms_u, orbit size, origin)
    queue35 = []
    lifted = set()

    def add35(terms_u, origin):
        k, size = sep.canon(terms_u, 3, 5)
        if k not in pool35:
            sep.check_dec(terms_u, 3, 5)
            pool35[k] = (terms_u, size, origin)
            queue35.append(k)
            return True
        return False

    def add36(terms_u, origin):
        k, size = sep.canon(terms_u, 3, 6)
        if k not in pool36:
            sep.check_dec(terms_u, 3, 6)
            pool36[k] = (terms_u, size, origin)
            for j in range(6):
                add35(restrict_R(terms_u, 3, 6, j), "restriction")
            return True
        return False

    for img in local_images(block36(), 3, 6):
        add36(img, "block")
    log(f"block seeds: {len(pool36)} orbits at (3,6), {len(pool35)} at (3,5)")
    s35, n32 = seeds35()
    for s in s35:
        for img in local_images(s, 3, 5):
            add35(img, "sum 33+32")
    log(f"sum seeds: {len(s35)} sums ({n32} two-term decompositions of psi_3,2), {len(pool35)} orbits at (3,5)")

    fa = os.path.join(sep.HERE, "seeds35_caseA.json")
    if os.path.exists(fa):
        recA, decA = sep.load_list(fa)
        for d in decA:
            for img in local_images(sep.to_uncompressed(d, 3, 5), 3, 5):
                add35(img, "one-up case A")
        log(f"case-A seeds: {len(decA)} decompositions (sha256 {recA['sha256'][:16]}), {len(pool35)} orbits at (3,5)")

    nl = 0
    patterns = 0
    while queue35 and nl < max_lifts and time.time() - T0 < budget:
        k = queue35.pop(0)
        terms_u = pool35[k][0]
        comp = sep.to_compressed(terms_u, 3, 5)
        decs, pat = lift_all_hash(comp, phi36, n36, 6)
        patterns += pat
        lifted.add(k)
        nl += 1
        new = 0
        for d in decs:
            new += add36(sep.to_uncompressed(d, 3, 6), "lift")
        log(f"lift {nl}: origin {pool35[k][2]}, {len(decs)} lifts, {new} new orbits at (3,6); pools: "
            f"{len(pool35)} at (3,5) ({len(queue35)} not lifted), {len(pool36)} at (3,6)")
    closed = not queue35
    log(f"closure {'complete' if closed else 'NOT complete'}: {len(pool35)} orbits at (3,5), {len(pool36)} at (3,6), "
        f"{nl} lifts, {patterns} lift patterns")

    for (a, b, pool, name) in ((3, 5, pool35, "list_psi35_partial.json"), (3, 6, pool36, "list_psi36_partial.json")):
        psi_c = sr.target_compressed(a, b)
        recs = []
        for k, (terms_u, size, origin) in pool.items():
            d = record_dec(sep.to_compressed(terms_u, a, b), psi_c)
            d["orbit_size"] = size
            d["origin"] = origin
            if (a, b) == (3, 5):
                d["lifted"] = k in lifted
            recs.append(d)
        out = {"cell": [a, b], "target": sr.gg_name(a, b), "complete": False,
               "note": "orbit representatives under S_a x S_b; partial list (closure of seeds under restriction and lift)",
               "closure_reached": closed, "orbits": len(recs), "count": sum(r["orbit_size"] for r in recs),
               "lifts_done": nl, "lift_patterns": patterns, "decompositions": recs,
               "seconds": round(time.time() - T0, 1)}
        out["sha256"] = sep.sha(out)
        json.dump(out, open(os.path.join(sep.HERE, name), "w"))
        log(f"written {name}: {out['orbits']} orbits, {out['count']} decompositions, sha256 {out['sha256'][:16]}")


if __name__ == "__main__":
    main()
