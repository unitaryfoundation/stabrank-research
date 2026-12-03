#!/usr/bin/env python3
"""All-visible lifts with the C++ kernel along the rotated chain
    phi_4 -> phi_5 -> t_6 = g_2 (x) g_4 -> t_7 = g_3 (x) g_4,
and the decision gamma(4,5) in {5, 6}. See avlift5.py for the frames and the lemma.
Every lifted decomposition is reconstructed and verified exactly in Python.
"""
import hashlib
import itertools
import json
import subprocess
import sys
import time

import numpy as np

SCRATCH = "/private/tmp/claude-501/-Users-vincent-russo-Projects-genesis-stabrank-research/0f34af33-b60b-4c56-93eb-86965d09b070/scratchpad"
sys.path.insert(0, SCRATCH)
import scan_g24_chain as sc  # noqa: E402
import test_phi4 as tp  # noqa: E402
import oneup5 as ou  # noqa: E402
import avlift5 as av  # noqa: E402

THREADS = int(sys.argv[1]) if len(sys.argv) > 1 else 10
SYM_REDUCE_FINAL = True


def vec_str(v):
    return " ".join(f"{int(round(z.real))} {int(round(z.imag))}" for z in v)


def kernel_lift(decs, A, B, bit, m, label):
    """decs: list of (terms, coef) of A on m qubits. Returns lifted (terms, coef) of
    |bit> A + |1-bit> B, deduped, exactly verified."""
    path_in = f"{SCRATCH}/k_lift_{label}.in"
    path_out = f"{SCRATCH}/k_lift_{label}.out"
    with open(path_in, "w") as fh:
        fh.write(f"{m} 1 {len(decs)} 5\n")
        fh.write(vec_str(A) + "\n" + vec_str(B) + "\n")
        for terms, _ in decs:
            for t in terms:
                fh.write(vec_str(t) + "\n")
    t0 = time.time()
    res = subprocess.run([f"{SCRATCH}/liftkernel", path_in, path_out, str(THREADS)], capture_output=True, text=True)
    tail = res.stderr.strip().splitlines()[-1] if res.stderr.strip() else ""
    print(f"   kernel {label}: {tail} ({time.time()-t0:.0f}s)", flush=True)
    assert res.returncode == 0, res.stderr
    sols = [[int(x) for x in l.split()] for l in open(path_out) if l.strip()]
    target = ou.unslice(A, B, bit)
    out = {}
    bad = 0
    for s in sols:
        terms, coef = decs[s[0]]
        lifted = []
        for j in range(5):
            a, b, mu = s[1 + 3 * j: 4 + 3 * j]
            v = np.zeros(1 << m, dtype=complex) if a < 0 else (1j ** mu) * av.pauli_images(terms[j], m)[a * (1 << m) + b]
            lifted.append(ou.unslice(terms[j], v, bit))
        key = frozenset(ou.ray_key(t) for t in lifted)
        if len(key) < 5 or key in out:
            continue
        sol = tp.solve_exact(lifted, target)
        if sol is None or any(sc.qi_zero(c) for c in sol) or not ou.exact_sum_ok(lifted, sol, target):
            bad += 1
            continue
        out[key] = (lifted, sol)
    print(f"   {label}: {len(sols)} raw lifts, {len(out)} distinct verified, {bad} failures", flush=True)
    assert bad == 0
    return list(out.values())


def serialize(decs):
    return [{"terms": [{"re": np.rint(t.real).astype(int).tolist(), "im": np.rint(t.imag).astype(int).tolist()} for t in terms],
             "coef": [[str(c[0]), str(c[1])] for c in coef]} for terms, coef in decs]


def orbit_key(terms, n, perms):
    keys = []
    for p in perms:
        keys.append(tuple(sorted(ou.ray_key(av.perm_qubits(t, p, n)) for t in terms)))
    return min(keys)


