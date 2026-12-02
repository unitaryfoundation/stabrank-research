#!/usr/bin/env python3
"""All-visible lifts of complete optimal lists along the rotated chain
    phi_4 -> phi_5 -> t_6 = g_2 (x) g_4 -> t_7 = g_3 (x) g_4
and the decision gamma(4,5) in {5, 6}.

At each level the target phi = |bit> A + |1-bit> B has chi(phi) = chi(A) = r = 5, so
every r-term decomposition of phi restricts to an optimal decomposition of A with the
same coefficients and every term visible (slice lemma S0373, item 4); the other slice of
each term is 0 or a fourth root of unity times a Pauli image of its first slice
(1 + 4 2^m options). The slice equation sum c_j v_j = B is solved by meet in the middle
over exact Gaussian-integer keys (coefficients scaled by their common denominator).
Decompositions are carried back through the inverse Clifford of each level; their
coefficients are recomputed by an exact solve and every decomposition is verified.

Levels (qubit 0 least significant):
  t_6 = g_2 (qubits 0,1) (x) g_4 (qubits 2..5); w_6 = C_6 t_6; phi_5 = slice of w_6;
  w_5 = C_5 phi_5; phi_4 = slice of w_5; w_4 = C_4 phi_4; phi_3 = A = slice of w_4.
  t_7 = g_3 (qubits 0,1,2) (x) g_4 (qubits 3..6); its slice along qubit 2 at 0 is t_6
  and at 1 is |00> (x) g_4.
"""
import itertools
import json
import sys
import time
from fractions import Fraction

import numpy as np

SCRATCH = "/private/tmp/claude-501/-Users-vincent-russo-Projects-genesis-stabrank-research/0f34af33-b60b-4c56-93eb-86965d09b070/scratchpad"
sys.path.insert(0, SCRATCH)
import scan_g24_chain as sc  # noqa: E402
import test_phi4 as tp  # noqa: E402
import oneup5 as ou  # noqa: E402


# --------------------------------------------------------------------------- Paulis
_PAULI_CACHE = {}


def pauli_tables(m):
    """Index permutation x ^ a for all a, and sign (-1)^(b . y) for all b, y."""
    if m not in _PAULI_CACHE:
        N = 1 << m
        xs = np.arange(N)
        perm = xs[None, :] ^ xs[:, None]                       # perm[a, x] = x ^ a
        pc = np.array([bin(k).count("1") & 1 for k in range(N)])
        sign = 1 - 2 * pc[xs[:, None] & xs[None, :]]           # sign[b, y] = (-1)^(b.y)
        _PAULI_CACHE[m] = (perm, sign)
    return _PAULI_CACHE[m]


def pauli_images(w, m):
    """All 4^m vectors X^a Z^b w as rows, index a * 2^m + b."""
    perm, sign = pauli_tables(m)
    N = 1 << m
    wa = w[perm]                                   # wa[a, x] = w[x ^ a]
    # (X^a Z^b w)(x) = (-1)^(b . (x ^ a)) w(x ^ a) = sign[b, x^a] * wa[a, x]
    sgn = sign[:, perm]                            # sgn[b, a, x] = sign[b, x ^ a]
    out = sgn.transpose(1, 0, 2) * wa[:, None, :]  # [a, b, x]
    return out.reshape(N * N, N)


def options(w, m):
    """0 and mu P w over the 2^m distinct Pauli rays and four phases: 1 + 4 2^m rows."""
    imgs = pauli_images(w, m)
    h, has, cre, cim = ou.fcanon_w(imgs)
    assert has.all()
    _, first = np.unique(h, return_index=True)
    reps = imgs[np.sort(first)]
    assert len(reps) == (1 << m), (len(reps), m)
    N = 1 << m
    out = np.zeros((1 + 4 * N, N), dtype=complex)
    k = 1
    for mu in (1, 1j, -1, -1j):
        out[k:k + N] = mu * reps
        k += N
    return out


