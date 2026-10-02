"""All-visible lift with exact integer hashing: the complete list of r-term decompositions
of an n-qubit target phi from the complete list of optimal decompositions of a slice
phi_0 of the same rank r (Note 5, Lemma 4, item 4).

phi = |0>_p phi_0 + |1>_p phi_1 along the bit p with chi(phi_0) = r. An r-term
decomposition phi = sum c_j s_j restricts to phi_0 = sum c_j u_j with every u_j nonzero
and the u_j independent (fewer or dependent rays could not span a rank-r vector), so
{c_j u_j} is an optimal decomposition of phi_0, listed; and v_j is 0 or mu P u_j. The
slice equation sum_j c_j v_j = phi_1 is solved by meet in the middle on exact
Gaussian-integer keys after scaling by the common denominator of the coefficients.

Pilot chain: gg_2_3 (list of all four-term decompositions, from the chain or from
oneup.py) -> gg_3_3 (bit 2; all optimal decompositions of psi_{4,4}) -> gg_3_4 (bit 6;
gamma(4,5) >= 5 if none). Records in results/avlift_<target>.json with sha256; every
lifted term passes the direct stabilizer test, the sum is checked exactly, and the terms
are checked independent.
"""
import sys, os, time, json, math
from fractions import Fraction
import numpy as np
import sr
import g3b
from oneup import slice_bit, unslice, dec_key, record_dec
from stabdict import TOL
from rank3 import Paulis

RESULTS = os.path.join(sr.HERE, "results")


def load_list(path):
    """Decompositions from a one-up record (normalized terms + exact coefficients), an
    AllDec/chain record (vec_record terms with coefficients baked in), or an avlift
    record; returns a list of lists of complex term vectors with coefficients baked in,
    plus the exact coefficient data."""
    rec = json.load(open(path))
    out = []
    for d in rec["decompositions"]:
        if isinstance(d, dict):
            terms = []
            for (re_, im_), (cr, ci) in zip(d["terms"], d["coefficients"]):
                t = np.array(re_, dtype=float) + 1j * np.array(im_, dtype=float)
                c = complex(Fraction(cr)) + 1j * complex(Fraction(ci))
                terms.append(c * t)
            out.append(terms)
        else:
            out.append([g3b.vec_from_record(t) for t in d])
    return rec, out


def exact_scaled(terms, phi0):
    """Normalized Gaussian-integer terms, exact coefficients, common denominator D, and the
    integer-scaled terms D c_j t_j (Gaussian integers)."""
    T, co = sr.exact_coefficients(terms, phi0)
    assert co is not None
    den = 1
    for x, y in co:
        den = den * x.denominator // math.gcd(den, x.denominator)
        den = den * y.denominator // math.gcd(den, y.denominator)
    scaled = []
    for t, (x, y) in zip(T, co):
        c = complex(x * den) + 1j * complex(y * den)
        s = c * t
        si = np.rint(s.real).astype(np.int64) + 1j * np.rint(s.imag).astype(np.int64)
        assert np.max(np.abs(si - s)) < 1e-9
        scaled.append(si)
    return T, co, den, scaled


def lifts_int(P, t):
    """{0} u {mu sigma_P t} for a Gaussian-integer vector t, deduplicated exactly."""
    N = P.N
    rows = {np.zeros(N, dtype=np.int64).tobytes() + np.zeros(N, dtype=np.int64).tobytes():
            np.zeros(N, dtype=complex)}
    for a in range(N):
        for b in range(N):
            s = P.sigma(a, b, t)
            for mu in sr.ROOTS:
                v = mu * s
                vr = np.rint(v.real).astype(np.int64)
                vi = np.rint(v.imag).astype(np.int64)
                rows.setdefault(vr.tobytes() + vi.tobytes(), vr + 1j * vi)
    return np.array(list(rows.values()))


def int_keys(M):
    Mr = np.rint(M.real).astype(np.int64)
    Mi = np.rint(M.imag).astype(np.int64)
    assert np.max(np.abs(Mr + 1j * Mi - M)) < 1e-9
    return [Mr[i].tobytes() + Mi[i].tobytes() for i in range(len(M))]