def main():
    t_all = time.time()
    chain = json.load(open(f"{SCRATCH}/test_phi4_seed11.json"))
    rec = next(r for r in chain if r["try"] == 2 and r["verdict"] == "phi4 rank 5")
    base = json.load(open(f"{SCRATCH}/oneup_phi4_try2.json"))
    t6 = np.kron(sc.g(4), sc.g(2))
    w6 = av.apply_gates(t6, rec["g6"], 6)
    s6a, s6b = sc.slice_at(w6, 0, 6, rec["b6"]), sc.slice_at(w6, 0, 6, 1 - rec["b6"])
    c6 = sc.content(np.concatenate([s6a, s6b]))
    phi5, B6 = s6a / c6, s6b / c6
    w5 = av.apply_gates(phi5, rec["g5"], 5)
    s5a, s5b = sc.slice_at(w5, 0, 5, rec["b5"]), sc.slice_at(w5, 0, 5, 1 - rec["b5"])
    c5 = sc.content(np.concatenate([s5a, s5b]))
    phi4, B5 = s5a / c5, s5b / c5
    assert np.array_equal(np.rint(phi4.real), np.array(rec["phi4_re"])) and np.array_equal(np.rint(phi4.imag), np.array(rec["phi4_im"]))
    decs4 = [([np.array(t["re"]) + 1j * np.array(t["im"]) for t in d["terms"]], None) for d in base["decs_phi4"]]
    decs4 = [(terms, tp.solve_exact(terms, phi4)) for terms, _ in decs4]
    av.verify_all(decs4, phi4, 4, label="phi4")
    print(f"level 4: {len(decs4)} optimal decompositions of phi4", flush=True)
    # 4 -> 5
    lifted5 = kernel_lift(decs4, phi4, B5, rec["b5"], 4, "4to5")
    decs5 = av.back_to_frame(lifted5, rec["g5"], 5, phi5, label="w5 -> phi5")
    av.verify_all(decs5, phi5, 5, label="phi5")
    print(f"level 5: {len(decs5)} optimal decompositions of phi5 ({time.time()-t_all:.0f}s)", flush=True)
    # 5 -> 6
    lifted6 = kernel_lift(decs5, phi5, B6, rec["b6"], 5, "5to6")
    decs6 = av.back_to_frame(lifted6, rec["g6"], 6, t6, label="w6 -> t6")
    av.verify_all(decs6, t6, 6, label="t6")
    print(f"level 6: {len(decs6)} optimal decompositions of g_2 (x) g_4 ({time.time()-t_all:.0f}s)", flush=True)
    perms = []
    for p01 in itertools.permutations([0, 1]):
        for p25 in itertools.permutations([2, 3, 4, 5]):
            perms.append(list(p01) + list(p25))
    missing = av.symmetry_closure(decs6, 6, perms)
    out6 = {"n_phi4": len(decs4), "n_phi5": len(decs5), "n_t6": len(decs6), "symmetry_missing": missing, "decs_t6": serialize(decs6)}
    blob = json.dumps(out6, sort_keys=True).encode()
    out6["sha256"] = hashlib.sha256(blob).hexdigest()
    json.dump(out6, open(f"{SCRATCH}/optdec_t6.json", "w"))
    print(f"wrote optdec_t6.json sha256 {out6['sha256'][:16]}", flush=True)
    # 6 -> 7 along qubit 2 of t7 (relabeled to qubit 0)
    B7 = np.kron(sc.g(4), np.array([1, 0, 0, 0], dtype=complex))
    t7 = np.kron(sc.g(4), sc.g(3))
    perm = [1, 2, 0, 3, 4, 5, 6]
    t7p = av.perm_qubits(t7, perm, 7)
    assert np.array_equal(sc.slice_at(t7p, 0, 7, 0), t6) and np.array_equal(sc.slice_at(t7p, 0, 7, 1), B7)
    if SYM_REDUCE_FINAL and len(decs6) > 200:
        reps = {}
        for terms, coef in decs6:
            k = orbit_key(terms, 6, perms)
            if k not in reps:
                reps[k] = (terms, coef)
        base6 = list(reps.values())
        print(f"   final lift over {len(base6)} orbit representatives of {len(decs6)} (S_2 x S_4 fixes t7 and the sliced qubit)", flush=True)
    else:
        base6 = decs6
    lifted7 = kernel_lift(base6, t6, B7, 0, 6, "6to7")
    # close under the symmetry (acting on t7p: qubit 0 fixed, qubits 1,2 <-> old 0,1, qubits 3..6 <-> old 2..5)
    perms7 = [[0] + [q + 1 for q in p[:2]] + [q + 1 for q in p[2:]] for p in perms]
    full7 = {}
    for terms, coef in lifted7:
        for p in perms7:
            img = [av.perm_qubits(t, p, 7) for t in terms]
            key = frozenset(ou.ray_key(t) for t in img)
            if key not in full7:
                sol = tp.solve_exact(img, t7p)
                assert sol is not None and ou.exact_sum_ok(img, sol, t7p)
                full7[key] = (img, sol)
    decs7 = list(full7.values())
    print(f"level 7: {len(decs7)} five-term decompositions of g_3 (x) g_4 ({time.time()-t_all:.0f}s)", flush=True)
    if decs7:
        av.verify_all(decs7, t7p, 7, label="t7")
        json.dump({"n": len(decs7), "decs_t7_relabeled": serialize(decs7), "relabel": perm}, open(f"{SCRATCH}/dec5_t7.json", "w"))
        print("VERDICT: gamma(4,5) = 5, explicit five-term decompositions of W_4 (x) W_5 exist", flush=True)
    else:
        print("VERDICT: gamma(4,5) = 6, no five-term decomposition of g_3 (x) g_4", flush=True)


if __name__ == "__main__":
    main()
