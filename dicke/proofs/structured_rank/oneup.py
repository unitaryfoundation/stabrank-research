"""One-up lift: all r-term decompositions of an n-qubit target phi from a slice phi_0 of
rank r - 1, for r = 4 (the prototype gg_2_2 -> gg_2_3, that is, (3,3) -> (3,4)).

Let phi = |0>_p phi_0 + |1>_p phi_1 along the qubit p, chi(phi_0) = r - 1, and let
phi = sum_{j<=r} c_j s_j be a decomposition into r independent stabilizer rays with
nonzero coefficients, s_j = |0> u_j + |1> v_j. Then sum_j c_j u_j = phi_0, and exactly
one of the following holds (sr note, Proposition 3):
  (A) one u_j is zero; the other r - 1 terms c_j u_j form an optimal decomposition of
      phi_0 (from the complete list), each v_j is 0 or mu P u_j (Note 5, Lemma 4), and
      the invisible term is |1> (x) (phi_1 - sum c_j v_j), which must be a stabilizer ray;
  (B2) all u_j are nonzero and span an (r-1)-dimensional space: any maximal independent
      subset is an optimal decomposition B of phi_0 and the remaining ray w lies in
      span(B); with w = sum_j beta_j t_j (t_j the terms of B with their coefficients) the
      coefficients are 1 - c beta_j on B and c on w, c a free nonzero parameter, and the
      slice equation sum_j (1 - c beta_j) v_j + c v_w = phi_1 says sum_j v_j - phi_1 is
      proportional to sum_j beta_j v_j - v_w, with ratio c;
  (B1) all u_j are nonzero and independent: {c_j u_j} is an independent r-term
      decomposition of phi_0 (not optimal), from AllDec(phi_0, r) (alldec.py), and the
      lift is the meet-in-the-middle slice equation of g3b.
Every decomposition found is verified (stabilizer terms, exact sum, independence) and
recorded with normalized Gaussian-integer terms and exact Q(i) coefficients.
"""
import sys, os, time, json
import numpy as np
import sr
import g3b
from stabdict import TOL
from rank3 import Rank3, Paulis

RESULTS = os.path.join(sr.HERE, "results")


def slice_bit(v, n, p):
    """Slices of an n-qubit vector along bit p: (x_p = 0, x_p = 1) on n - 1 qubits."""
    N1 = 1 << (n - 1)
    ys = np.arange(N1)
    low = ys & ((1 << p) - 1)
    high = ys >> p
    x0 = low | (high << (p + 1))
    return v[x0].copy(), v[x0 | (1 << p)].copy()


def unslice(v0, v1, n, p):
    N1 = 1 << (n - 1)
    ys = np.arange(N1)
    low = ys & ((1 << p) - 1)
    high = ys >> p
    x0 = low | (high << (p + 1))
    out = np.zeros(1 << n, dtype=complex)
    out[x0] = v0
    out[x0 | (1 << p)] = v1
    return out


def proportional_ratio(A, C):
    """Row-wise: ratio rho with A = rho C (nan where not proportional or C = 0 or A = 0)."""
    K, N = A.shape
    nzA = np.abs(A) > TOL
    f = np.argmax(nzA, axis=1)
    rows = np.arange(K)
    Af, Cf = A[rows, f], C[rows, f]
    ok = nzA.any(axis=1) & (np.abs(Cf) > TOL)
    rho = np.where(ok, Af / np.where(ok, Cf, 1.0), np.nan)
    good = ok & (np.max(np.abs(rho[:, None] * C - A), axis=1) < 1e-7)
    return np.where(good, rho, np.nan)


def record_dec(terms, phi):
    """Normalized terms and exact coefficients; verifies the identity."""
    T, co = sr.exact_coefficients(terms, phi)
    assert co is not None
    assert all(sr.is_stabilizer_vector(t.astype(complex)) for t in T)
    assert np.linalg.matrix_rank(np.array(T).T.astype(complex), tol=1e-7) == len(T)
    return {"terms": [[t.real.astype(int).tolist(), t.imag.astype(int).tolist()] for t in T],
            "coefficients": [[str(x), str(y)] for x, y in co]}


def dec_key(terms):
    keys = []
    for t in terms:
        f = int(np.flatnonzero(np.abs(t) > TOL)[0])
        g = t / t[f]
        keys.append(tuple(np.rint(g.real).astype(int).tolist() + np.rint(g.imag).astype(int).tolist()))
    return tuple(sorted(keys))


def one_up(target_name, p, alldec_file=None, verbose=True):
    phi, n = g3b.target(target_name)
    return one_up_vec(phi, n, p, target_name, alldec_file, verbose)