def lift_all(base_decs, phi, n, p, verbose=True):
    """All r-term decompositions of phi whose base slices are the given decompositions of
    phi_0 (complete list assumed). Returns list of term lists (complex, coefficients
    baked in) and the number of patterns."""
    phi0, phi1 = slice_bit(phi, n, p)
    m = n - 1
    P = Paulis(m)
    found = {}
    patterns = 0
    t0 = time.time()
    for di, terms in enumerate(base_decs):
        T, co, den, scaled = exact_scaled(terms, phi0)
        r = len(scaled)
        Ls = [lifts_int(P, t) for t in scaled]
        h = r // 2
        target = den * phi1

        def allsums(lst):
            acc = np.zeros((1, 1 << m), dtype=complex)
            idx = [()]
            for L in lst:
                acc = (acc[:, None, :] + L[None, :, :]).reshape(-1, 1 << m)
                idx = [i + (j,) for i in idx for j in range(len(L))]
            return acc, idx
        SL, iL = allsums(Ls[:h])
        SR, iR = allsums(Ls[h:])
        patterns += len(SL) * len(SR)
        table = {}
        for i, k in enumerate(int_keys(SL)):
            table.setdefault(k, []).append(i)
        need = target[None, :] - SR
        for j, k in enumerate(int_keys(need)):
            for i in table.get(k, []):
                Lsol = [Ls[q][iL[i][q]] for q in range(h)] + [Ls[h + q][iR[j][q]] for q in range(r - h)]
                full = [unslice(s, L, n, p) / den for s, L in zip(scaled, Lsol)]
                assert np.max(np.abs(sum(full) - phi)) < 1e-9
                assert all(sr.is_stabilizer_vector(v) for v in full)
                if np.linalg.matrix_rank(np.array(full).T, tol=1e-7) < r:
                    continue
                found.setdefault(dec_key(full), full)
        if verbose and (di + 1) % 20 == 0:
            print(f"  {di + 1}/{len(base_decs)} base decompositions lifted, {patterns} patterns, "
                  f"{len(found)} found, {time.time() - t0:.0f}s", flush=True)
    return list(found.values()), patterns


def cmd_lift(base_file, target_name, p, label=None, shard=None):
    """shard = (i, k): lift only the base decompositions with index congruent to i mod k and
    write avlift_<label>_shard_i_of_k.json; `merge` combines the k shards."""
    phi, n = g3b.target(target_name)
    phi0, phi1 = slice_bit(phi, n, p)
    rec, base = load_list(base_file)
    for terms in base:
        assert np.max(np.abs(sum(terms) - phi0)) < 1e-7, "base list is not a list of decompositions of the slice"
    complete = rec.get("complete", rec.get("base_complete", False))
    t0 = time.time()
    nbase = len(base)
    if shard:
        base = base[shard[0]::shard[1]]
    print(f"{target_name} (n={n}) sliced at bit {p}: base list {os.path.basename(base_file)} with {nbase} "
          f"decompositions (complete={complete}){f', shard {shard[0]} of {shard[1]}: {len(base)}' if shard else ''}; "
          f"other slice |supp| {g3b.support_size(phi1)}")
    decs, patterns = lift_all(base, phi, n, p)
    out = {"target": target_name, "slice_bit": p, "base_file": os.path.basename(base_file),
           "base_sha256": rec.get("sha256"), "base_complete": bool(complete), "base_count": nbase,
           "shard": list(shard) if shard else None, "shard_base_count": len(base), "r": len(base[0]) if base else None,
           "lift_patterns": patterns, "count": len(decs),
           "decompositions": [record_dec(terms, phi) for terms in decs], "seconds": round(time.time() - t0, 1)}
    out["sha256"] = sr.sha(out)
    os.makedirs(RESULTS, exist_ok=True)
    fn = os.path.join(RESULTS, f"avlift_{label or target_name}" + (f"_shard_{shard[0]}_of_{shard[1]}" if shard else "") + ".json")
    with open(fn, "w") as f:
        json.dump(out, f)
    r = len(base[0]) if base else None
    print(f"{target_name}: {patterns} lift patterns, {len(decs)} {r}-term decompositions ({time.time() - t0:.1f}s); "
          f"written {os.path.basename(fn)} sha256 {out['sha256'][:16]}")
    if shard:
        return out
    if not complete:
        print(f"NOT CERTIFIED: the base list is not marked complete")
    elif decs:
        print(f"DECOMPOSITION FOUND: chi({target_name}) <= {r}")
    else:
        print(f"CERTIFIED chi({target_name}) >= {r + 1} (base sha256 {str(rec.get('sha256'))[:16]}, "
              f"lift sha256 {out['sha256'][:16]})")
    return out


