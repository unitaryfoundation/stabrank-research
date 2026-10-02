"""Orbit-symmetric ansatz: decompositions of T^{3t} in the S_3^t model that are invariant (as sets of rays) under a subgroup
G of Gamma = Z_2 wr S_t (A-twists, block permutations).  Then T = sum_O c_O Pi_G d_O, cost = sum |O|.  For each G (random
subgroups up to conjugacy) list the orbits of size <= budget, project, and find the min-cost spanning subset (exhaustive DFS).
usage: uv run python orbsearch.py blocks(e.g. 3,3,3 or 1,1,3,3) budget nsub seed [minorder]"""
import sys, os, time, itertools, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lib, sym
blocks = [int(b) for b in sys.argv[1].split(',')]; t = len(blocks); B, nsub, seed = map(int, sys.argv[2:5]); minorder = int(sys.argv[5]) if len(sys.argv) > 5 else 4
WORKER, NW = (int(sys.argv[6]), int(sys.argv[7])) if len(sys.argv) > 7 else (0, 1)
MAXNODES = float(os.environ.get('MAXNODES', 3e6))
rng = np.random.default_rng(seed); t0 = time.time(); m = sym.Model(t, blocks); tg = m.target
def log(*a): print(f'[{time.time()-t0:6.0f}s]', *a, flush=True)
# abstract group: (a, sigma), a in {0,1}^t, sigma perm; matrix M = Tw(a) @ Pm(sigma); id-perm likewise
TW = [m.gen_twist(j) for j in range(t)]; PERMS = [s for s in itertools.permutations(range(t)) if all(blocks[s[i]] == blocks[i] for i in range(t))]
PM = {s: m.gen_perm(s) for s in PERMS}
def sp(a, s):                                           # signed permutation matrix model, fitted to the convention below
    M = np.zeros((t, t), int)
    for i in range(t): M[i, s[i]] = 1
    return np.diag([(-1) ** x for x in a]) @ M
def mat(a, s):
    M = PM[s][1]
    for j in range(t):
        if a[j]: M = TW[j][1] @ M
    return M
def idperm(a, s):
    p = PM[s][0]
    for j in range(t):
        if a[j]: p = TW[j][0][p]
    return p
ELS = [(a, s) for a in itertools.product([0, 1], repeat=t) for s in PERMS]
SP = {e: sp(*e) for e in ELS}; SPK = {SP[e].tobytes(): e for e in ELS}
def mul(e, f): return SPK[(SP[e] @ SP[f]).tobytes()]
def inv(e): return SPK[SP[e].T.tobytes()]
for _ in range(6):                                      # homomorphism check  mat(e f) = mat(e) mat(f)
    e, f = ELS[rng.integers(len(ELS))], ELS[rng.integers(len(ELS))]
    assert np.allclose(mat(*mul(e, f)), mat(*e) @ mat(*f)), 'convention'
def closure(gens):
    G = {ELS[0]}; fr = [ELS[0]]
    while fr:
        new = []
        for g in fr:
            for h in gens:
                x = mul(h, g)
                if x not in G: G.add(x); new.append(x)
        fr = new
    return frozenset(G)
def canon(G): return min(tuple(sorted(mul(mul(c, g), inv(c)) for g in G)) for c in ELS)

