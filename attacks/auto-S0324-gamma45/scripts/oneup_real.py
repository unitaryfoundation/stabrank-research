#!/usr/bin/env python3
"""The one-up lift at the rotated four-qubit slice phi4' = |b> A + |1-b> B of the chain
(try 2), with the C++ kernels: case B1 from the 15.4 M independent five-term candidates
(liftkernel, index mode), case A and case B2 from the 1,967 optimal decompositions of A
(casekernel). Every output is reconstructed and verified exactly in Python; the result is
the complete list of optimal decompositions of phi4, carried back through the inverse of
the level-4 Clifford, written to oneup_phi4_try2.json.
"""
import hashlib
import json
import subprocess
import sys
import time

import numpy as np

SCRATCH = "/private/tmp/claude-501/-Users-vincent-russo-Projects-genesis-stabrank-research/0f34af33-b60b-4c56-93eb-86965d09b070/scratchpad"
sys.path.insert(0, SCRATCH)
import scan_g24_chain as sc  # noqa: E402
import test_phi4 as tp  # noqa: E402
import alldec5 as ad  # noqa: E402
import oneup5 as ou  # noqa: E402
import avlift5 as av  # noqa: E402

THREADS = int(sys.argv[1]) if len(sys.argv) > 1 else 10


def vec_str(v):
    return " ".join(f"{int(round(z.real))} {int(round(z.imag))}" for z in v)


import os
ASSEMBLE = os.environ.get("ASSEMBLE") == "1"


def run(binary, path_in, path_out, label):
    t0 = time.time()
    if ASSEMBLE and os.path.exists(path_out):
        print(f"   {label}: reusing {path_out}", flush=True)
        return [[int(x) for x in l.split()] for l in open(path_out) if l.strip()]
    res = subprocess.run([f"{SCRATCH}/{binary}", path_in, path_out, str(THREADS)], capture_output=True, text=True)
    tail = res.stderr.strip().splitlines()[-1] if res.stderr.strip() else ""
    print(f"   {label}: {tail} ({time.time()-t0:.0f}s)", flush=True)
    assert res.returncode == 0, res.stderr
    return [[int(x) for x in l.split()] for l in open(path_out) if l.strip()]


def option_vec(u, a, b, mu, m):
    if a < 0:
        return np.zeros(1 << m, dtype=complex)
    return (1j ** mu) * tp.pauli_apply(a, b, u, m)


