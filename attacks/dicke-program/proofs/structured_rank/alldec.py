"""AllDec(phi, 4): every decomposition of a four- or five-qubit vector phi into four
linearly independent stabilizer rays with nonzero coefficients, optimal or not, by the
item method of g3b.py (one item per Hermitian Pauli Q with nonzero X-part and sign).

Soundness at excess one. Let phi = sum_{j<=4} c_j t_j with independent t_j and nonzero
c_j, chi(phi) in {3, 4}. Some t_1 is not a basis vector (|supp phi| > 4), and Lag(t_1)
contains Q with nonzero X-part outside the symmetry group G_phi (a Lagrangian inside
G_phi u Z-type would make phi a ray or t_1 a basis vector). With the sign killing t_1,
v = Pi phi = sum_{j>=2} c_j Pi t_j is nonzero, chi(v) <= 3. Write S' for the terms whose
projections carry a nonzero net coefficient and K' for the rest (t_1 and any group of
terms whose projections cancel); then sum_{K'} c_j t_j = phi - sum_{S'} c_j t_j lies in the
-eps eigenspace of Q.
  chi(v) = 3: |S'| = 3 with independent projections, K' = {t_1}: enumerate_rank3_all(v),
    fibers, residual a ray (g3b's regular path).
  chi(v) = 2: |S'| = 2 (independent pair from enumerate_rank2(v), coefficients fixed,
    residual of rank <= 2 in the eigenspace: enumerate_rank2 after the necessary-condition
    filter) or |S'| = 3 with projections spanning two dimensions (a two-term decomposition
    of v and a third ray in its span, possibly a repeat, one free parameter, residual a
    ray by the one-parameter lemma) or |S'| = 3 independent (as above). This is g3b's
    degenerate path; the only change is that the residual of the pair case may itself be
    a ray (phi has rank 3), whose two-term decompositions are then enumerated as well.
  chi(v) = 1: not handled (refused); it does not occur for the targets run here
    (precheck).
Items with chi(v) = 3 for a rank-3 phi are the free projections; they are run like the
others. The output of `aggregate` is the complete list for the orbit representatives
under the block permutations, extended by the group.
"""
import sys, os, time, json
import numpy as np
import sr
import g3b
from g3b import *  # noqa: F401,F403
from rank3 import Rank3

RESULTS = os.path.join(sr.HERE, "results")


def rank4_item_degenerate_general(R, phi, v, a, b, eps, found, counts):
    """g3b.rank4_item_degenerate without the optimality assertion on the pair residual."""
    N = R.N
    decs3 = g3b.enumerate_rank3_all(R, v)
    counts["three_term_decompositions_of_v"] = len(decs3)
    g3b.fiber_lift_triples(R, phi, decs3, a, b, eps, found, counts)
    two = R.enumerate_rank2(v)
    counts["two_term_decompositions_of_v"] = len(two)
    for r, s in two:
        if not g3b.in_eigenspace(R, r, a, b, eps):
            counts["pairs_outside_eigenspace"] = counts.get("pairs_outside_eigenspace", 0) + 1
            continue
        Fr, Fs = R.T(r, a, b, eps), R.T(s, a, b, eps)
        res = (phi[None, None, :] - Fr[:, None, :] - Fs[None, :, :]).reshape(-1, N)
        nz = (np.abs(res) > TOL).any(axis=1)
        counts["rank2_residual_tests"] += int(nz.sum())
        counts["ray_residuals"] = counts.get("ray_residuals", 0) + int(R.D.is_stab(res[nz]).sum())
        cand = g3b.rank2_filter(R, res[nz])
        counts["rank2_filter_survivors"] = counts.get("rank2_filter_survivors", 0) + int(cand.sum())
        for j in np.flatnonzero(nz)[cand]:
            for p, q in R.enumerate_rank2(res[j]):
                i3, i4 = divmod(int(j), len(Fs))
                g3b.record4(R, phi, [Fr[i3], Fs[i4], p, q], found, counts)
        dirs = g3b.ray_directions_in_span(R, r, s)
        counts["ray_directions"] += len(dirs)
        for w, kr, ks in dirs:
            Fw = R.T(w, a, b, eps)
            for a2 in Fr:
                U = (phi - a2)[None, None, :] - Fs[:, None, :]
                U = np.broadcast_to(U, (len(Fs), len(Fw), N)).reshape(-1, N)
                Dm = (Fw[None, :, :] - kr * a2[None, None, :] - ks * Fs[:, None, :]).reshape(-1, N)
                keep = np.array([(np.abs(Dm[k]) > TOL).any() and not R._proportional(U[k], Dm[k])
                                 for k in range(len(U))])
                rows = np.flatnonzero(keep)
                counts["one_parameter_rows"] += len(rows)
                if len(rows) == 0:
                    continue
                for kk, beta in g3b.one_parameter_batch(R, U[rows], Dm[rows]):
                    k = int(rows[kk])
                    if abs(beta) < TOL or abs(1 - beta * kr) < TOL or abs(1 - beta * ks) < TOL:
                        continue
                    i3, i4 = divmod(k, len(Fw))
                    t1 = U[k] - beta * Dm[k]
                    g3b.record4(R, phi, [(1 - beta * kr) * a2, (1 - beta * ks) * Fs[i3], beta * Fw[i4], t1],
                                found, counts)