def solve(V, costs, tgv, B, maxnodes, tmax):
    """min total cost (<= B) subset of rows of V whose span contains tgv.  DFS by nondecreasing index in cost order;
    the last element is found by a vectorised parallelism test.  returns (best cost or None, indices, complete?)"""
    order = np.argsort(costs, kind='stable'); V = V[order]; costs = costs[order]; n, D = V.shape; cmin = costs[0]
    best = [B + 1, None]; nodes = [0]; ts = time.time(); trunc = [False]
    def rec(start, chosen, cost, Q, r):
        nodes[0] += 1
        if nodes[0] > maxnodes or time.time() - ts > tmax: trunc[0] = True; return
        budget = best[0] - 1 - cost                       # we want strictly better than best
        if budget < cmin or start >= n: return
        hi = np.searchsorted(costs, budget, side='right')
        if hi <= start: return
        W = V[start:hi]; R = W - (W @ Q.conj()) @ Q.T if Q.shape[1] else W
        nr = np.linalg.norm(R, axis=1); ip = np.abs(R @ r.conj()); rn = np.linalg.norm(r)
        ok = np.flatnonzero((nr > 1e-8) & (np.abs(ip - nr * rn) < 1e-8 * max(1.0, rn)))
        if len(ok):
            j = ok[0]; best[0] = cost + costs[start + j]; best[1] = chosen + [start + j]      # cheapest closing element
            budget = best[0] - 1 - cost
        if budget < 2 * cmin: return
        hi2 = np.searchsorted(costs, budget - cmin, side='right')
        for ii in range(start, hi2):
            if cost + costs[ii] + cmin > best[0] - 1: break
            if nr[ii - start] < 1e-8: continue
            v = R[ii - start] / nr[ii - start]
            rec(ii + 1, chosen + [ii], cost + costs[ii], np.concatenate([Q, v[:, None]], 1), r - v * np.vdot(v, r))
            if trunc[0]: return
    rec(0, [], 0, np.zeros((D, 0), complex), tgv.copy())
    return (best[0] if best[1] is not None else None), ([int(order[i]) for i in best[1]] if best[1] is not None else None), not trunc[0], nodes[0]

seen = set(); done = 0; tries = 0
cand_gens = [[e for e in ELS]]
while done < nsub and tries < 50 * nsub:
    tries += 1
    ng = int(rng.integers(1, 4)); G = closure([ELS[rng.integers(len(ELS))] for _ in range(ng)]) if done or seed else frozenset(ELS)
    if len(G) < minorder: continue
    c = canon(G)
    if c in seen: continue
    seen.add(c); done += 1
    if done % NW != WORKER: continue
    gl = sorted(G); Ms = [mat(*e) for e in gl]; Pi = sum(Ms) / len(Ms)
    U, sv, _ = np.linalg.svd(Pi); Bs = U[:, sv > 0.5]; D = Bs.shape[1]; tgv = Bs.conj().T @ tg
    assert abs(np.linalg.norm(tgv) - np.linalg.norm(tg)) < 1e-9
    # generators for orbit computation: a small generating set
    gens = []; H = frozenset([ELS[0]])
    for e in gl:
        if e not in H: gens.append(e); H = closure(gens)
        if len(H) == len(G): break
    lab = sym.orbits(m.N, [idperm(*e) for e in gens]); u, first, cnt = np.unique(lab, return_index=True, return_counts=True)
    ok = cnt <= B; reps = u[ok]; costs = cnt[ok]
    V = np.array([Bs.conj().T @ (Pi @ m.vec(i)) for i in reps]) if len(reps) else np.zeros((0, D), complex)
    nz = np.linalg.norm(V, axis=1) > 1e-9; V, costs, reps = V[nz], costs[nz], reps[nz]
    # dedupe rays keeping the cheapest
    keys = {}
    for j, k in enumerate(sym.ray_keys(V)) if len(V) else []:
        if k not in keys or costs[j] < costs[keys[k]]: keys[k] = j
    keep = np.array(sorted(keys.values()), int); V, costs, reps = V[keep], costs[keep], reps[keep]
    desc = f'|G|={len(G)} gens={gens} dimV^G={D} orbits={len(u)} cand(<= {B})={len(V)} cost-hist={dict(zip(*np.unique(costs, return_counts=True)))}'
    if len(V) == 0: log(desc, '-> none'); continue
    V = V / np.linalg.norm(V, axis=1)[:, None]
    TMAX = float(os.environ.get('TMAX', 600))
    bc, sol, complete, nn = solve(V, costs, tgv, B, MAXNODES, TMAX)
    status = 'complete' if complete else 'TRUNCATED'
    if bc is None: log(desc, f'-> no solution with cost <= {B} ({status}, {nn} nodes)')
    else:
        log(desc, f'-> COST {bc} ({status}, {nn} nodes) orbit reps {[int(reps[i]) for i in sol]} sizes {[int(costs[i]) for i in sol]}')
        np.savez(os.path.join(HERE, f'orb_b{"".join(map(str, blocks))}_cost{bc}_G{len(G)}_{done}.npz'), gens=np.array([list(e[0]) + list(e[1]) for e in gens]), reps=reps[sol], group=np.array([list(e[0]) + list(e[1]) for e in gl]))
log('finished')
