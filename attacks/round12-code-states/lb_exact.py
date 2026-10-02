"""Step 2: exact decision 'rank <= 4 or >= 5' for the projected targets SA could not decompose, by the C++
projection enumeration (levels 2-4), on orbit representatives under the qubit permutations fixing psi.
usage: lb_exact.py a b c [time_limit_s]"""
import sys, os, time, pickle, itertools, numpy as np
from multiprocessing import Pool
os.environ.setdefault('RANK_DATA_DIR', '/private/tmp/claude-501/-Users-farrokhlabib-Documents-github-analytic-rank/a0fdd138-3c5a-4081-8338-86f29236c486/scratchpad')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'round10-nonpauli'))
from codestates import code_state
a, b, c = map(int, sys.argv[1:4]); TL = float(sys.argv[4]) if len(sys.argv) > 4 else 1500.0
psi = code_state(a, b, c); n = 5
_L = None
def work(key):
    global _L
    from rank4lib import clifford_to_Zlast, slices
    if _L is None:
        from cpp_levels import build
        _L = build()
    nm, eps = key; U, sigma = clifford_to_Zlast(nm); A, B, beta = slices(psi, n, U, eps, sigma); t0 = time.time()
    allidx = list(range(2 * (4 ** 4 - 1)))
    if _L.subspaces(4, A, 1): return key, 'cheap', 1, time.time() - t0
    if _L.spanning_pairs(4, A): return key, 'cheap', 2, time.time() - t0
    for m in (3, 4):
        # existence is enough for 'cheap': a short budget first, the full one only if nothing has been found yet
        for tl in (20.0, TL):
            W, done = _L.subspaces_using_limited(4, A, m, allidx, tl)
            if len(W): return key, 'cheap', m, time.time() - t0
            if done: break
        if not done: return key, 'unknown', m, time.time() - t0
    return key, 'noncheap', 5, time.time() - t0
if __name__ == '__main__':
    st = pickle.load(open(os.path.join(HERE, f"lb_{a}{b}{c}_step1.pkl"), 'rb'))
    perms = []
    for p in itertools.permutations(range(n)):
        v = np.transpose(psi.reshape([2] * n), p).reshape(-1)
        if abs(abs(np.vdot(v, psi)) - 1) < 1e-9: perms.append(p)
    print(f"{len(perms)} qubit permutations fix psi", flush=True)
    unknown = [(nm, eps) for nm, res in st.items() for eps, r in res.items() if r is None]
    orbit_of = {}; reps = []
    for key in unknown:
        if key in orbit_of: continue
        nm, eps = key; orb = set()
        for p in perms:
            # transposing axes by p sends tensor factor p[i] to position i
            orb.add((''.join(nm[p[i]] for i in range(n)), eps))
        for o in orb: orbit_of[o] = key
        reps.append(key)
    print(f"{len(unknown)} undecided signed Paulis in {len(reps)} orbits; exact enumeration with time limit {TL:.0f}s each", flush=True)
    t0 = time.time(); OUT = os.path.join(HERE, f"lb_{a}{b}{c}_exact.pkl"); cnt = {}
    out = pickle.load(open(OUT, 'rb')) if os.path.exists(OUT) else {}
    reps = [r for r in reps if r not in out]; print(f"resuming: {len(out)} signed Paulis already decided, {len(reps)} orbits to go", flush=True)
    with Pool(10) as pool:
        for i, (key, status, m, dt) in enumerate(pool.imap_unordered(work, reps)):
            cnt[status] = cnt.get(status, 0) + 1
            for o, r in orbit_of.items():
                if r == key: out[o] = status
            if i % 20 == 0 or status != 'noncheap': print(f"  [{i+1}/{len(reps)}] {key}: {status} (m={m}, {dt:.0f}s)  totals {cnt}  elapsed {time.time()-t0:.0f}s", flush=True)
            pickle.dump(out, open(OUT, 'wb'))
    print(f"done: {cnt}; {len(out)} signed Paulis decided ({time.time()-t0:.0f}s)", flush=True)
