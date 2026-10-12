"""Route 35: complete list of 4-dim stabilizer spans containing T^4 (port of round 10's t4_step1 /
t4_complete / t4_close, numpy only), then exact pi-adic depth data for every span.
usage (watchdog): uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_35_enum4.py
"""
import itertools, collections, time
from r29_35_lib import *

n = 4; NN = 16
codes = all_stab(n)
S4 = np.array([code_to_complex(s) for s in codes]); S4 /= np.linalg.norm(S4, axis=1)[:, None]
N = len(S4)
w = np.exp(1j * np.pi / 4)
T4 = np.array([w ** popcount(x) for x in range(NN)]); T4 /= np.linalg.norm(T4)


def canon(v):
    v = v / np.linalg.norm(v); nz = np.flatnonzero(np.abs(v) > 1e-7)[0]; v = v / (v[nz] / abs(v[nz]))
    v = np.round(v, 5); v = (v.real + 0.0) + 1j * (v.imag + 0.0); return v.tobytes()


D4 = {canon(s): i for i, s in enumerate(S4)}
I = np.eye(2); X = np.array([[0, 1], [1, 0]]); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1.])
P1 = [I, X, Y, Z]
names = [''.join(t) for t in itertools.product('IXYZ', repeat=n)][1:]


def pmat_from(ops):
    M = np.array([[1. + 0j]])
    for o in ops:
        M = np.kron(M, o)
    return M


Pm = {nm: pmat_from([P1['IXYZ'.index(c)] for c in nm]) for nm in names}
sgn = {}
for nm in names:
    R = (Pm[nm] @ S4.T).T; s = np.zeros(N, dtype=np.int8)
    s[np.linalg.norm(R - S4, axis=1) < 1e-7] = 1; s[np.linalg.norm(R + S4, axis=1) < 1e-7] = -1
    sgn[nm] = s
Sg = np.diag([1, 1j]); C = X @ Sg.conj().T


def perm_matrix(p):
    M = np.zeros((NN, NN))
    for x in range(NN):
        bits = [(x >> (n - 1 - k)) & 1 for k in range(n)]
        M[sum(bits[p[k]] << (n - 1 - k) for k in range(n)), x] = 1
    return M


gens = []
for i in range(n):
    ops = [I] * n; ops[i] = C; gens.append(('u', pmat_from(ops)))
for i in range(n - 1):
    p = list(range(n)); p[i], p[i + 1] = p[i + 1], p[i]; gens.append(('u', perm_matrix(p)))
gens.append(('a', pmat_from([Sg] * n)))


def signed_pauli_id(M):
    for nm in names:
        if np.allclose(M, Pm[nm], atol=1e-9): return (nm, 1)
        if np.allclose(M, -Pm[nm], atol=1e-9): return (nm, -1)
    raise ValueError


def act(g, nm, eps):
    kind, U = g; M = eps * Pm[nm]
    return signed_pauli_id(U @ (M.conj() if kind == 'a' else M) @ U.conj().T)


seen = set(); reps = []
for nm in names:
    for eps in (1, -1):
        if (nm, eps) in seen: continue
        orb = {(nm, eps)}; fr = [(nm, eps)]
        while fr:
            x = fr.pop()
            for g in gens:
                y = act(g, *x)
                if y not in orb: orb.add(y); fr.append(y)
        seen |= orb; reps.append(((nm, eps), len(orb)))
print("states", N, "signed-Pauli classes", len(reps), flush=True)


def spanning_pairs(A, E):
    Sub = S4[E]; Sc = Sub.conj()
    u2s = A[None, :] - (Sc @ A)[:, None] * Sub; nn = np.linalg.norm(u2s, axis=1); ok = nn > 1e-9
    u2s[ok] /= nn[ok][:, None]
    ov = np.abs(Sub @ Sc.T) ** 2 + np.abs(u2s @ Sc.T) ** 2
    aa, bb = np.nonzero((ov > 1 - 1e-7) & ok[:, None]); out = set()
    for a, b in zip(aa, bb):
        if a < b and abs(Sub[a].conj() @ Sub[b]) < 1 - 1e-7: out.add((E[a], E[b]))
    return sorted(out)


