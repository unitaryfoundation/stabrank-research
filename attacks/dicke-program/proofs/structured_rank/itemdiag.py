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


if __name__ == "__main__":
    workers = 1
    for a in sys.argv:
        if a.startswith("--workers="):
            workers = int(a.split("=")[1])
    if sys.argv[1] == "classes":
        cmd_classes(sys.argv[2], workers)