# --------------------------------------------------------------------------- lift
def lift_one(terms, coef, B, bit, m):
    """All-visible lift of one base decomposition (terms on m qubits, coefficients in
    Q(i)) to the (m+1)-qubit vector |bit> A + |1-bit> B. Returns the list of term lists."""
    r = len(terms)
    den = ou.common_den(coef)
    cs = ou.scaled(coef, den)
    Bs = B * den
    opts = [options(t, m) for t in terms]
    K = len(opts[0])
    N = 1 << m
    kl = 2
    L = (cs[0] * opts[0])[:, None, :] + (cs[1] * opts[1])[None, :, :]
    L = L.reshape(-1, N)
    hL, reL, imL = ou.int_hash(L)
    table = {}
    for i, x in enumerate(hL):
        table.setdefault(int(x), []).append(i)
    found = []
    if r == 5:
        R2 = Bs[None, None, :] - (cs[2] * opts[2])[:, None, :] - (cs[3] * opts[3])[None, :, :]
        R2 = R2.reshape(-1, N)
        for i4 in range(K):
            Rr = R2 - (cs[4] * opts[4][i4])[None, :]
            hR, reR, imR = ou.int_hash(Rr)
            for jr in np.flatnonzero(np.isin(hR, hL)):
                for il in table.get(int(hR[jr]), []):
                    if np.array_equal(reL[il], reR[jr]) and np.array_equal(imL[il], imR[jr]):
                        i0, i1 = divmod(int(il), K)
                        i2, i3 = divmod(int(jr), K)
                        pat = [i0, i1, i2, i3, i4]
                        found.append([ou.unslice(terms[j], opts[j][pat[j]], bit) for j in range(r)])
    else:
        raise ValueError("five terms expected")
    return found


_LG = {}


def _lift_worker(k):
    terms, coef = _LG["decs"][k]
    return k, lift_one(terms, coef, _LG["B"], _LG["bit"], _LG["m"])


def lift_all(decs, A, B, bit, m, procs, log=print, label=""):
    """decs: list of (terms, coef) decompositions of A (any scalar multiple of A is
    fine since coefficients are recomputed exactly against A first)."""
    import multiprocessing as mp
    fixed = []
    for terms, coef in decs:
        sol = tp.solve_exact(terms, A)
        assert sol is not None and all(not sc.qi_zero(c) for c in sol)
        fixed.append((terms, sol))
    _LG.update(decs=fixed, B=B, bit=bit, m=m)
    out = []
    t0 = time.time()
    ctx = mp.get_context("fork")
    with ctx.Pool(procs) as pool:
        for n, (k, res) in enumerate(pool.imap_unordered(_lift_worker, range(len(fixed)), chunksize=4)):
            coef = fixed[k][1]
            for terms in res:
                out.append((terms, coef))
            if log and (n % 200 == 0 or n == len(fixed) - 1):
                log(f"      lift {label}: {n+1}/{len(fixed)} base decompositions, {len(out)} lifts ({time.time()-t0:.0f}s)")
    return out


# --------------------------------------------------------------------------- frames
def inverse_gates(gates):
    inv = []
    for g in reversed(gates):
        g = tuple(g)
        if g[0] == "S":
            inv.append(("Sd", g[1]))
        elif g[0] == "Sd":
            inv.append(("S", g[1]))
        else:
            inv.append(g)          # H (self-inverse up to the scalar 2), CX
    return inv


def apply_gates(v, gates, n):
    for g in gates:
        v = sc.apply_gate(v, tuple(g), n)
    return v


def back_to_frame(decs, gates, n, target, log=print, label=""):
    """Map decompositions of C v (gates applied to v) to decompositions of v = target:
    apply the inverse gates to each term, reduce content, recompute coefficients."""
    inv = inverse_gates(gates)
    out = []
    bad = 0
    for terms, coef in decs:
        nt = []
        for t in terms:
            u = apply_gates(t, inv, n)
            u = u / sc.content(u)
            nt.append(u)
        sol = tp.solve_exact(nt, target)
        if sol is None or any(sc.qi_zero(c) for c in sol):
            bad += 1
            continue
        out.append((nt, sol))
    if log:
        log(f"   {label}: {len(out)} decompositions carried back, {bad} failures")
    assert bad == 0
    return dedupe(out)


