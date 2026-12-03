#!/usr/bin/env python3
"""Validate casekernel on control 2: case A raw 344, case B2 raw 128 (numpy, fixed lists)."""
import subprocess, sys, time
import numpy as np
SCRATCH = "/private/tmp/claude-501/-Users-vincent-russo-Projects-genesis-stabrank-research/0f34af33-b60b-4c56-93eb-86965d09b070/scratchpad"
sys.path.insert(0, SCRATCH)
import scan_g24_chain as sc, test_phi4 as tp, oneup5 as ou, avlift5 as av

def write_case(path, mode, m, D, A, B, R1, rows):
    with open(path, "w") as fh:
        fh.write(f"{mode} {m} {len(D)} {R1} {len(rows)}\n")
        vec = lambda v: " ".join(f"{int(round(z.real))} {int(round(z.imag))}" for z in v)
        for row in D: fh.write(vec(row) + "\n")
        fh.write(vec(A) + "\n" + vec(B) + "\n")
        for r in rows: fh.write(" ".join(str(int(x)) for x in r) + "\n")

def run_case(path_in, path_out, threads=4):
    t0 = time.time()
    res = subprocess.run([f"{SCRATCH}/casekernel", path_in, path_out, str(threads)], capture_output=True, text=True)
    sys.stderr.write(res.stderr[-1500:])
    assert res.returncode == 0, res.stderr
    return [[int(x) for x in l.split()] for l in open(path_out) if l.strip()], time.time() - t0

if __name__ == "__main__":
    D3 = sc.stabilizer_dictionary(3)
    g2 = sc.g(2); hg2 = sc.apply_1q(g2, sc.H2, 1, 2); wp = np.array([1 - 1j, 1, 1, 0], dtype=complex)
    phi1 = np.kron(wp, hg2)
    ROT = [("S", 0), ("H", 0), ("S", 0), ("S", 2), ("S", 2), ("H", 3)]
    vr = av.apply_gates(phi1, ROT, 4); vr = vr / sc.content(vr)
    A2 = sc.slice_at(vr, 0, 4, 0); B2 = sc.slice_at(vr, 0, 4, 1)
    opt = ou.opt_list(A2, D3, 3)
    print(f"optimal three-term decompositions of A2: {len(opt)} (expected 12)", flush=True)
    Dm = ou.Dict3(3)
    # case A
    write_case(f"{SCRATCH}/k_ctrl2_A.in", 0, 3, D3, A2, B2, 3, [q for q, _ in opt])
    solsA, dt = run_case(f"{SCRATCH}/k_ctrl2_A.in", f"{SCRATCH}/k_ctrl2_A.out")
    print(f"casekernel A: {len(solsA)} raw solutions (numpy 344) in {dt:.0f}s", flush=True)
    # case B2 pairs
    pairs = []
    for q, _ in opt:
        for w in ou.rays_in_span(q, Dm):
            pairs.append(list(q) + [w])
    write_case(f"{SCRATCH}/k_ctrl2_B2.in", 1, 3, D3, A2, B2, 3, pairs)
    solsB, dt = run_case(f"{SCRATCH}/k_ctrl2_B2.in", f"{SCRATCH}/k_ctrl2_B2.out")
    print(f"casekernel B2: {len(solsB)} raw solutions over {len(pairs)} pairs (numpy 128) in {dt:.0f}s", flush=True)
    # exact reconstruction of case A solutions and B2 solutions
    bad = 0
    for s in solsA:
        q, coef = opt[s[0]]
        terms = []
        for j in range(3):
            a, b, mu = s[1 + 3 * j: 4 + 3 * j]
            v = np.zeros(8, dtype=complex) if a < 0 else (1j ** mu) * tp.pauli_apply(a, b, D3[q[j]], 3)
            terms.append(ou.unslice(D3[q[j]], v, 0))
        w = s[-1]
        terms.append(ou.unslice(np.zeros(8, dtype=complex), D3[w], 0))
        sol = tp.solve_exact(terms, vr)
        if sol is None or any(sc.qi_zero(c) for c in sol): bad += 1
    print(f"case A exact reconstruction: {bad} failures of {len(solsA)}", flush=True)
    bad = 0
    for s in solsB:
        pr = pairs[s[0]]; q = pr[:3]; w = pr[3]
        terms = []
        for j in range(3):
            a, b, mu = s[1 + 3 * j: 4 + 3 * j]
            v = np.zeros(8, dtype=complex) if a < 0 else (1j ** mu) * tp.pauli_apply(a, b, D3[q[j]], 3)
            terms.append(ou.unslice(D3[q[j]], v, 0))
        a, b, mu = s[10:13]
        v = np.zeros(8, dtype=complex) if a < 0 else (1j ** mu) * tp.pauli_apply(a, b, D3[w], 3)
        terms.append(ou.unslice(D3[w], v, 0))
        keys = set(ou.ray_key(t) for t in terms)
        if len(keys) < 4:
            continue  # repeated term (same ray twice): not a four-term decomposition
        sol = tp.solve_exact(terms, vr)
        if sol is None or any(sc.qi_zero(c) for c in sol): bad += 1
    print(f"case B2 exact reconstruction: {bad} failures", flush=True)