# the item driver of g3b looks up this name in its module globals at call time
g3b.rank4_item_degenerate = rank4_item_degenerate_general


def outdir(name):
    return os.path.join(RESULTS, f"alldec4_{name}")


def cmd_item(name, k, force=False):
    phi, n = g3b.target(name)
    od = outdir(name)
    os.makedirs(od, exist_ok=True)
    fn = os.path.join(od, f"item_{k}.json")
    if os.path.exists(fn) and not force:
        print(f"item {k}: present, skipped")
        return
    R = Rank3(n, g3b.get_dict(n))
    a, b, eps = g3b.items(n)[k]
    t0 = time.time()
    rec, found = g3b.rank4_item(R, phi, a, b, eps)
    content = {kk: rec[kk] for kk in rec if kk not in ("seconds",)}
    rec["k"] = k
    rec["target"] = name
    rec["mode"] = "alldec4"
    rec["content_sha256"] = sr.sha(content)
    rec["wall_seconds"] = round(time.time() - t0, 2)
    with open(fn, "w") as f:
        json.dump(rec, f)
    print(f"item {k} {name} Q=({a:0{n}b},{b:0{n}b}) eps={eps}: {rec['status']}, v class {rec['v_class']}, "
          f"4-decs {len(rec.get('four_term_decompositions', []))}, {rec['wall_seconds']}s, "
          f"hash {rec['content_sha256'][:16]}")


def load_items(name, ks):
    """Item records with their content hashes re-verified (the fields added after hashing,
    including "mode", are excluded from the re-hash)."""
    recs, missing = {}, []
    for k in ks:
        fn = os.path.join(outdir(name), f"item_{k}.json")
        if not os.path.exists(fn):
            missing.append(k)
            continue
        rec = json.load(open(fn))
        content = {kk: rec[kk] for kk in rec if kk not in
                   ("seconds", "k", "target", "mode", "content_sha256", "wall_seconds", "lookups")}
        if sr.sha(content) != rec["content_sha256"]:
            raise SystemExit(f"item {k}: content hash mismatch")
        recs[k] = rec
    return recs, missing