def dedupe(decs):
    seen = {}
    for terms, coef in decs:
        key = frozenset(ou.ray_key(t) for t in terms)
        if len(key) == len(terms) and key not in seen:
            seen[key] = (terms, coef)
    return list(seen.values())


def verify_all(decs, target, n, log=print, label="", check_stab=True, stab_sample=300):
    """Exact sum and independence for every decomposition; the Lagrangian stabilizer
    test for every term of a random sample (lifted terms are stabilizer states by the
    slice lemma, item 3, and the base terms were checked at the previous level)."""
    bad = 0
    rng = np.random.default_rng(1)
    sample = set(int(i) for i in rng.choice(len(decs), min(stab_sample, len(decs)), replace=False)) if decs else set()
    nst = 0
    for k, (terms, coef) in enumerate(decs):
        ok = ou.exact_sum_ok(terms, coef, target) and ou.independent(terms)
        if check_stab and k in sample:
            ok = ok and all(is_stab_fast(t, n) for t in terms)
            nst += 1
        if not ok:
            bad += 1
    if log:
        log(f"   verify {label}: {len(decs)} decompositions, {bad} failures, stabilizer test on {nst}")
    assert bad == 0


def is_stab_fast(v, n):
    """Lagrangian count: exactly 2^n Pauli images are proportional to v."""
    imgs = pauli_images(v, n)
    h, has, _, _ = ou.fcanon_w(np.vstack([v[None, :], imgs]))
    return int(np.sum(h[1:] == h[0])) == (1 << n)


# --------------------------------------------------------------------------- symmetry
def perm_qubits(v, perm, n):
    """Relabel qubits: new qubit perm[q] carries old qubit q."""
    w = v.reshape([2] * n)
    axes = [0] * n
    # axis for qubit q is n-1-q; new axis order
    for q in range(n):
        axes[sc.ax(perm[q], n)] = sc.ax(q, n)
    return np.transpose(w, axes).reshape(-1)


def symmetry_closure(decs, n, perms, log=print):
    keys = set(frozenset(ou.ray_key(t) for t in terms) for terms, _ in decs)
    missing = 0
    for terms, _ in decs:
        for p in perms:
            k = frozenset(ou.ray_key(perm_qubits(t, p, n)) for t in terms)
            if k not in keys:
                missing += 1
                break
    if log:
        log(f"   symmetry closure under {len(perms)} permutations: {missing} decompositions whose image is missing")
    return missing


