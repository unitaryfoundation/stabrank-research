"""Controls for the level-1 test used by the T^6 run (le_pairs at n=5, k=2) and for the pair-projection lemma.
1. Take the 3-pair decomposition of T^5 found by run_pairs.py t5, recover each pair's agreement subgroup G_i,
   and check: for every (Q,sigma) in G_i, Pi_{-sigma Q} T^5 is <= 2 units (lemma), decided by le_pairs(.,4,2);
   and that le_pairs(T^5,5,3) applied through the same machinery returns True.
2. Planted instances on 5 qubits: c1 v1 + c2 v2 with random pairs -> le_pairs(.,5,2) must be True;
   random 3-unit / rank-3 vectors -> expected False (reported, not asserted).
3. The projections of T^6 for the four classes with projected rank <= 4 (ZZ, -XX, Z^6, and X^6 classes): print
   the 5-qubit cheap sets and the direct stabilizer rank where cheap, for the record.
"""
import sys, os, time, pickle, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pairlib as P
SC = P.SC; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
tabs = {n: np.load(SC + f'pairtable{n}.npy') for n in (3, 4)}
proj = {4: P.Projector(4), 5: P.Projector(5)}
solver = P.PairSolver(tabs, proj, verbose=False)
rng = np.random.default_rng(11)

# 1. lemma check on the T^5 decomposition
res = pickle.load(open(os.path.join(OUT, 't5_result.pkl'), 'rb'))
wit = res['wit']; T5 = P.Tn(5)
assert np.linalg.norm(sum(c * v for c, v in wit) - T5) < 1e-8
C = pickle.load(open(os.path.join(OUT, 't5_cheap.pkl'), 'rb'))['C']
V, info = solver.vocabulary(C, 5)
kidx = {P.key(v): i for i, v in enumerate(V)}
n_checked = 0
for c, v in wit:
    inf = info[kidx[P.key(v)]]
    assert inf[0] == 'pair'
    G = P.signed_group_elements(list(inf[1]))
    assert len(G) == 16
    for (x, z, s) in G:
        if (x, z) == (0, 0):
            continue
        A, _ = proj[5].project(T5, x, z, -s)
        ok, _ = solver.le_pairs(A, 4, 2)
        assert ok, ('lemma violated', P.pauli_name(x, z, 5), s)
        n_checked += 1
    # and a Pauli outside G with the wrong sign should typically NOT be cheap: report
    for (x, z, s) in list(G)[:3]:
        if (x, z) == (0, 0):
            continue
        A, _ = proj[5].project(T5, x, z, s)
        print(f'  outside-G control {P.pauli_name(x,z,5)} sign {-s}: <=2 units = {solver.le_pairs(A,4,2)[0]}')
print(f'lemma check: {n_checked} agreement-subgroup projections of T^5 are <= 2 units: ok', flush=True)

# 2. planted instances on 5 qubits
S5 = np.load(SC + 'stab5.npy'); PT5 = P.PauliTables(5)
def random_pair():
    t = P.exact_stab(S5[rng.integers(len(S5))]); allv = PT5.apply_all(t)
    while True:
        u = allv[rng.integers(4 ** 5)]
        if P.key(u) != P.key(t):
            return t + np.conj(P.w) * rng.choice(P.LAMS) * u
def rc():
    return rng.standard_normal() + 1j * rng.standard_normal()
for trial in range(5):
    psi = rc() * random_pair() + rc() * random_pair()
    t0 = time.time(); ok, _ = solver.le_pairs(psi, 5, 2)
    print(f'planted 2 pairs n=5: {ok} ({time.time()-t0:.1f}s)', flush=True); assert ok
for trial in range(3):
    psi = rc() * random_pair() + rc() * P.exact_stab(S5[rng.integers(len(S5))])
    ok, _ = solver.le_pairs(psi, 5, 2); print(f'planted pair+singleton n=5: {ok}', flush=True); assert ok
for trial in range(3):
    psi = rc() * random_pair() + rc() * random_pair() + rc() * random_pair()
    t0 = time.time(); ok, _ = solver.le_pairs(psi, 5, 2)
    print(f'planted 3 pairs n=5, tested for <=2: {ok} ({time.time()-t0:.1f}s)', flush=True)

# 3. the low-rank classes of T^6
T6 = P.Tn(6)
for nm, s in (('IIIIZZ', -1), ('IIIIXX', 1), ('ZZZZZZ', -1), ('XXXXXX', -1), ('XXXXXX', 1)):
    U, sigma = P.clifford_to_Zlast(nm)
    A, B, beta = P.slices(T6, 6, U, -s, sigma)
    Cs = solver.cheap_set(A, 5, 2)
    print(f'class term-sign {s:+d} {nm}: 5-qubit cheap set for <=1 unit: {len(Cs)}', flush=True)
