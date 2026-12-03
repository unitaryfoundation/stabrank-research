#!/usr/bin/env python3
"""Validate dec5kernel (sub-dictionaries, against the numpy worker) and liftkernel
(control 2's B1 stage, 11,112 raw solutions)."""
import json, subprocess, sys, time
import numpy as np
SCRATCH = "/private/tmp/claude-501/-Users-vincent-russo-Projects-genesis-stabrank-research/0f34af33-b60b-4c56-93eb-86965d09b070/scratchpad"
sys.path.insert(0, SCRATCH)
import scan_g24_chain as sc, test_phi4 as tp, alldec5 as ad, oneup5 as ou, avlift5 as av, dec5_cpp as dk

def run_dec5(A, D, tag, threads=6):
    cands, dt = dk.run_kernel(A, D, tag, threads=threads)
    return set(cands), dt

def numpy_dec5(A, D):
    Rv = sc.content_rows(sc.residues(np.vstack([A[None, :], D]), 0)[1:])
    _, has1, _, _ = ad.fcanon(Rv)
    ad._G.update(D=D, Rv=Rv, has1=has1, N=len(D))
    out = set()
    for s1 in range(len(D)):
        c, _ = ad._worker5(s1)
        out.update(c)
    return out

def write_lift_input(path, m, mode, decs, A, B, D=None, R=5):
    with open(path, "w") as fh:
        fh.write(f"{m} {mode} {len(decs)} {R}\n")
        def vec(v): return " ".join(f"{int(round(z.real))} {int(round(z.imag))}" for z in v)
        if mode == 0:
            fh.write(f"{len(D)}\n")
            for row in D: fh.write(vec(row) + "\n")
            fh.write(vec(A) + "\n" + vec(B) + "\n")
            for q in decs: fh.write(" ".join(str(int(x)) for x in q) + "\n")
        else:
            fh.write(vec(A) + "\n" + vec(B) + "\n")
            for terms in decs:
                for t in terms: fh.write(vec(t) + "\n")

def run_lift(path_in, path_out, threads=6):
    t0 = time.time()
    res = subprocess.run([f"{SCRATCH}/liftkernel", path_in, path_out, str(threads)], capture_output=True, text=True)
    sys.stderr.write(res.stderr[-1500:])
    assert res.returncode == 0, res.stderr
    sols = [[int(x) for x in l.split()] for l in open(path_out) if l.strip()]
    return sols, time.time() - t0

if __name__ == "__main__":
    D3 = sc.stabilizer_dictionary(3)
    recs = json.load(open(f"{SCRATCH}/test_phi4_seed11.json"))
    rec = next(r for r in recs if r["try"] == 2 and r["verdict"] == "phi4 rank 5")
    phi4, rot4, A, B = ad.chain_vectors(rec)
    # 1. dec5kernel on sub-dictionaries
    rng = np.random.default_rng(3)
    for name, sel in [("first300", np.arange(300)), ("random300", np.sort(rng.choice(1080, 300, replace=False))), ("random400", np.sort(rng.choice(1080, 400, replace=False)))]:
        Dsub = D3[sel]
        t0 = time.time()
        ks, dt = run_dec5(A, Dsub, "sub_" + name)
        t1 = time.time()
        ns = numpy_dec5(A, Dsub)
        print(f"dec5 {name}: kernel {len(ks)} ({dt:.0f}s), numpy {len(ns)} ({time.time()-t1:.0f}s), equal {ks == ns}, kernel-only {len(ks-ns)}, numpy-only {len(ns-ks)}", flush=True)
    # 2. liftkernel on control 2's B1 stage
    g2 = sc.g(2); hg2 = sc.apply_1q(g2, sc.H2, 1, 2); wp = np.array([1 - 1j, 1, 1, 0], dtype=complex)
    phi1 = np.kron(wp, hg2)
    ROT = [("S", 0), ("H", 0), ("S", 0), ("S", 2), ("S", 2), ("H", 3)]
    vr = av.apply_gates(phi1, ROT, 4); vr = vr / sc.content(vr)
    A2 = sc.slice_at(vr, 0, 4, 0); B2 = sc.slice_at(vr, 0, 4, 1)
    decr = ou.dec_list(A2, D3, 4, procs=4)
    print(f"control 2 B1 base list: {len(decr)} (expected 144660)", flush=True)
    write_lift_input(f"{SCRATCH}/k_ctrl2_lift.in", 3, 0, [q for q, _ in decr], A2, B2, D=D3, R=4)
    sols, dt = run_lift(f"{SCRATCH}/k_ctrl2_lift.in", f"{SCRATCH}/k_ctrl2_lift.out")
    print(f"liftkernel on control 2 B1: {len(sols)} raw solutions (expected 11112) in {dt:.0f}s", flush=True)
    # reconstruct and verify a sample exactly
    bad = 0
    for s in sols[:300]:
        d = s[0]; q, coef = decr[d]
        terms = []
        for j in range(4):
            a, b, mu = s[1 + 3 * j: 4 + 3 * j]
            u = D3[q[j]]
            v = np.zeros(8, dtype=complex) if a < 0 else (1j ** mu) * tp.pauli_apply(a, b, u, 3)
            terms.append(ou.unslice(u, v, 0))
        if not ou.exact_sum_ok(terms, coef, vr): bad += 1
    print(f"exact check of 300 sampled lifts: {bad} failures", flush=True)
    # 3. soundness sample of the full 15.4M candidate list: 2000 random candidates solve exactly with nonzero coefficients
    cands = [tuple(int(x) for x in l.split()) for l in open(f"{SCRATCH}/k_full.out")]
    print(f"full list: {len(cands)} candidates", flush=True)
    pick = rng.choice(len(cands), 2000, replace=False)
    ok = zero = none = 0
    for i in pick:
        sol = tp.solve_exact([D3[a] for a in cands[i]], A)
        if sol is None: none += 1
        elif any(sc.qi_zero(c) for c in sol): zero += 1
        else: ok += 1
    print(f"sample of 2000 candidates: {ok} genuine, {zero} zero coefficient, {none} not spanning", flush=True)
