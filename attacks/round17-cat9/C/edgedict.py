"""Complete dictionary of strictly G-invariant stabilizer states on the 10 qubits = E(K_5), supported in Even.
(WLOG: project with (1+Z^10)/2 and average over G; both preserve 'G-invariant stabilizer state or 0', and averaging kills
projectively invariant terms with nontrivial character.)
State = i^{Q(y)} on a+V, Q a Z_4-valued quadratic form: Q(y)=sum d_i y_i + 2 sum_{i<j} B_ij y_i y_j, d_i = B_ii mod 2.
qubits 0..4: pentagon edges (i,i+1); 5..9: pentagram edges (i,i+2).  x as 10-bit int, bit q = qubit q.
"""
import sys, itertools, numpy as np
n = 10
def perm_from_vertex(pv):
    E = [tuple(sorted((i, (i + 1) % 5))) for i in range(5)] + [tuple(sorted((i, (i + 2) % 5))) for i in range(5)]
    return [E.index(tuple(sorted((pv[a], pv[b])))) for a, b in E]
ROT = perm_from_vertex([(v + 1) % 5 for v in range(5)])
REF = perm_from_vertex([(-v) % 5 for v in range(5)])
MUL2 = perm_from_vertex([(2 * v) % 5 for v in range(5)])
GROUPS = {'C5': [ROT], 'D5': [ROT, REF], 'F20': [ROT, MUL2], 'C4': [MUL2], 'C2': [REF], 'C1': []}
def act(p, x):
    y = 0
    for q in range(n):
        if x >> q & 1: y |= 1 << p[q]
    return y
def group_elems(gens):
    idt = tuple(range(n)); S = {idt}; fr = [idt]
    while fr:
        nf = []
        for s in fr:
            for g in gens:
                t = tuple(g[s[q]] for q in range(n))
                if t not in S: S.add(t); nf.append(t)
        fr = nf
    return sorted(S)
def span(vs):
    S = {0}
    for v in vs:
        if v not in S: S |= {s ^ v for s in S}
    return frozenset(S)
def basis_of(S):
    b = []; T = {0}
    for v in sorted(S):
        if v not in T: b.append(v); T |= {t ^ v for t in T}
    return b
def solve_affine(A, b):
    """all solutions of A x = b over F_2; returns (x0, nullbasis) or None"""
    A = A.copy() % 2; b = b.copy() % 2; m, k = A.shape; M = np.concatenate([A, b[:, None]], axis=1).astype(np.uint8)
    piv = []; r = 0
    for c in range(k):
        rows = np.flatnonzero(M[r:, c]) + r
        if len(rows) == 0: continue
        M[[r, rows[0]]] = M[[rows[0], r]]
        for rr in np.flatnonzero(M[:, c]):
            if rr != r: M[rr] ^= M[r]
        piv.append(c); r += 1
        if r == m: break
    if M[r:, k].any(): return None
    x0 = np.zeros(k, np.uint8)
    for i, c in enumerate(piv): x0[c] = M[i, k]
    free = [c for c in range(k) if c not in piv]; nb = []
    for f in free:
        v = np.zeros(k, np.uint8); v[f] = 1
        for i, c in enumerate(piv): v[c] = M[i, f]
        nb.append(v)
    return x0, nb