def main():
    t_all = time.time()
    recs = json.load(open(f"{SCRATCH}/test_phi4_seed11.json"))
    rec = next(r for r in recs if r["try"] == 2 and r["verdict"] == "phi4 rank 5")
    D3 = sc.stabilizer_dictionary(3)
    phi4, rot4, A, B = ad.chain_vectors(rec)
    bit = rec["b4"]
    assert np.array_equal(ou.unslice(A, B, bit), rot4)
    print(f"A = {np.rint(A.real).astype(int).tolist()} + i {np.rint(A.imag).astype(int).tolist()}", flush=True)
    print(f"B = {np.rint(B.real).astype(int).tolist()} + i {np.rint(B.imag).astype(int).tolist()}", flush=True)
    opt4, _ = tp.all_opt4(A, D3, procs=4)
    print(f"optimal four-term decompositions of A: {len(opt4)}", flush=True)
    assert len(opt4) == rec["n_opt4_phi3"]
    found = []   # (terms, case)

    # ---- case B1: liftkernel on the candidate five-sets
    cands = [l.split() for l in open(f"{SCRATCH}/k_full.out") if l.strip()]
    print(f"five-term candidates: {len(cands)}", flush=True)
    if not (ASSEMBLE and os.path.exists(f"{SCRATCH}/k_real_B1.out")):
      with open(f"{SCRATCH}/k_real_B1.in", "w") as fh:
        fh.write(f"3 0 {len(cands)} 5\n{len(D3)}\n")
        for row in D3:
            fh.write(vec_str(row) + "\n")
        fh.write(vec_str(A) + "\n" + vec_str(B) + "\n")
        for q in cands:
            fh.write(" ".join(q) + "\n")
    solsB1 = run("liftkernel", f"{SCRATCH}/k_real_B1.in", f"{SCRATCH}/k_real_B1.out", "case B1 kernel")
    print(f"   case B1 raw solutions: {len(solsB1)}", flush=True)
    for s in solsB1:
        q = [int(x) for x in cands[s[0]]]
        terms = [ou.unslice(D3[q[j]], option_vec(D3[q[j]], *s[1 + 3 * j: 4 + 3 * j], 3), bit) for j in range(5)]
        found.append((terms, "B1"))

    # ---- case A: casekernel mode 0
    with open(f"{SCRATCH}/k_real_A.in", "w") as fh:
        fh.write(f"0 3 {len(D3)} 4 {len(opt4)}\n")
        for row in D3:
            fh.write(vec_str(row) + "\n")
        fh.write(vec_str(A) + "\n" + vec_str(B) + "\n")
        for q, _ in opt4:
            fh.write(" ".join(str(int(x)) for x in q) + "\n")
    solsA = run("casekernel", f"{SCRATCH}/k_real_A.in", f"{SCRATCH}/k_real_A.out", "case A kernel")
    print(f"   case A raw solutions: {len(solsA)}", flush=True)
    for s in solsA:
        q, _ = opt4[s[0]]
        terms = [ou.unslice(D3[q[j]], option_vec(D3[q[j]], *s[1 + 3 * j: 4 + 3 * j], 3), bit) for j in range(4)]
        terms.append(ou.unslice(np.zeros(8, dtype=complex), D3[s[-1]], bit))
        found.append((terms, "A"))

    # ---- case B2: casekernel mode 1 over (basis, w) pairs
    Dm = ou.Dict3(3)
    pairs = []
    for q, _ in opt4:
        for w in ou.rays_in_span(q, Dm):
            pairs.append(list(q) + [w])
    print(f"   case B2 pairs (basis, ray in span): {len(pairs)}", flush=True)
    with open(f"{SCRATCH}/k_real_B2.in", "w") as fh:
        fh.write(f"1 3 {len(D3)} 4 {len(pairs)}\n")
        for row in D3:
            fh.write(vec_str(row) + "\n")
        fh.write(vec_str(A) + "\n" + vec_str(B) + "\n")
        for pr in pairs:
            fh.write(" ".join(str(int(x)) for x in pr) + "\n")
    solsB2 = run("casekernel", f"{SCRATCH}/k_real_B2.in", f"{SCRATCH}/k_real_B2.out", "case B2 kernel")
    print(f"   case B2 raw solutions: {len(solsB2)}", flush=True)
    for s in solsB2:
        pr = pairs[s[0]]
        terms = [ou.unslice(D3[pr[j]], option_vec(D3[pr[j]], *s[1 + 3 * j: 4 + 3 * j], 3), bit) for j in range(4)]
        terms.append(ou.unslice(D3[pr[4]], option_vec(D3[pr[4]], *s[13:16], 3), bit))
        found.append((terms, "B2"))

    # ---- dedupe, exact coefficients, verification
    seen = {}
    for terms, case in found:
        key = frozenset(ou.ray_key(t) for t in terms)
        if len(key) < 5 or key in seen:
            continue
        seen[key] = (terms, case)
    print(f"distinct candidate decompositions: {len(seen)} from {len(found)} raw", flush=True)
    D4 = ou.Dict3(4)
    decs = []
    bad = 0
    cases = {"A": 0, "B1": 0, "B2": 0}
    for key, (terms, case) in seen.items():
        sol = tp.solve_exact(terms, rot4)
        ok = sol is not None and all(not sc.qi_zero(c) for c in sol)
        ok = ok and ou.exact_sum_ok(terms, sol, rot4) and ou.independent(terms)
        ok = ok and all(D4.index_of_ray(t) is not None for t in terms)
        if not ok:
            bad += 1
            continue
        cases[case] += 1
        decs.append((terms, sol))
    print(f"verified optimal decompositions of the rotated phi4: {len(decs)}, failures {bad}, cases {cases}", flush=True)
    assert bad == 0
    # ---- carry back to phi4
    back = av.back_to_frame(decs, rec["g4"], 4, phi4, label="w4 -> phi4")
    av.verify_all(back, phi4, 4, label="phi4")
    out = {"source_chain": f"{SCRATCH}/test_phi4_seed11.json", "try": 2, "cases": cases, "n": len(back),
           "raw": {"B1": len(solsB1), "A": len(solsA), "B2": len(solsB2)}, "n_candidates_B1": len(cands),
           "decs_phi4": [{"terms": [{"re": np.rint(t.real).astype(int).tolist(), "im": np.rint(t.imag).astype(int).tolist()} for t in terms],
                          "coef": [[str(c[0]), str(c[1])] for c in coef]} for terms, coef in back]}
    blob = json.dumps(out, sort_keys=True).encode()
    out["sha256"] = hashlib.sha256(blob).hexdigest()
    with open(f"{SCRATCH}/oneup_phi4_try2.json", "w") as fh:
        json.dump(out, fh)
    print(f"wrote oneup_phi4_try2.json: {len(back)} optimal decompositions of phi4, sha256 {out['sha256'][:16]} ({time.time()-t_all:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
