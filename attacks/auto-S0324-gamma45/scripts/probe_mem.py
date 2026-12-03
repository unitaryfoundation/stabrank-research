import sys, time, resource
import numpy as np
sys.path.insert(0, "/private/tmp/claude-501/-Users-vincent-russo-Projects-genesis-stabrank-research/0f34af33-b60b-4c56-93eb-86965d09b070/scratchpad")
import scan_g24_chain as sc
D = sc.stabilizer_dictionary(3)
v = np.array([4, 2, -2, -4, 2, 4, 4, 2], dtype=complex) + 1j * np.array([-1, 5, 1, 1, 1, -5, -1, -1])
def rss():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**30
print("rss start", round(rss(), 2))
Rv = sc.content_rows(sc.residues(np.vstack([v[None, :], D]), 0)[1:])
h1, has1, _, _ = sc.hash_rows(Rv)
sc._G.update(Rv=Rv, has1=has1, N=len(D), D=D)
print("has1 count", int(has1.sum()), "rss", round(rss(), 2))
t0 = time.time()
tot3 = tot4 = 0
for s1 in [0, 1, 2, 100, 500]:
    c3, c4, np2 = sc._worker(s1)
    tot3 += len(c3); tot4 += len(c4)
    print(f"s1 {s1}: pairs {np2} c3 {len(c3)} c4 {len(c4)} rss {rss():.2f} GiB t {time.time()-t0:.1f}s", flush=True)