def one_up_vec(phi, n, p, target_name, alldec_file=None, verbose=True, write=True):
    phi0, phi1 = slice_bit(phi, n, p)
    m = n - 1
    Dm = g3b.get_dict(m)
    Rm = Rank3(m, Dm)
    t0 = time.time()
    assert not Rm.rank_le_2(phi0), "base rank is not 3"
    opt = g3b.enumerate_rank3_all(Rm, phi0)
    print(f"{target_name} sliced at bit {p}: base |supp| {g3b.support_size(phi0)} with {len(opt)} optimal "
          f"(three-term) decompositions, other slice |supp| {g3b.support_size(phi1)} ({time.time() - t0:.1f}s)")
    found = {}
    stats = {"A_patterns": 0, "A_found": 0, "B2_rays_in_span": [], "B2_patterns": 0, "B2_found": 0,
             "B1_decompositions": 0, "B1_patterns": 0, "B1_found": 0}

    def add(terms, case):
        assert np.max(np.abs(sum(terms) - phi)) < 1e-7
        assert all(sr.is_stabilizer_vector(t) for t in terms)
        if np.linalg.matrix_rank(np.array(terms).T, tol=1e-7) < len(terms):
            return False
        key = dec_key(terms)
        if key not in found:
            found[key] = (terms, case)
            stats[f"{case}_found"] += 1
        return True

    # ---------------------------------------------------------------- case A
    for key, terms in opt.items():
        Ls = [g3b.lifts_of(Rm, t) for t in terms]
        S = Ls[0][:, None, None, :] + Ls[1][None, :, None, :] + Ls[2][None, None, :, :]
        S = S.reshape(-1, 1 << m)
        res = phi1[None, :] - S
        stats["A_patterns"] += len(res)
        good = Dm.is_stab(res)
        for j in np.flatnonzero(good):
            i0, rem = divmod(int(j), len(Ls[1]) * len(Ls[2]))
            i1, i2 = divmod(rem, len(Ls[2]))
            full = [unslice(terms[0], Ls[0][i0], n, p), unslice(terms[1], Ls[1][i1], n, p),
                    unslice(terms[2], Ls[2][i2], n, p), unslice(np.zeros(1 << m, complex), res[j], n, p)]
            add(full, "A")
    if verbose:
        print(f"  case A: {stats['A_patterns']} patterns, {stats['A_found']} decompositions ({time.time() - t0:.1f}s)")

    # ---------------------------------------------------------------- case B2
    allstates = np.array([g3b.decode_state(Dm, i) for i in range(Dm.size)])
    for key, terms in opt.items():
        M = np.array(terms).T                                   # (N, 3)
        Qb, _ = np.linalg.qr(M)
        proj = allstates @ Qb.conj()                            # (K, 3)
        resid = allstates - proj @ Qb.T
        inspan = np.max(np.abs(resid), axis=1) < 1e-7
        rays = allstates[inspan]
        stats["B2_rays_in_span"].append(int(inspan.sum()))
        Ls = [g3b.lifts_of(Rm, t) for t in terms]
        V = Ls[0][:, None, None, :] + Ls[1][None, :, None, :] + Ls[2][None, None, :, :]
        shape3 = (len(Ls[0]), len(Ls[1]), len(Ls[2]))
        A = (V - phi1).reshape(-1, 1 << m)
        for w in rays:
            beta, *_ = np.linalg.lstsq(M, w, rcond=None)
            assert np.max(np.abs(M @ beta - w)) < 1e-7
            Bp = (beta[0] * Ls[0][:, None, None, :] + beta[1] * Ls[1][None, :, None, :]
                  + beta[2] * Ls[2][None, None, :, :]).reshape(-1, 1 << m)
            Lw = g3b.lifts_of(Rm, w)
            for v4 in Lw:
                C = Bp - v4[None, :]
                stats["B2_patterns"] += len(C)
                rho = proportional_ratio(A, C)
                for j in np.flatnonzero(~np.isnan(rho)):
                    c4 = rho[j]
                    lam = 1 - c4 * beta
                    if np.min(np.abs(lam)) < TOL or abs(c4) < TOL:
                        continue
                    i0, rem = divmod(int(j), shape3[1] * shape3[2])
                    i1, i2 = divmod(rem, shape3[2])
                    full = [lam[0] * unslice(terms[0], Ls[0][i0], n, p), lam[1] * unslice(terms[1], Ls[1][i1], n, p),
                            lam[2] * unslice(terms[2], Ls[2][i2], n, p), c4 * unslice(w, v4, n, p)]
                    add(full, "B2")
    if verbose:
        print(f"  case B2: rays in span per base decomposition {stats['B2_rays_in_span']}, {stats['B2_patterns']} "
              f"patterns, {stats['B2_found']} new decompositions ({time.time() - t0:.1f}s)")

    # ---------------------------------------------------------------- case B1
    if alldec_file:
        agg = json.load(open(alldec_file))
        assert agg["complete"], "AllDec list is not complete (refused items)"
        decs = {}
        for d in agg["decompositions"]:
            terms = [g3b.vec_from_record(t) for t in d]
            assert np.max(np.abs(sum(terms) - phi0)) < 1e-7
            decs[g3b.deckey(terms)] = terms
        stats["B1_decompositions"] = len(decs)
        sols, checked = g3b.lift_decompositions(Rm, decs, phi1, verbose=False)
        stats["B1_patterns"] = checked
        for key, terms, Lsol in sols:
            full = [unslice(t, L, n, p) for t, L in zip(terms, Lsol)]
            add(full, "B1")
        if verbose:
            print(f"  case B1: {len(decs)} independent four-term decompositions of the base, {checked} patterns, "
                  f"{stats['B1_found']} new decompositions ({time.time() - t0:.1f}s)")
        stats["B1_source_sha256"] = agg["sha256"]
    out = {"target": target_name, "slice_bit": p, "base_optimal_decompositions": len(opt), "stats": stats,
           "complete": bool(alldec_file), "distinct": len(found),
           "decompositions": [dict(record_dec(terms, phi), case=case) for terms, case in found.values()],
           "seconds": round(time.time() - t0, 1)}
    out["sha256"] = sr.sha(out)
    fn = os.path.join(RESULTS, f"oneup_{target_name}.json")
    if write:
        os.makedirs(RESULTS, exist_ok=True)
        with open(fn, "w") as f:
            json.dump(out, f)
    cases = {}
    for _, c in found.values():
        cases[c] = cases.get(c, 0) + 1
    print(f"{target_name}: {len(found)} distinct four-term decompositions, by first-found case {cases}; "
          f"complete={out['complete']}; {"written " + os.path.basename(fn) if write else "not written"} sha256 {out['sha256'][:16]} "
          f"({time.time() - t0:.1f}s)")
    return out