def spanning_triples(A, E):
    Sub = S4[E]; Sc = Sub.conj(); M = len(E); out = set()
    for a in range(M):
        u1 = Sub[a]; U2 = Sub - np.outer(Sub @ u1.conj(), u1); n2 = np.linalg.norm(U2, axis=1)
        ok = n2 > 1e-7; U2[ok] /= n2[ok][:, None]
        t = A - (u1.conj() @ A) * u1; U3 = t[None, :] - (U2.conj() @ t)[:, None] * U2
        n3 = np.linalg.norm(U3, axis=1); ok3 = n3 > 1e-7; U3[ok3] /= n3[ok3][:, None]
        ov1 = np.abs(Sc @ u1) ** 2; ov2 = np.abs(U2 @ Sc.T) ** 2; ov3 = np.abs(U3 @ Sc.T) ** 2
        resid = 1 - ov1[None, :] - ov2 - ov3; indep = (1 - ov1[None, :] - ov2) > 1e-6
        bb, cc = np.nonzero((resid < 1e-7) & indep & ok[:, None] & ok3[:, None])
        for b, c in zip(bb, cc):
            if a < b < c: out.add((E[a], E[b], E[c]))
    return sorted(out)


def coeffs(A, idx):
    return np.linalg.lstsq(np.stack([S4[j] for j in idx], 1), A, rcond=None)[0]


def members(space_basis, E):
    Qb, _ = np.linalg.qr(np.stack(space_basis, 1))
    proj = np.linalg.norm(S4[E] @ Qb.conj(), axis=1) ** 2
    return [E[i] for i in np.flatnonzero(proj > 1 - 1e-7)]


Ws = {}


def record(vecs):
    Qb, _ = np.linalg.qr(np.stack(vecs, 1))
    if abs(np.linalg.norm(Qb.conj().T @ T4) - 1) > 1e-7: return
    proj = np.linalg.norm(S4 @ Qb.conj(), axis=1) ** 2
    rays = frozenset(np.flatnonzero(proj > 1 - 1e-7).tolist())
    Ws[rays] = 1


t00 = time.time()
for (nm, eps), osz in reps:
    t0 = time.time(); Q = Pm[nm]
    E = np.flatnonzero(sgn[nm] == eps); Em = np.flatnonzero(sgn[nm] == -eps)
    A = 0.5 * (T4 + eps * Q @ T4)
    Pall = 0.5 * (S4 + eps * (Q @ S4.T).T); nrm = np.linalg.norm(Pall, axis=1)
    fib = collections.defaultdict(list)
    for i in range(N):
        if nrm[i] < 1e-9: continue
        t = D4[canon(Pall[i])]; fib[t].append((i, S4[t].conj() @ Pall[i]))
    Pm_all = S4 - Pall
    nW0 = len(Ws)
    trip = [tr for tr in spanning_triples(A, E) if np.all(np.abs(coeffs(A, tr)) > 1e-7)]
    for tr in trip:
        d = coeffs(A, tr); fibs = [fib[t] for t in tr]
        idx2 = np.array([f[0] for f in fibs[2]]); mu2 = np.array([f[1] for f in fibs[2]])
        for (i0, m0), (i1, m1) in itertools.product(fibs[0], fibs[1]):
            base = T4 - (d[0] / m0) * S4[i0] - (d[1] / m1) * S4[i1]
            Rs = base[None, :] - (d[2] / mu2)[:, None] * S4[idx2]
            for q in range(len(Rs)):
                if np.linalg.norm(Rs[q]) < 1e-8: continue
                s1 = D4.get(canon(Rs[q]))
                if s1 is not None: record([S4[i0], S4[i1], S4[idx2[q]], S4[s1]])
    pairs = [pr for pr in spanning_pairs(A, E) if np.all(np.abs(coeffs(A, pr)) > 1e-7)]
    Sub = S4[Em]; Sc = Sub.conj()
    Gm = np.abs(Sub @ Sc.T) ** 2 if pairs else None
    for pr in pairs:
        d = coeffs(A, pr); Xs = [x for x in members([S4[pr[0]], S4[pr[1]]], E) if x not in pr]
        for (i0, m0), (i1, m1) in itertools.product(fib[pr[0]], fib[pr[1]]):
            R = T4 - (d[0] / m0) * S4[i0] - (d[1] / m1) * S4[i1]
            if np.linalg.norm(R) < 1e-8: continue
            Rn = R / np.linalg.norm(R)
            u2s = Rn[None, :] - (Sc @ Rn)[:, None] * Sub; nn = np.linalg.norm(u2s, axis=1); ok = nn > 1e-9
            u2s[ok] /= nn[ok][:, None]
            ov = Gm + np.abs(u2s @ Sc.T) ** 2
            aa, bb = np.nonzero((ov > 1 - 1e-7) & ok[:, None])
            for a, b in zip(aa, bb):
                if a < b and abs(Sub[a].conj() @ Sub[b]) < 1 - 1e-7: record([S4[i0], S4[i1], Sub[a], Sub[b]])
            fa = Pm_all[i0] / m0; fb = Pm_all[i1] / m1
            for t4 in Xs:
                ab = np.linalg.lstsq(np.stack([S4[pr[0]], S4[pr[1]]], 1), S4[t4], rcond=None)[0]
                f4 = ab[0] * fa + ab[1] * fb
                for (i4, m4) in fib[t4]:
                    d4 = Pm_all[i4] / m4 - f4
                    if np.linalg.matrix_rank(np.stack([R, d4], 1), tol=1e-8) < 2: continue
                    Qb, _ = np.linalg.qr(np.stack([R, d4], 1))
                    proj = np.linalg.norm(S4[Em] @ Qb.conj(), axis=1) ** 2
                    for s1 in np.flatnonzero(proj > 1 - 1e-7):
                        record([S4[i0], S4[i1], S4[i4], S4[Em[s1]]])
    print(f"Q={nm} eps={eps:+d}: triples {len(trip)}, pairs {len(pairs)}, new W {len(Ws)-nW0} "
          f"({time.time()-t0:.0f}s)", flush=True)