def main():
    chain = json.load(open(f"{SCRATCH}/test_phi4_seed11.json"))
    rec = next(r for r in chain if r["try"] == 2 and r["verdict"] == "phi4 rank 5")
    base = json.load(open(f"{SCRATCH}/oneup_phi4_try2.json"))
    procs = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    t6 = np.kron(sc.g(4), sc.g(2))
    # level 6 frame
    w6 = apply_gates(t6, rec["g6"], 6)
    s6a, s6b = sc.slice_at(w6, 0, 6, rec["b6"]), sc.slice_at(w6, 0, 6, 1 - rec["b6"])
    c6 = sc.content(np.concatenate([s6a, s6b]))
    phi5, B6 = s6a / c6, s6b / c6
    # level 5 frame
    w5 = apply_gates(phi5, rec["g5"], 5)
    s5a, s5b = sc.slice_at(w5, 0, 5, rec["b5"]), sc.slice_at(w5, 0, 5, 1 - rec["b5"])
    c5 = sc.content(np.concatenate([s5a, s5b]))
    phi4, B5 = s5a / c5, s5b / c5
    assert np.array_equal(np.rint(phi4.real), np.array(rec["phi4_re"])) and np.array_equal(np.rint(phi4.imag), np.array(rec["phi4_im"]))
    # decompositions of phi4 (already carried back to the unrotated phi4 frame by oneup stage)
    decs4 = [([np.array(t["re"]) + 1j * np.array(t["im"]) for t in d["terms"]], None) for d in base["decs_phi4"]]
    print(f"level 4: {len(decs4)} optimal decompositions of phi4", flush=True)
    decs4 = [(terms, tp.solve_exact(terms, phi4)) for terms, _ in decs4]
    verify_all(decs4, phi4, 4, label="phi4")
    # lift to w5, carry back to phi5
    lifted5 = lift_all(decs4, phi4, B5, rec["b5"], 4, procs, label="phi4 -> w5")
    decs5 = back_to_frame(lifted5, rec["g5"], 5, phi5, label="w5 -> phi5")
    verify_all(decs5, phi5, 5, label="phi5")
    print(f"level 5: {len(decs5)} optimal decompositions of phi5", flush=True)
    # lift to w6, carry back to t6
    lifted6 = lift_all(decs5, phi5, B6, rec["b6"], 5, procs, label="phi5 -> w6")
    decs6 = back_to_frame(lifted6, rec["g6"], 6, t6, label="w6 -> t6")
    verify_all(decs6, t6, 6, label="t6")
    print(f"level 6: {len(decs6)} optimal decompositions of g_2 (x) g_4", flush=True)
    # symmetry: S_2 on qubits 0,1 and S_4 on qubits 2..5
    perms = []
    for p01 in itertools.permutations([0, 1]):
        for p25 in itertools.permutations([2, 3, 4, 5]):
            perms.append(list(p01) + list(p25))
    missing = symmetry_closure(decs6, 6, perms)
    out = {"n_phi4": len(decs4), "n_phi5": len(decs5), "n_t6": len(decs6), "symmetry_missing": missing,
           "decs_t6": [{"terms": [{"re": np.rint(t.real).astype(int).tolist(), "im": np.rint(t.imag).astype(int).tolist()} for t in terms],
                        "coef": [[str(c[0]), str(c[1])] for c in coef]} for terms, coef in decs6]}
    with open(f"{SCRATCH}/optdec_t6.json", "w") as fh:
        json.dump(out, fh)
    # final lift to t7 along qubit 2: slice 0 is t6 on qubits (0,1,3,4,5,6), slice 1 is |00> (x) g_4
    B7 = np.kron(sc.g(4), np.array([1, 0, 0, 0], dtype=complex))
    t7 = np.kron(sc.g(4), sc.g(3))
    # in t7 the sliced qubit is qubit 2; move it to qubit 0 by relabeling (0,1,2) -> (1,2,0)
    perm = [1, 2, 0, 3, 4, 5, 6]
    t7p = perm_qubits(t7, perm, 7)
    assert np.array_equal(sc.slice_at(t7p, 0, 7, 0), t6) and np.array_equal(sc.slice_at(t7p, 0, 7, 1), B7)
    lifted7 = lift_all(decs6, t6, B7, 0, 6, procs, label="t6 -> t7")
    decs7 = dedupe(lifted7)
    print(f"level 7: {len(decs7)} five-term decompositions of g_3 (x) g_4 (relabeled)", flush=True)
    if decs7:
        verify_all(decs7, t7p, 7, label="t7")
        out7 = [{"terms": [{"re": np.rint(t.real).astype(int).tolist(), "im": np.rint(t.imag).astype(int).tolist()} for t in terms],
                 "coef": [[str(c[0]), str(c[1])] for c in coef]} for terms, coef in decs7]
        with open(f"{SCRATCH}/dec5_t7.json", "w") as fh:
            json.dump(out7, fh)
        print("VERDICT: gamma(4,5) = 5, explicit five-term decompositions found", flush=True)
    else:
        print("VERDICT: gamma(4,5) = 6, no five-term decomposition of g_3 (x) g_4", flush=True)


if __name__ == "__main__":
    main()