def build(gname, verbose=True):
    gens = GROUPS[gname]; G = group_elems(gens)
    even = [x for x in range(1 << n) if bin(x).count('1') % 2 == 0]
    # orbits on Even
    orb_id = {}; orbs = []
    for x in even:
        if x in orb_id: continue
        o = sorted({act(g, x) for g in G}); 
        for y in o: orb_id[y] = len(orbs)
        orbs.append(o)
    # invariant subspaces of Even: closure of cyclic submodules under sums
    cyc = {span([act(g, x) for g in G]) for x in even}
    subs = set(cyc); fr = list(cyc)
    while fr:
        nf = []
        for s in fr:
            for c in cyc:
                t = span(list(basis_of(s)) + list(basis_of(c)))
                if t not in subs: subs.add(t); nf.append(t)
        fr = nf
    subs = sorted(subs, key=lambda s: (len(s), sorted(s)))
    if verbose: print(f'{gname}: |G|={len(G)}, orbits on Even {len(orbs)}, invariant subspaces of Even {len(subs)}', flush=True)
    states = []; meta = []
    for V in subs:
        bas = basis_of(V); k = len(bas)
        # coordinates
        coord = {}
        for ys in itertools.product((0, 1), repeat=k):
            v = 0
            for yi, bv in zip(ys, bas):
                if yi: v ^= bv
            coord[v] = ys
        # invariant cosets
        seen = set()
        for a in even:
            if a in seen: continue
            cos = {a ^ v for v in V}; seen |= cos
            if any(act(g, a) ^ a not in V for g in gens): continue
            a0 = min(cos)
            ts = [coord[act(g, a0) ^ a0] for g in gens]
            gm = [[coord[act(g, bv)] for bv in bas] for g in gens]          # gm[g][i] = coords of g v_i
            pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]; npair = len(pairs); pidx = {p: t for t, p in enumerate(pairs)}
            # invariant diagonal functionals lam (lam(g v) = lam(v))
            if k:
                rowsL = []
                for gi in range(len(gens)):
                    for i in range(k):
                        r = np.zeros(k, np.uint8); r[i] ^= 1
                        for j in range(k):
                            if gm[gi][i][j]: r[j] ^= 1
                        rowsL.append(r)
                solL = solve_affine(np.array(rowsL).reshape(-1, k), np.zeros(len(rowsL), np.uint8)) if rowsL else (np.zeros(k, np.uint8), [np.eye(k, dtype=np.uint8)[i] for i in range(k)])
                lams = []
                for cs in itertools.product((0, 1), repeat=len(solL[1])):
                    l = solL[0].copy()
                    for c, v in zip(cs, solL[1]):
                        if c: l ^= v
                    lams.append(l)
            else: lams = [np.zeros(0, np.uint8)]
            cnt = 0
            for lam in lams:
                # unknowns: B_ij (i<j) [npair], e_i [k];  Q(y) = sum (lam_i + 2 e_i) y_i + 2 sum B_ij y_i y_j
                nu = npair + k; rows = []; rhs = []
                def Bform(u, w):
                    """B(u,w) as (row over unknowns, const)"""
                    r = np.zeros(nu, np.uint8); c = 0
                    for i in range(k):
                        for j in range(k):
                            if u[i] and w[j]:
                                if i == j: c ^= int(lam[i])
                                else: r[pidx[(min(i, j), max(i, j))]] ^= 1
                    return r, c
                def Qhalf(c_):
                    """Q(c) = L + 2*(row.x + const) with L = integer sum lam_i c_i; returns (L, row, const)"""
                    r = np.zeros(nu, np.uint8); L = 0
                    for i in range(k):
                        if c_[i]: L += int(lam[i]); r[npair + i] ^= 1
                    for i in range(k):
                        for j in range(i + 1, k):
                            if c_[i] and c_[j]: r[pidx[(i, j)]] ^= 1
                    return L, r
                ok = True
                for gi in range(len(gens)):
                    t = ts[gi]
                    # B invariance
                    for i in range(k):
                        for j in range(i, k):
                            r1, c1 = Bform(gm[gi][i], gm[gi][j]); ei = np.eye(k, dtype=np.uint8)
                            r2, c2 = Bform(ei[i], ei[j]); rows.append(r1 ^ r2); rhs.append(c1 ^ c2)
                    # Q(t) = 0 mod 4
                    L, r = Qhalf(t)
                    if L % 2: ok = False; break
                    rows.append(r); rhs.append((L // 2) % 2)
                    # Q(g v_i) + 2 B(t, g v_i) = Q(v_i)
                    for i in range(k):
                        L1, r1 = Qhalf(gm[gi][i]); rb, cb = Bform(t, gm[gi][i]); L2 = int(lam[i])
                        if (L1 - L2) % 2: ok = False; break
                        r = r1 ^ rb; r[npair + i] ^= 1
                        rows.append(r); rhs.append((((L1 - L2) // 2) + cb) % 2)
                    if not ok: break
                if not ok: continue
                if nu == 0: sols = [np.zeros(0, np.uint8)]
                else:
                    if rows: sa = solve_affine(np.array(rows), np.array(rhs, np.uint8))
                    else: sa = (np.zeros(nu, np.uint8), [np.eye(nu, dtype=np.uint8)[i] for i in range(nu)])
                    if sa is None: continue
                    if len(sa[1]) > 22: print('   too many solutions', k, len(sa[1])); continue
                    sols = []
                    for cs in itertools.product((0, 1), repeat=len(sa[1])):
                        x = sa[0].copy()
                        for c, v in zip(cs, sa[1]):
                            if c: x ^= v
                        sols.append(x)
                Y = np.array(list(coord.values()), dtype=np.int64).reshape(len(coord), k); pts = np.array([a0 ^ v for v in coord.keys()])
                for x in sols:
                    Qv = (Y @ (lam.astype(np.int64) + 2 * x[npair:].astype(np.int64))) if k else np.zeros(1, np.int64)
                    for (i, j), t_ in pidx.items():
                        if x[t_]: Qv = Qv + 2 * Y[:, i] * Y[:, j]
                    f = np.zeros(len(orbs), complex); full = np.zeros(1 << n, complex); full[pts] = 1j ** (Qv % 4)
                    # invariance check
                    for o_i, o in enumerate(orbs):
                        vals = full[o]; assert np.abs(vals - vals[0]).max() < 1e-12, 'not invariant'
                        f[o_i] = vals[0]
                    states.append(f); meta.append((k, a0, tuple(bas), tuple(int(v) for v in lam), tuple(int(v) for v in x))); cnt += 1
            if verbose: print(f'  dim V={k}  coset rep {a0:010b}  states {cnt}', flush=True)
    return np.array(states), meta, orbs
if __name__ == '__main__':
    g = sys.argv[1]; S, meta, orbs = build(g)
    print(f'{g}: dictionary {len(S)} states; rank of span {np.linalg.matrix_rank(S)} of {len(orbs)}')
    osz = np.array([len(o) for o in orbs]); w = np.array([bin(o[0]).count('1') for o in orbs]); tgt = 1j ** (w // 2)
    c = np.linalg.lstsq(S.T, tgt, rcond=None)[0]; print('cat_10 in span: residual', np.linalg.norm(S.T @ c - tgt))
    np.save(f'dict_{g}.npy', S); import pickle; pickle.dump((meta, orbs), open(f'dict_{g}.pkl', 'wb'))