print("subspaces before closure:", len(Ws), " time", round(time.time() - t00), flush=True)

# ---- closure under Sym(T^4) = <C_i, qubit swaps, S^{(x)4} o conj>
perms = []
for kind, U in gens:
    img = (U @ (S4.conj() if kind == 'a' else S4).T).T
    perms.append(np.array([D4[canon(v)] for v in img]))
closed = set(); orbits = []
for r in sorted(Ws, key=lambda s: sorted(s)):
    if r in closed: continue
    orb = {r}; fr = [r]
    while fr:
        x = fr.pop()
        for p in perms:
            y = frozenset(int(p[j]) for j in x)
            if y not in orb: orb.add(y); fr.append(y)
    closed |= orb; orbits.append(orb)
print("spans containing T^4:", len(closed), "in", len(orbits), "orbits; sizes", sorted(len(o) for o in orbits))
print("rays per span:", dict(collections.Counter(len(r) for r in closed)), flush=True)

# ---- exact data
tp, tm = tpm(n)
alldist = collections.Counter(); ndec = 0; emins = collections.Counter()
for k, orb in enumerate(sorted(orbits, key=len)):
    rows = collections.Counter(); ddist = collections.Counter()
    for r in orb:
        rl = sorted(r)
        bases = [q for q in itertools.combinations(rl, 4) if is_independent([codes[j] for j in q])]
        rep, rays = span_report([codes[j] for j in bases[0]], n)
        assert rep["nrays"] == len(r) and rep["nbases"] == len(bases)
        rows[(rep["nrays"], tuple(rep["exps"]), rep["emin"], tuple(rep["emin_latmax"]), rep["emin_pm"])] += 1
        for q in bases:
            res = basis_depth([codes[j] for j in q], tp, tm)
            ddist[(res["d"], res["ep"], res["em"])] += 1
            alldist[res["d"]] += 1; ndec += 1
        emins[rep["emin"]] += 1
    print("orbit %d size %d:" % (k, len(orb)), dict(rows), " decompositions (d,e+,e-):", dict(ddist), flush=True)
print("optimal decompositions:", ndec, " pi-depth distribution:", dict(alldist))
print("e_min_pi(V,t) over the spans:", dict(emins), " => e_min_pi(t_4) =", min(emins))
