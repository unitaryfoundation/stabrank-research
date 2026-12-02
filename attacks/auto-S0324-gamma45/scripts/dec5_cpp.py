#!/usr/bin/env python3
"""Drive dec5kernel: write A and the dictionary, run the kernel, confirm candidates exactly,
and write the base-list record in the format of alldec5.py."""
import hashlib, json, subprocess, sys, time
import numpy as np
SCRATCH = "/private/tmp/claude-501/-Users-vincent-russo-Projects-genesis-stabrank-research/0f34af33-b60b-4c56-93eb-86965d09b070/scratchpad"
sys.path.insert(0, SCRATCH)
import scan_g24_chain as sc, test_phi4 as tp, alldec5 as ad

def write_input(A, D, path):
    with open(path, "w") as fh:
        fh.write(f"{len(D)} {D.shape[1]}\n")
        for row in [A] + list(D):
            fh.write(" ".join(f"{int(round(z.real))} {int(round(z.imag))}" for z in row) + "\n")

def run_kernel(A, D, tag, threads=8, pivots=None):
    inp = f"{SCRATCH}/k_{tag}.in"; outp = f"{SCRATCH}/k_{tag}.out"
    write_input(A, D, inp)
    t0 = time.time()
    cmd = [f"{SCRATCH}/dec5kernel", inp, outp, str(threads)]
    res = subprocess.run(cmd, capture_output=True, text=True)
    sys.stderr.write(res.stderr[-2000:])
    assert res.returncode == 0, res.stderr
    cands = [tuple(int(x) for x in l.split()) for l in open(outp) if l.strip()]
    return cands, time.time() - t0

def confirm(cands, A, D):
    decs, nzero = [], 0
    for q in cands:
        sol = tp.solve_exact([D[a] for a in q], A)
        if sol is None:
            continue
        if any(sc.qi_zero(c) for c in sol):
            nzero += 1; continue
        decs.append((q, sol))
    return decs, nzero

if __name__ == "__main__":
    which = sys.argv[1]
    D = sc.stabilizer_dictionary(3)
    recs = json.load(open(f"{SCRATCH}/test_phi4_seed11.json"))
    rec = next(r for r in recs if r["try"] == 2 and r["verdict"] == "phi4 rank 5")
    phi4, rot4, A, B = ad.chain_vectors(rec)
    if which == "validate":
        # compare with the numpy worker on light pivots
        Rv = sc.content_rows(sc.residues(np.vstack([A[None, :], D]), 0)[1:])
        _, has1, _, _ = ad.fcanon(Rv)
        ad._G.update(D=D, Rv=Rv, has1=has1, N=len(D))
        cands, dt = run_kernel(A, D, "full", threads=int(sys.argv[2]) if len(sys.argv) > 2 else 8)
        print(f"kernel: {len(cands)} candidates in {dt:.0f}s", flush=True)
        by_s1 = {}
        for q in cands: by_s1.setdefault(q[0], set()).add(q)
        for s1 in [1000, 1050, 950, 900]:
            t0 = time.time()
            c, w = ad._worker5(s1)
            print(f"   s1 {s1}: numpy {len(c)} vs kernel {len(by_s1.get(s1, set()))}, equal sets: {set(c) == by_s1.get(s1, set())} ({time.time()-t0:.0f}s)", flush=True)
        decs, nzero = confirm(cands, A, D)
        print(f"confirmed: {len(decs)} independent five-term decompositions with nonzero coefficients, {nzero} with a zero coefficient, {len(cands)-len(decs)-nzero} not spanning", flush=True)
        opt4, _ = tp.all_opt4(A, D, procs=4)
        out = {"chain_file": f"{SCRATCH}/test_phi4_seed11.json", "try": 2, "phi4_re": rec["phi4_re"], "phi4_im": rec["phi4_im"],
               "g4": rec["g4"], "b4": rec["b4"],
               "A_re": np.rint(A.real).astype(int).tolist(), "A_im": np.rint(A.imag).astype(int).tolist(),
               "B_re": np.rint(B.real).astype(int).tolist(), "B_im": np.rint(B.imag).astype(int).tolist(),
               "opt4": [{"idx": list(q), "coef": [ad.qi_str(c) for c in sol]} for q, sol in opt4],
               "dec5": [{"idx": list(q), "coef": [ad.qi_str(c) for c in sol]} for q, sol in decs],
               "stats5": {"candidates": len(cands), "zero_coefficient": nzero, "secs": round(dt, 1), "engine": "dec5kernel mod 2^61-1"}}
        blob = json.dumps(out, sort_keys=True).encode()
        out["sha256"] = hashlib.sha256(blob).hexdigest()
        json.dump(out, open(f"{SCRATCH}/alldec5_try2.json", "w"))
        print(f"wrote alldec5_try2.json: opt4 {len(opt4)}, dec5 {len(decs)}, sha256 {out['sha256'][:16]}", flush=True)