def cmd_aggregate(name, recheck=0, seed=0):
    phi, n = g3b.target(name)
    its = g3b.items(n)
    reps = g3b.orbit_representatives(name, n)
    recs, missing = load_items(name, sorted(reps))
    if missing:
        print(f"NOT COMPLETE: {len(missing)} of {len(reps)} representative items missing, first {missing[:10]}")
        return 1
    refused = [k for k, r in recs.items() if r["status"] != "done"]
    R = Rank3(n, g3b.get_dict(n))
    perms = g3b.block_permutations(name)
    for pi in perms:
        assert np.max(np.abs(g3b.perm_vector(phi, pi) - phi)) < 1e-12
    decs = {}
    nrec = 0
    for k, r in recs.items():
        for d in r.get("four_term_decompositions", []):
            nrec += 1
            terms0 = [g3b.vec_from_record(t) for t in d]
            for pi in perms:
                terms = [g3b.perm_vector(t, pi) for t in terms0]
                assert R.D.is_stab(np.array(terms)).all()
                assert np.max(np.abs(sum(terms) - phi)) < 1e-7
                assert np.linalg.matrix_rank(np.array(terms).T, tol=1e-7) == 4
                decs.setdefault(g3b.deckey(terms), terms)
    classes = {}
    for r in recs.values():
        classes[str(r["v_class"])] = classes.get(str(r["v_class"]), 0) + 1
    secs = [r["wall_seconds"] for r in recs.values()]
    print(f"{name} AllDec4: {len(its)} items in {len(reps)} orbits under {len(perms)} block permutations; "
          f"classes {classes}; {len(refused)} refused; {nrec} records, {len(decs)} distinct independent "
          f"four-term decompositions after the group; item seconds min/median/max "
          f"{min(secs):.1f}/{float(np.median(secs)):.1f}/{max(secs):.1f}, total {sum(secs) / 3600:.2f} CPU-h")
    digest = sr.sha(sorted(r["content_sha256"] for r in recs.values()))
    ok = not refused
    if recheck:
        rng = np.random.default_rng(seed)
        ks = sorted(rng.choice(sorted(reps), size=recheck, replace=False).tolist())
        for k in ks:
            a, b, eps = its[k]
            rec, _ = g3b.rank4_item(R, phi, a, b, eps)
            content = {kk: rec[kk] for kk in rec if kk not in ("seconds",)}
            h = sr.sha(content)
            match = h == recs[k]["content_sha256"]
            ok &= match
            print(f"  recheck item {k}: {'matches' if match else 'DIFFERS'}")
    out = {"target": name, "mode": "alldec4", "items": len(its), "representatives": len(reps),
           "refused_items": refused, "digest": digest, "classes": classes, "item_seconds": secs,
           "decompositions": [[g3b.vec_record(t) for t in terms] for terms in decs.values()],
           "complete": not refused}
    out["sha256"] = sr.sha(out)
    with open(os.path.join(RESULTS, f"alldec4_{name}.json"), "w") as f:
        json.dump(out, f)
    print(f"written results/alldec4_{name}.json sha256 {out['sha256'][:16]}")
    return 0 if ok else 1


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "item":
        cmd_item(sys.argv[2], int(sys.argv[3]), force="--force" in sys.argv)
    elif cmd == "aggregate":
        rc = int(sys.argv[3]) if len(sys.argv) > 3 else 0
        seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        raise SystemExit(cmd_aggregate(sys.argv[2], rc, seed))
    elif cmd == "reps":
        name = sys.argv[2]
        _, n = g3b.target(name)
        reps = g3b.orbit_representatives(name, n)
        print(" ".join(str(k) for k in sorted(reps)))
        print(f"# {len(reps)} orbits of {len(g3b.items(n))} items", file=sys.stderr)
    elif cmd == "precheck":
        name = sys.argv[2]
        phi, n = g3b.target(name)
        R = Rank3(n, g3b.get_dict(n))
        cls = {}
        for (a, b, eps) in g3b.items(n):
            c, w = g3b.precheck_item(R, phi, a, b, eps)
            cls[str(c)] = cls.get(str(c), 0) + 1
        print(name, "G_phi", g3b.pauli_symmetries(R.P, phi), "classes", cls)
    else:
        raise SystemExit(f"unknown command {cmd}")
