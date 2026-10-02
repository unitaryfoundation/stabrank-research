"""Drivers.  usage (from stabrank/):  uv run python ../attacks/round13-pairs/run_pairs.py MODE
MODE = tables   : build and cache the k=1 pair tables for n=2,3,4
       test     : planted positive/negative controls at n=4 (k=2) and n=3
       t4       : is T^4 a sum of 2 Pauli pairs?  (b=3, would give exponent 1/3)
       t5       : positive control: T^5 as 3 pairs (true, QPG's cat_6 decomposition)
       t6       : is T^6 a sum of 3 Pauli pairs?  (b=5, would give exponent log2(3)/5 = 0.317)
"""
import sys, os, time, pickle, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pairlib as P

MODE = sys.argv[1]
SC = P.SC
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'); os.makedirs(OUT, exist_ok=True)


def load_tables(ns):
    tabs = {}
    for n in ns:
        f = SC + f'pairtable{n}.npy'
        if not os.path.exists(f):
            print(f'building pair table n={n}', flush=True)
            np.save(f, P.build_pair_table(n, SC + f'stab{n}.npy'))
        tabs[n] = np.load(f)
        print(f'pair table n={n}: {len(tabs[n])} keys', flush=True)
    return tabs


if MODE == 'tables':
    load_tables([2, 3, 4])
    sys.exit()

if MODE == 'test':
    tabs = load_tables([2, 3, 4])
    proj = {4: P.Projector(4), 3: P.Projector(3)}
    solver = P.PairSolver(tabs, proj)
    rng = np.random.default_rng(5)
    S4 = np.load(SC + 'stab4.npy'); PT4 = P.PauliTables(4)
    def random_pair(n, S, PT):
        t = P.exact_stab(S[rng.integers(len(S))])
        allv = PT.apply_all(t)
        while True:
            u = allv[rng.integers(4 ** n)]
            if P.key(u) != P.key(t):
                break
        return t + np.conj(P.w) * rng.choice(P.LAMS) * u, t, u
    # k=1 table sanity
    v, t, u = random_pair(4, S4, PT4)
    assert P.in_table(tabs[4], P.key(v * (0.3 + 0.7j))) and P.in_table(tabs[4], P.key(t))
    assert not P.in_table(tabs[4], P.key(t + 0.5 * u))
    print('k=1 table: ok', flush=True)
    # planted 2-pair vectors at n=4 and random combinations that are not
    for trial in range(3):
        v1, *_ = random_pair(4, S4, PT4); v2, *_ = random_pair(4, S4, PT4)
        psi = (rng.standard_normal() + 1j * rng.standard_normal()) * v1 + (rng.standard_normal() + 1j * rng.standard_normal()) * v2
        t0 = time.time(); ok, wit = solver.le_pairs(psi, 4, 2)
        print(f'planted 2 pairs n=4: {ok} ({time.time()-t0:.1f}s)', flush=True); assert ok
    for trial in range(2):
        s = [P.exact_stab(S4[i]) for i in rng.integers(len(S4), size=4)]
        psi = sum((rng.standard_normal() + 1j * rng.standard_normal()) * x for x in s)
        t0 = time.time(); ok, wit = solver.le_pairs(psi, 4, 2)
        print(f'random 4 stabilizer states n=4 (generic): {ok} ({time.time()-t0:.1f}s)', flush=True)
    # T^2 = 2 singletons (true), T^2 = 1 pair (false), T^3 <= 2 pairs (?)
    print('T^2 one pair:', P.in_table(tabs[2], P.key(P.Tn(2))))
    ok, wit = solver.le_pairs(P.Tn(3), 3, 2); print('T^3 <= 2 pairs/singletons:', ok, flush=True)
    sym = P.TSymmetry(4); sym.self_test(); print('symmetry self-test n=4: ok', flush=True)
    sys.exit()

if MODE == 't4':
    tabs = load_tables([3])
    solver = P.PairSolver(tabs, {4: P.Projector(4)})
    t0 = time.time(); ok, wit = solver.le_pairs(P.Tn(4), 4, 2)
    print(f'T^4 as <= 2 Pauli pairs: {ok} ({time.time()-t0:.1f}s)', flush=True)
    if ok:
        for c, v in wit:
            print(c, np.round(v, 4))
    pickle.dump(dict(ok=ok, wit=wit), open(os.path.join(OUT, 't4_2pairs.pkl'), 'wb'))
    sys.exit()

if MODE in ('t5', 't6'):
    n = 5 if MODE == 't5' else 6
    tabs = load_tables([3, 4])
    proj = {4: P.Projector(4), 5: P.Projector(5)}
    solver = P.PairSolver(tabs, proj)
    sym = P.TSymmetry(n); sym.self_test(); print(f'symmetry self-test n={n}: ok', flush=True)
    orbits = sym.pauli_orbits()
    print(f'{len(orbits)} orbits of signed {n}-qubit Paulis', flush=True)
    psi = P.Tn(n)
    # cheap set C^{(2)}: term-side (Q,sigma) such that Pi_{-sigma Q} psi is <= 2 pairs (n-1 qubits)
    C = set(); table = []
    for orb in orbits:
        x, z, s = orb[0]
        nm = P.pauli_name(x, z, n)
        U, sigma = P.clifford_to_Zlast(nm)
        A, B, beta = P.slices(psi, n, U, -s, sigma)
        t0 = time.time(); ok, wit = solver.le_pairs(A, n - 1, 2)
        print(f'class {"+" if s>0 else "-"}{nm} (term sign; orbit {len(orb)}): projection <= 2 pairs: {ok} ({time.time()-t0:.1f}s)', flush=True)
        table.append((s, nm, len(orb), ok))
        if ok:
            C |= set(orb)
    print(f'cheap set: {len(C)} signed Paulis', flush=True)
    pickle.dump(dict(table=table, C=C), open(os.path.join(OUT, f'{MODE}_cheap.pkl'), 'wb'))
    t0 = time.time()
    V, info = solver.vocabulary(C, n)
    print(f'vocabulary: {len(V)} rays ({sum(1 for i in info if i[0]=="single")} singletons) ({time.time()-t0:.0f}s)', flush=True)
    np.save(os.path.join(OUT, f'{MODE}_vocab.npy'), V)
    if len(V) == 0:
        print(f'T^{n} as 3 Pauli pairs: False (empty vocabulary)', flush=True); sys.exit()
    psi_n = psi / np.linalg.norm(psi)
    M = np.eye(2 ** n) - np.outer(psi_n, psi_n.conj())
    t0 = time.time()
    ok, wit = solver.span3(psi, V, M, info, sym.orbit_reps_on_rays)
    print(f'T^{n} as <= 3 Pauli pairs: {ok} ({time.time()-t0:.0f}s)', flush=True)
    if ok:
        for c, v in wit:
            print(c, np.round(v, 4))
    pickle.dump(dict(ok=ok, wit=wit, table=table), open(os.path.join(OUT, f'{MODE}_result.pkl'), 'wb'))