def cmd_merge(label, k):
    """Merge the k shard records of a lift into one record (duplicates removed, every
    decomposition re-verified) and print the decision."""
    shards = [json.load(open(os.path.join(RESULTS, f"avlift_{label}_shard_{i}_of_{k}.json"))) for i in range(k)]
    tgt = shards[0]["target"]
    phi, n = g3b.target(tgt)
    for sh in shards:
        assert sh["target"] == tgt and sh["base_sha256"] == shards[0]["base_sha256"] and sh["slice_bit"] == shards[0]["slice_bit"]
    assert sum(sh["shard_base_count"] for sh in shards) == shards[0]["base_count"]
    found = {}
    for sh in shards:
        for d in sh["decompositions"]:
            terms = [(complex(Fraction(cr)) + 1j * complex(Fraction(ci))) * (np.array(re_, dtype=float) + 1j * np.array(im_, dtype=float))
                     for (re_, im_), (cr, ci) in zip(d["terms"], d["coefficients"])]
            assert np.max(np.abs(sum(terms) - phi)) < 1e-9
            assert all(sr.is_stabilizer_vector(t) for t in terms)
            found.setdefault(dec_key(terms), d)
    out = {"target": tgt, "slice_bit": shards[0]["slice_bit"], "base_file": shards[0]["base_file"],
           "base_sha256": shards[0]["base_sha256"], "base_complete": shards[0]["base_complete"],
           "base_count": shards[0]["base_count"], "lift_patterns": sum(sh["lift_patterns"] for sh in shards),
           "count": len(found), "decompositions": list(found.values()),
           "seconds": sum(sh["seconds"] for sh in shards), "shards": [sh["sha256"] for sh in shards]}
    out["sha256"] = sr.sha(out)
    fn = os.path.join(RESULTS, f"avlift_{label}.json")
    with open(fn, "w") as f:
        json.dump(out, f)
    r = shards[0]["r"]
    print(f"{tgt}: merged {k} shards, {out['lift_patterns']} lift patterns, {len(found)} decompositions, "
          f"{out['seconds']:.0f} s total; written {os.path.basename(fn)} sha256 {out['sha256'][:16]}")
    if not out["base_complete"]:
        print("NOT CERTIFIED: the base list is not marked complete")
    elif found:
        print(f"DECOMPOSITION FOUND: chi({tgt}) <= {r}")
    else:
        print(f"CERTIFIED chi({tgt}) >= {r + 1} (base sha256 {str(out['base_sha256'])[:16]}, lift sha256 {out['sha256'][:16]})")
    return out


def cmd_control_stored44(gg23_file):
    """The stored optimal decomposition of psi_{4,4} (ww_4_4_r4_seed1.npz), compressed to
    gg_3_3, must have its bit-2 slice in the gg_2_3 list and must be recovered by the lift."""
    a, b, terms = sr.load_stored_ww(os.path.join(sr.HERE, "..", "w_tensor_w_data", "ww_4_4_r4_seed1.npz"))
    psi = sr.psi_uncompressed(4, 4)
    T, co = sr.exact_coefficients(terms, psi)
    comp = [(float(x) + 1j * float(y)) * sr.compress(t.astype(complex), 4, 4) for t, (x, y) in zip(T, co)]
    phi, n = g3b.target("gg_3_3")
    assert np.max(np.abs(sum(comp) - phi)) < 1e-9
    base_terms = [slice_bit(t, n, 2)[0] for t in comp]
    key = dec_key(base_terms)
    rec, base = load_list(gg23_file)
    keys = set(dec_key(t) for t in base)
    print(f"stored (4,4) decomposition: base slice in the gg_2_3 list: {key in keys}")
    assert key in keys
    decs, patterns = lift_all([base[[dec_key(t) for t in base].index(key)]], phi, n, 2, verbose=False)
    print(f"  lifts of that base decomposition: {patterns} patterns, {len(decs)} decompositions, stored one "
          f"recovered: {dec_key(comp) in set(dec_key(d) for d in decs)}")
    assert dec_key(comp) in set(dec_key(d) for d in decs)
    return 0


def cmd_control_planted(list_file, target_name, p, seed=1, nplant=3):
    """Plant random lifts on decompositions from the list and recover them."""
    rng = np.random.default_rng(seed)
    phi, n = g3b.target(target_name)
    phi0, phi1 = slice_bit(phi, n, p)
    rec, base = load_list(list_file)
    m = n - 1
    P = Paulis(m)
    for k in range(nplant):
        terms = base[int(rng.integers(len(base)))]
        T, co, den, scaled = exact_scaled(terms, phi0)
        Ls = []
        for s in scaled:
            if rng.random() < 0.3:
                Ls.append(np.zeros(1 << m, dtype=complex))
            else:
                a, b = int(rng.integers(1 << m)), int(rng.integers(1 << m))
                v = sr.ROOTS[int(rng.integers(4))] * P.sigma(a, b, s)
                Ls.append(np.rint(v.real) + 1j * np.rint(v.imag))
        planted = [unslice(s, L, n, p) / den for s, L in zip(scaled, Ls)]
        psi_p = sum(planted)
        decs, patterns = lift_all([terms], psi_p, n, p, verbose=False)
        ok = dec_key(planted) in set(dec_key(d) for d in decs)
        print(f"  planted control {k}: {patterns} patterns, {len(decs)} decompositions of the planted vector, "
              f"planted recovered: {ok}")
        assert ok
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "lift":
        shard = None
        args = [a for a in sys.argv[2:] if not a.startswith("--shard=")]
        for a in sys.argv[2:]:
            if a.startswith("--shard="):
                i, k = a[len("--shard="):].split("/")
                shard = (int(i), int(k))
        cmd_lift(args[0], args[1], int(args[2]), args[3] if len(args) > 3 else None, shard)
    elif cmd == "merge":
        cmd_merge(sys.argv[2], int(sys.argv[3]))
    elif cmd == "control44":
        raise SystemExit(cmd_control_stored44(sys.argv[2]))
    elif cmd == "planted":
        raise SystemExit(cmd_control_planted(sys.argv[2], sys.argv[3], int(sys.argv[4]),
                                             int(sys.argv[5]) if len(sys.argv) > 5 else 1))
    else:
        raise SystemExit(f"unknown command {cmd}")
