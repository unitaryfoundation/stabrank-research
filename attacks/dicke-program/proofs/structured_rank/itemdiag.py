"""Diagnostics for the item method at rank 5 on a five-qubit target (g_2 (x) g_3): the exact
rank class of every item projection, the sub-item classes of every projection, and the
Lagrangian-coverage scan that decides which item classes can be skipped.

Skip argument. A k-term decomposition phi = sum c_j t_j with independent terms is listed at
the item (Q, eps) of every pair (t_j, Q) with t_j not a basis vector, Q in Lag(t_j) with
nonzero X-part, Q not in G_phi, and eps the sign with Pi^eps_Q t_j = 0. If no stabilizer
state t has all its such (Q, eps) inside a set B of items, then every decomposition has a
term with an item outside B, and the items of B may be skipped without loss. The scan lists
the states all of whose X-nonzero Lagrangian items lie in B, for B = the class-2 items of
the target (top level) and, per projection v, for B_v = the sub-items of class <= 1.

Usage: itemdiag.py classes NAME [--workers W]   -> results/itemdiag_NAME.json
       itemdiag.py coverage NAME K1,K2 [--workers W] -> results/itemdiag_NAME_coverage_kK.json per K
The coverage command counts the Pauli symmetry items of the level's target as skipped (nothing
is listed at them), and enumerates directly every decomposition all of whose terms are covered
states or basis vectors, which the item run adds back when it skips the classes.
"""
import sys, os, time, json
import numpy as np
import sr
import g3b
import slicedec as S
from rank3 import Rank3

RESULTS = os.path.join(sr.HERE, "results")


def exact_rank_class(R, v):
    """chi(v) in {1, 2, 3, 4+} for a nonzero v on <= 5 qubits, with 4+ meaning >= 4."""
    if R.is_stab(v):
        return 1
    if g3b.support_size(v) <= 2 or R.rank_le_2(v):
        return 2
    if g3b.support_size(v) <= 3 or R.search(v, verbose=False, stop_at_first=True):
        return 3
    return 4


def lagrangian_bits(n):
    """For every dictionary state on n qubits and every Hermitian Pauli (a, b) != (0, 0): whether
    sigma_(a,b) s = +- s, and the sign. Returns (inlag (K, 4^n) bool, sign (K, 4^n) int8)."""
    re, im = S.states(n)
    W = re.astype(np.float32) + 1j * im.astype(np.float32)
    K, N = W.shape
    P = g3b.Paulis(n)
    inlag = np.zeros((K, N * N), dtype=bool)
    sign = np.zeros((K, N * N), dtype=np.int8)
    for a in range(N):
        Wa = W[:, P.x ^ a]
        for b in range(N):
            if a == 0 and b == 0:
                continue
            ph = (1j) ** (P.pc[a & b] % 4)
            Sv = ph * P.H[b][None, :] * Wa
            plus = (np.abs(Sv - W) < 0.5).all(axis=1)
            minus = (np.abs(Sv + W) < 0.5).all(axis=1)
            inlag[:, a * N + b] = plus | minus
            sign[plus, a * N + b] = 1
            sign[minus, a * N + b] = -1
    return inlag, sign


def item_index_map(n):
    """(a, b, eps) -> index in g3b.items(n), and the X-nonzero mask over Pauli indices."""
    its = g3b.items(n)
    return {it: k for k, it in enumerate(its)}, its