def cmd_planted(seed, nplant=3):
    """Planted controls of type (A): phi = sum_{j<=3} c_j (|0> u_j + |1> v_j) + |1> (x) w on
    five qubits with random four-qubit stabilizer states u_j, w, random lifts v_j, and random
    coefficients, redrawn until the base slice has rank 3; the one-up lift (cases A and B2)
    must list the planted decomposition. The invisible term makes the planted decomposition
    one of type (A) by construction."""
    rng = np.random.default_rng(seed)
    m = 4
    n = 5
    Dm = g3b.get_dict(m)
    Rm = Rank3(m, Dm)
    P = Paulis(m)
    pool = np.array([1, -1, 1j, 2, 1 + 1j, -2, 3, -1j])
    done = 0
    draws = 0
    while done < nplant:
        draws += 1
        us = [g3b.decode_state(Dm, int(rng.integers(Dm.size))) for _ in range(3)]
        cs = [pool[int(rng.integers(len(pool)))] for _ in range(3)]
        phi0 = sum(c * u for c, u in zip(cs, us))
        if np.linalg.matrix_rank(np.array(us).T, tol=1e-7) < 3 or Rm.rank_le_2(phi0):
            continue
        vs = []
        for u in us:
            if rng.random() < 0.3:
                vs.append(np.zeros(1 << m, complex))
            else:
                a, b = int(rng.integers(1 << m)), int(rng.integers(1 << m))
                vs.append(sr.ROOTS[int(rng.integers(4))] * P.sigma(a, b, u))
        w = g3b.decode_state(Dm, int(rng.integers(Dm.size))) * pool[int(rng.integers(len(pool)))]
        terms = [c * unslice(u, v, n, 4) for c, u, v in zip(cs, us, vs)] + [unslice(np.zeros(1 << m, complex), w, n, 4)]
        if np.linalg.matrix_rank(np.array(terms).T, tol=1e-7) < 4:
            continue
        phi = sum(terms)
        out = one_up_vec(phi, n, 4, f"planted_{seed}_{done}", None, verbose=False, write=False)
        keys = load_keys_from_records(out["decompositions"])
        ok = dec_key(terms) in keys
        print(f"  planted control seed {seed} #{done} (draw {draws}): base |supp| {g3b.support_size(phi0)}, "
              f"{out['distinct']} decompositions of type A or B2 found, planted recovered: {ok}")
        assert ok
        done += 1
    return 0


def load_keys_from_records(recs):
    keys = set()
    for d in recs:
        terms = []
        for re_, im_ in d["terms"]:
            terms.append(np.array(re_, dtype=float) + 1j * np.array(im_, dtype=float))
        keys.add(dec_key(terms))
    return keys


def cmd_compare(oneup_file, chain_file):
    """Compare the one-up list with the chain's item-method list of the same target."""
    A = json.load(open(oneup_file))
    B = json.load(open(chain_file))
    ka = load_keys_from_records(A["decompositions"])
    kb = set()
    for d in B["decompositions"]:
        terms = [g3b.vec_from_record(t) for t in d]
        kb.add(dec_key(terms))
    print(f"one-up: {len(ka)} decompositions (complete={A['complete']}); chain: {len(kb)} "
          f"(complete={B.get('complete')}); common {len(ka & kb)}, only one-up {len(ka - kb)}, only chain {len(kb - ka)}")
    return 0 if ka == kb else 1


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "run":
        one_up(sys.argv[2], int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else None)
    elif cmd == "compare":
        raise SystemExit(cmd_compare(sys.argv[2], sys.argv[3]))
    elif cmd == "planted":
        raise SystemExit(cmd_planted(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 3))
