import sys, os, pickle, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pairlib as P
SC = P.SC; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
tabs = {n: np.load(SC + f'pairtable{n}.npy') for n in (3, 4)}
proj = {4: P.Projector(4), 5: P.Projector(5)}
solver = P.PairSolver(tabs, proj, verbose=True)
res = pickle.load(open(os.path.join(OUT, 't5_result.pkl'), 'rb')); wit = res['wit']; T5 = P.Tn(5)
C = pickle.load(open(os.path.join(OUT, 't5_cheap.pkl'), 'rb'))['C']
V, info = solver.vocabulary(C, 5); kidx = {P.key(v): i for i, v in enumerate(V)}
pairs = []
for c, v in wit:
    inf = info[kidx[P.key(v)]]; gens = list(inf[1]); (gx, gz), lam = inf[2], inf[3]
    t = P.state_from_gens(5, gens + [(gx, gz, 1)]); u = P.state_from_gens(5, gens + [(gx, gz, -1)])
    v2 = t + np.conj(P.w) * lam * u
    assert np.linalg.norm(v2 - v) < 1e-9
    pairs.append((c, t, u, lam, gens))
x, z = P.pauli_from_name('XXXIX'); s = 1
i_bad = 1
c, t, u, lam, gens = pairs[i_bad]
print('Q t = s t:', np.allclose(P.pauli_apply(x, z, t, 5), s * t), ' Q u = s u:', np.allclose(P.pauli_apply(x, z, u, 5), s * u))
# projections in the 6-qubit... 5-qubit picture: eps = -s slice
U, sigma = proj[5].U[(x, z)]
A, B, beta = P.slices(T5, 5, U, -s, sigma)
parts = []
for j, (cj, tj, uj, lamj, gj) in enumerate(pairs):
    vj = tj + np.conj(P.w) * lamj * uj
    Aj, _, _ = P.slices(vj, 5, U, -s, sigma)
    parts.append(cj * Aj)
    tj_p, _, _ = P.slices(tj, 5, U, -s, sigma); uj_p, _, _ = P.slices(uj, 5, U, -s, sigma)
    print(f'pair {j}: |proj t|={np.linalg.norm(tj_p):.3f} |proj u|={np.linalg.norm(uj_p):.3f}  proj(v_j) in k=1 table: {P.in_table(tabs[4], P.key(Aj))}',
          ' t-proj stab:', P.in_table(tabs[4], P.key(tj_p)) if np.linalg.norm(tj_p) > 1e-9 else 'zero',
          ' u-proj stab:', P.in_table(tabs[4], P.key(uj_p)) if np.linalg.norm(uj_p) > 1e-9 else 'zero')
print('sum of parts == A:', np.linalg.norm(sum(parts) - A))
ok, w = solver.le_pairs(A, 4, 2); print('solver le_pairs(A,4,2):', ok)
# direct: is A in span of the two surviving projected units?
surv = [parts[j] for j in range(3) if j != i_bad and np.linalg.norm(parts[j]) > 1e-9]
M = np.stack(surv, axis=1); cc, *_ = np.linalg.lstsq(M, A, rcond=None); print('A in span of surviving projected units:', np.linalg.norm(M @ cc - A))
# check the cheap set the solver computes for A contains the agreement subgroups of the surviving units
Cs = solver.cheap_set(A, 4, 2); print('cheap set size', len(Cs))
for j in range(3):
    if j == i_bad: continue
    Aj = parts[j] / pairs[j][0]
    # find its unit structure by brute force: t', u' from projections
    tj_p, _, _ = P.slices(pairs[j][1], 5, U, -s, sigma); uj_p, _, _ = P.slices(pairs[j][2], 5, U, -s, sigma)
    print(f'unit {j}: key in table {P.in_table(tabs[4], P.key(Aj))}; canon head', np.round(P.canon(Aj)[:6], 3))

print('--- vocabulary membership')
V4, info4 = solver.vocabulary(Cs, 4)
k4 = {P.key(v): i for i, v in enumerate(V4)}
PT4 = P.PauliTables(4)
for j in (0, 2):
    Aj = parts[j] / pairs[j][0]
    tj_p, _, _ = P.slices(pairs[j][1], 5, U, -s, sigma); uj_p, _, _ = P.slices(pairs[j][2], 5, U, -s, sigma)
    tj_p = P.exact_stab(tj_p); uj_p = P.exact_stab(uj_p)
    Lt = P.lagrangian_signed(tj_p, 4, PT4); Lu = P.lagrangian_signed(uj_p, 4, PT4)
    G = (Lt & Lu) - {(0, 0, 1)}
    print(f'unit {j}: |L_t & L_u| = {len(G)+1}; agreement subgroup inside cheap set: {G <= Cs}; unit key in vocabulary: {P.key(Aj) in k4}')
    # ratio u/(P t): find the pauli with P t ~ u
    allv = PT4.apply_all(tj_p)
    for Pi in range(256):
        if P.key(allv[Pi]) == P.key(uj_p):
            ratio = (uj_p @ allv[Pi].conj()) / (allv[Pi] @ allv[Pi].conj())
            break
    # actual coefficient structure of Aj: Aj = alpha (t' + r u') ; solve
    Mx = np.stack([tj_p, uj_p], axis=1); cc, *_ = np.linalg.lstsq(Mx, Aj, rcond=None)
    print(f'   Aj = {cc[0]:.4f} t + {cc[1]:.4f} u ; ratio c_u/c_t = {cc[1]/cc[0]:.4f}; u = {ratio:.3f} * P t; ratio relative to P t: {(cc[1]/cc[0])*ratio:.4f}  (conj(w)*lam are {[np.round(np.conj(P.w)*l,3) for l in P.LAMS]})')
print('groups found by isotropic_subgroups of dim 3,4 in Cs:', len(P.isotropic_subgroups(Cs, {3, 4})))