def covered_states(inlag, sign, bad_items, n):
    """States all of whose X-nonzero Lagrangian items (Q, killing sign) lie in bad_items (a set
    of item indices of g3b.items(n)); returns the list of state indices."""
    N = 1 << n
    idx, its = item_index_map(n)
    bad = np.zeros((N * N, 2), dtype=bool)          # [pauli, sign index] with sign index 0: eps=+1, 1: eps=-1
    for k in bad_items:
        a, b, eps = its[k]
        bad[a * N + b, 0 if eps == 1 else 1] = True
    xnz = np.array([(p // N) != 0 for p in range(N * N)])
    # a state with sigma s = +s is killed by eps = -1 (Pi^{-1}), with sigma s = -s by eps = +1
    kill_minus = inlag & (sign == 1) & xnz[None, :]        # items (p, eps=-1)
    kill_plus = inlag & (sign == -1) & xnz[None, :]        # items (p, eps=+1)
    has_any = (kill_minus | kill_plus).any(axis=1)
    good_minus = kill_minus & ~bad[:, 1][None, :]
    good_plus = kill_plus & ~bad[:, 0][None, :]
    has_good = (good_minus | good_plus).any(axis=1)
    return np.flatnonzero(has_any & ~has_good), int((~has_any).sum())


def _sub_task(args):
    name, k = args
    phi, n = g3b.target(name)
    R = Rank3(n, S.get_dict(n))
    a, b, eps = g3b.items(n)[k]
    cls, v = g3b.precheck_item(R, phi, a, b, eps)
    rec = {"k": k, "item": [a, b, eps], "class": str(cls)}
    if cls in (2, 3):
        rec["exact_class"] = exact_rank_class(R, v)
        sub = {}
        bad = []
        for kk, (a2, b2, e2) in enumerate(g3b.items(n)):
            c2, w = g3b.precheck_item(R, v, a2, b2, e2)
            sub[str(c2)] = sub.get(str(c2), 0) + 1
            if c2 == 1:
                bad.append(kk)
        rec["sub_classes"] = sub
        rec["sub_class1_items"] = bad
        rec["pauli_symmetries_of_v"] = len(g3b.pauli_symmetries(R.P, v))
    return rec


def cmd_classes(name, workers=1):
    phi, n = g3b.target(name)
    t0 = time.time()
    reps = g3b.orbit_representatives(name, n)
    ks = sorted(reps)
    print(f"{name}: {len(g3b.items(n))} items, {len(ks)} representatives under the block permutations", flush=True)
    if workers > 1:
        import multiprocessing as mp
        with mp.get_context("fork").Pool(workers) as pool:
            recs = list(pool.imap_unordered(_sub_task, [(name, k) for k in ks]))
    else:
        recs = [_sub_task((name, k)) for k in ks]
    recs.sort(key=lambda r: r["k"])
    hist = {}
    for r in recs:
        key = f"{r['class']}/{r.get('exact_class', '-')}"
        hist[key] = hist.get(key, 0) + len(reps[r["k"]])
    print(f"top-level classes (precheck/exact, counted over all items): {hist} ({time.time() - t0:.0f}s)", flush=True)
    subh = {}
    for r in recs:
        for c, m in r.get("sub_classes", {}).items():
            subh[c] = subh.get(c, 0) + m * len(reps[r["k"]])
    print(f"sub-item classes summed over all items: {subh}", flush=True)
    # skip scan at the top level: states whose X-nonzero Lagrangian items are all class 2
    inlag, sign = lagrangian_bits(n)
    print(f"Lagrangians of {len(inlag)} states computed ({time.time() - t0:.0f}s)", flush=True)
    bad_top = [k for r in recs if r.get("exact_class") == 2 for k in reps[r["k"]]]
    cov, basis_like = covered_states(inlag, sign, set(bad_top), n)
    print(f"top level: {len(bad_top)} class-2 items; states with every X-nonzero Lagrangian item of class 2: {len(cov)}; "
          f"states with no X-nonzero Lagrangian element (basis vectors): {basis_like}", flush=True)
    # sub-level: per projection v, states whose Lagrangian items are all of sub-class <= 1
    worst = 0
    percov = {}
    for r in recs:
        if "sub_class1_items" not in r:
            continue
        bad = set(r["sub_class1_items"])
        if not bad:
            percov[r["k"]] = 0
            continue
        c, _ = covered_states(inlag, sign, bad, n)
        percov[r["k"]] = int(len(c))
        worst = max(worst, len(c))
    print(f"sub-level: per representative, states with every X-nonzero Lagrangian item of sub-class 1: max {worst}, "
          f"nonzero at {sum(1 for v in percov.values() if v)} of {len(percov)} representatives ({time.time() - t0:.0f}s)", flush=True)
    out = {"target": name, "representatives": ks, "records": recs, "top_hist": hist, "sub_hist": subh,
           "class2_items": bad_top, "top_covered_states": [int(x) for x in cov], "sub_covered_counts": percov,
           "seconds": round(time.time() - t0, 1)}
    out["sha256"] = sr.sha(out)
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, f"itemdiag_{name}.json"), "w") as f:
        json.dump(out, f)
    print(f"written results/itemdiag_{name}.json sha256 {out['sha256'][:16]}")



# ----------------------------------------------------------------------------- coverage certificate

def sym_items(P, v, n):
    """Items (Q, eps) of g3b.items(n) with Pi^eps_Q v in {0, v} (Q a Pauli symmetry of v, or the
    projection trivial): no decomposition of v is listed there, so they count as skipped."""
    out = []
    for kk, (a, b, eps) in enumerate(g3b.items(n)):
        w = P.proj(a, b, eps, v)
        if not (np.abs(w) > 1e-7).any() or np.max(np.abs(w - v)) < 1e-7:
            out.append(kk)
    return out


def complement_decs(target, state_idx, k, n):
    """All decompositions of target into k independent rays with nonzero coefficients whose terms
    all lie in the given dictionary states (indices) or are basis vectors: float screen over the
    k-subsets, exact confirmation (slicedec.solve_exact, Collector)."""
    import itertools
    N = 1 << n
    vecs = [S.state_vec(n, int(i)) for i in state_idx]
    keys = set(S.ray_key(v) for v in vecs)
    for x in range(N):
        e = np.zeros(N, dtype=complex); e[x] = 1
        if S.ray_key(e) not in keys:
            vecs.append(e); keys.add(S.ray_key(e))
    M = len(vecs)
    target = S.gint(target)
    col = S.Collector(target, n)
    if M < k:
        return col, 0
    A_all = np.array(vecs)                                     # (M, N)
    combos = itertools.combinations(range(M), k)
    tested = 0
    while True:
        chunk = list(itertools.islice(combos, 20000))
        if not chunk:
            break
        tested += len(chunk)
        C = np.array(chunk)                                    # (B, k)
        A = A_all[C]                                           # (B, k, N)
        G = np.einsum("bik,bjk->bij", A.conj(), A)             # (B, k, k)
        rhs = np.einsum("bik,k->bi", A.conj(), target)          # (B, k)
        det = np.abs(np.linalg.det(G))
        ok = det > 1e-6
        if not ok.any():
            continue
        c = np.linalg.solve(G[ok], rhs[ok][..., None])[..., 0]  # (B', k)
        res = np.einsum("bi,bik->bk", c, A[ok]) - target[None, :]
        good = (np.abs(res).max(axis=1) < 1e-6) & (np.abs(c).min(axis=1) > 1e-6)
        for q in np.flatnonzero(good):
            U = [vecs[i] for i in C[ok][q]]
            sol = S.solve_exact(U, target)
            if sol is None or sol[1]:
                continue
            c0 = sol[0]
            den = S.common_denominator(c0)
            Cc = S.frac_to_gint_scaled(c0, den)
            col.add(den, [Cc[j] * U[j] for j in range(k)])
    return col, tested


def _cov_task(args):
    """Sub-level coverage at one block-permutation representative: bad = class-1 sub-items u
    symmetry sub-items of v; covered states; complement decompositions of v into k - 1 terms."""
    name, k, rec = args
    phi, n = g3b.target(name)
    R = Rank3(n, S.get_dict(n))
    a, b, eps = rec["item"]
    v = R.P.proj(a, b, eps, phi)
    v2 = S.gint(2 * v)                                         # integral target (2 Pi phi)
    sym = sym_items(R.P, v, n)
    bad1 = list(rec.get("sub_class1_items", []))
    bad = set(bad1) | set(sym)
    inlag, sign = _COV["inlag"], _COV["sign"]
    cov, basis_like = covered_states(inlag, sign, bad, n)
    out = {"k": rec["k"], "item": rec["item"], "exact_class": rec.get("exact_class"), "sym_subitems": sym,
           "class1_subitems": bad1, "covered_states": [int(x) for x in cov], "basis_like": basis_like}
    if bad1:
        col, tested = complement_decs(v2, cov, k - 1, n)
        decs = list(col.found.values())
        out["complement_subsets_tested"] = tested
        out["complement_decompositions"] = S.record(decs)
        out["complement_count"] = len(decs)
    return out


_COV = {}


def cmd_coverage(name, ks, workers=1):
    """The coverage certificate for the item run AllDec(name, k) with the class-2 items skipped
    at the top level and the class-1 sub-items skipped at the sub-level (both with the symmetry
    items counted as skipped): the covered states at each level, and the direct enumeration of
    every decomposition all of whose terms are covered states or basis vectors (those are the
    decompositions the skipped items could miss; the item run adds them back)."""
    phi, n = g3b.target(name)
    t0 = time.time()
    diag = json.load(open(os.path.join(RESULTS, f"itemdiag_{name}.json")))
    recs = diag["records"]
    reps = g3b.orbit_representatives(name, n)
    R = Rank3(n, S.get_dict(n))
    inlag, sign = lagrangian_bits(n)
    _COV["inlag"], _COV["sign"] = inlag, sign
    print(f"Lagrangians of {len(inlag)} states computed ({time.time() - t0:.0f}s)", flush=True)
    # top level: class-2 items and the symmetry items of phi
    sym_top = sym_items(R.P, phi, n)
    bad_top = sorted(set(kk for r in recs if r.get("exact_class") == 2 for kk in reps[r["k"]]) | set(sym_top))
    cov_top, basis_like = covered_states(inlag, sign, set(bad_top), n)
    print(f"top level: {len(bad_top)} skipped items ({len(sym_top)} symmetry items); covered states {len(cov_top)} "
          f"({time.time() - t0:.0f}s)", flush=True)
    for k in ks:
        tk = time.time()
        col, tested = complement_decs(phi, cov_top, k, n)
        top_decs = list(col.found.values())
        print(f"k = {k}: {tested} {k}-subsets of covered u basis tested, {len(top_decs)} decompositions of phi "
              f"({time.time() - tk:.0f}s)", flush=True)
        # sub-level, at every block representative (the complement is enumerated where class-1 sub-items exist)
        tasks = [(name, k, r) for r in recs if "sub_class1_items" in r]
        if workers > 1:
            import multiprocessing as mp
            with mp.get_context("fork").Pool(workers) as pool:
                subs = list(pool.imap_unordered(_cov_task, tasks))
        else:
            subs = [_cov_task(t) for t in tasks]
        subs.sort(key=lambda r: r["k"])
        worst = max((len(r["covered_states"]) for r in subs if r["class1_subitems"]), default=0)
        ncomp = sum(r.get("complement_count", 0) for r in subs)
        print(f"k = {k} sub-level: {len(subs)} representatives, {sum(1 for r in subs if r['class1_subitems'])} with class-1 "
              f"sub-items; covered states max {worst}; complement decompositions of v in total {ncomp} "
              f"({time.time() - tk:.0f}s)", flush=True)
        out = {"target": name, "k": k, "diag_sha256": diag["sha256"], "top_skipped_items": bad_top, "top_sym_items": sym_top,
               "top_covered_states": [int(x) for x in cov_top], "top_basis_like": basis_like,
               "top_complement_subsets_tested": tested, "top_complement_decompositions": S.record(top_decs),
               "top_complement_count": len(top_decs), "skipped_classes": [2], "skipped_subclasses": [1],
               "sub": subs, "seconds": round(time.time() - t0, 1)}
        out["sha256"] = sr.sha(out)
        fn = os.path.join(RESULTS, f"itemdiag_{name}_coverage_k{k}.json")
        with open(fn, "w") as f:
            json.dump(out, f)
        print(f"written results/{os.path.basename(fn)} sha256 {out['sha256'][:16]}", flush=True)

if __name__ == "__main__":
    workers = 1
    for a in sys.argv:
        if a.startswith("--workers="):
            workers = int(a.split("=")[1])
    if sys.argv[1] == "classes":
        cmd_classes(sys.argv[2], workers)
    elif sys.argv[1] == "coverage":
        cmd_coverage(sys.argv[2], [int(x) for x in sys.argv[3].split(",")], workers)
