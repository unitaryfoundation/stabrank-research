import sys, time, json, resource
import numpy as np
sys.path.insert(0, "/private/tmp/claude-501/-Users-vincent-russo-Projects-genesis-stabrank-research/0f34af33-b60b-4c56-93eb-86965d09b070/scratchpad")
import scan_g24_chain as sc, alldec5 as ad, test_phi4 as tp
recs = json.load(open(ad.CHAIN_FILE))
rec = next(r for r in recs if r["try"] == 2 and r["verdict"] == "phi4 rank 5")
D = sc.stabilizer_dictionary(3)
phi4, rot4, A, B = ad.chain_vectors(rec)
print("A", np.rint(A.real).astype(int).tolist(), np.rint(A.imag).astype(int).tolist())
Rv = sc.content_rows(sc.residues(np.vstack([A[None, :], D]), 0)[1:])
_, has1, _, _ = ad.fcanon(Rv)
ad._G.update(D=D, Rv=Rv, has1=has1, N=len(D))
tot = 0
for s1 in [0, 1, 300, 700]:
    t0 = time.time()
    cands, work = ad._worker5(s1)
    dt = time.time() - t0
    ok = 0; zero = 0
    for q in cands:
        sol = tp.solve_exact([D[a] for a in q], A)
        if sol is None: continue
        if any(sc.qi_zero(c) for c in sol): zero += 1
        else: ok += 1
    print(f"s1 {s1}: {len(cands)} candidates, {ok} five-term decs, {zero} zero-coef, {work/1e6:.0f}e6 rows, {dt:.1f}s, rss {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/2**30:.2f} GiB", flush=True)
