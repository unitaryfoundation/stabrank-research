"""Independent brute force for the three-full-support case: t_m = c_1 w_1 + c_2 w_2 + c_3 w_3 with w_j phase
functions (unit modulus) on all of F_2^m.  Then off B: c_3 w_3 = -(c_1 w_1 + c_2 w_2), so w_3 = a w_1 + b w_2 on
Y = F_2^m \\ B with |w_3| = 1 there.  Fix two points y_0, y_1 of Y and the values w_3(y_0), w_3(y_1) in {1,i,-1,-i}
(WLOG w_3(y_0) = 1 by global phase -> 4 choices for w_3(y_1)): (a,b) is determined (if w_1, w_2 not proportional at
y_0, y_1), and we check whether a w_1 + b w_2 is a 4th root of unity at all other points of Y, whether the resulting
w_3 extends to a stabilizer phase on B (on B, w_3 = a w_1 + b w_2 + 1/c_3, so 4 choices) and whether the
full identity holds.  w_1 runs over root representatives [a.y] + 2 lambda(y) (mod quadratic forms, as in the solver),
w_2 over all 4 * 4^m 2^{C(m,2)} phase functions, vectorised.
Validates the solver's joint-propagation path on (m, r) = (3, 3) [degenerate solutions expected] and (4, 3) [solver: none].
Run: uv run --with numpy python -u scripts/wstate_fullsupport_rank3.py m
"""
import sys, time, itertools
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from wstate_common import affine_subspaces, PhaseSpace, gf2_solve

I4 = np.array([1, 1j, -1, -1j])


def all_phase_functions(m):
    D = 1 << m
    xs = np.arange(D)
    Z = ((xs[:, None] >> np.arange(m)) & 1).astype(np.int64)
    F1 = np.concatenate([np.ones((D, 1), np.int64), Z], axis=1)
    pairs = list(itertools.combinations(range(m), 2))
    F2 = np.concatenate([F1] + ([np.stack([Z[:, i] * Z[:, j] for i, j in pairs], axis=1)] if pairs else []), axis=1)
    A = ((np.arange(1 << F1.shape[1])[:, None] >> np.arange(F1.shape[1])) & 1).astype(np.int64)
    Q = ((np.arange(1 << F2.shape[1])[:, None] >> np.arange(F2.shape[1])) & 1).astype(np.int64)
    a_vals = (A @ F1.T) % 2
    q_vals = (Q @ F2.T) % 2
    phi = (a_vals[:, None, :] + 2 * q_vals[None, :, :]) % 4
    return phi.reshape(-1, D).astype(np.int8), F1, F2


def is_phase(vals, F1, F2):
    """vals: (D,) in Z_4 -> is it alpha + 2Q with alpha in RM(1,m), Q in RM(2,m)?"""
    s1 = gf2_solve(F1, vals % 2)
    if s1 is None:
        return False
    x0, K = s1
    for k in range(1 << K.shape[0]):
        alpha = x0.copy()
        for t in range(K.shape[0]):
            if (k >> t) & 1:
                alpha ^= K[t]
        a = (F1 @ alpha.astype(np.int64)) % 2
        rhs = (vals - a) % 4
        if (rhs % 2).any():
            continue
        if gf2_solve(F2, rhs // 2) is not None:
            return True
    return False


def main(m):
    t0 = time.time()
    D = 1 << m
    B = [0] + [1 << i for i in range(m)]
    Bset = set(B)
    Y = np.array([y for y in range(D) if y not in Bset])
    phis, F1, F2 = all_phase_functions(m)
    W = I4[phis.astype(np.int64)]                       # (N, D)
    N = W.shape[0]
    # root representatives: [a.y] + 2 lambda(y), a, lambda in F_2^m
    xs = np.arange(D)
    Zb = ((xs[:, None] >> np.arange(m)) & 1).astype(np.int64)
    roots = []
    for a in range(1 << m):
        av = np.array([(a >> i) & 1 for i in range(m)])
        for l in range(1 << m):
            lv = np.array([(l >> i) & 1 for i in range(m)])
            roots.append(((Zb @ av) % 2 + 2 * ((Zb @ lv) % 2)) % 4)
    roots = np.array(roots)
    print(f"m = {m}: {N} phase functions, {len(roots)} root representatives, |Y| = {len(Y)}   [{time.time()-t0:.1f}s]")
    y0, y1 = Y[0], Y[1]
    t = np.zeros(D, dtype=np.complex128); t[B] = 1
    found = 0
    examples = []
    for r_i, r in enumerate(roots):
        w1 = I4[r]
        for v1 in range(4):                              # w_3(y_0) = 1, w_3(y_1) = i^v1
            # solve a w1(y0) + b w2(y0) = 1, a w1(y1) + b w2(y1) = i^v1 for all w2 at once
            det = w1[y0] * W[:, y1] - w1[y1] * W[:, y0]
            ok = np.abs(det) > 1e-9
            a = np.where(ok, (1 * W[:, y1] - I4[v1] * W[:, y0]) / np.where(ok, det, 1), 0)
            b = np.where(ok, (w1[y0] * I4[v1] - w1[y1] * 1) / np.where(ok, det, 1), 0)
            w3Y = a[:, None] * w1[None, Y] + b[:, None] * W[:, Y]      # (N, |Y|)
            unit = np.abs(np.abs(w3Y) - 1).max(axis=1) < 1e-9
            ang = np.angle(w3Y) / (np.pi / 2)
            root4 = np.abs(ang - np.round(ang)).max(axis=1) < 1e-7
            cand = np.nonzero(ok & unit & root4)[0]
            for j in cand:
                # on B: c_1 = -c_3 a, c_2 = -c_3 b, so w_3(y) = a w_1(y) + b w_2(y) + gamma with gamma = 1/c_3 constant;
                # 4 choices of w_3(B[0]) fix gamma
                base = np.zeros(D, dtype=np.complex128)
                base[Y] = w3Y[j]
                for v0 in range(4):
                    gamma = I4[v0] - a[j] * w1[B[0]] - b[j] * W[j, B[0]]
                    if abs(gamma) < 1e-9:
                        continue
                    w3 = base.copy()
                    w3[B] = a[j] * w1[B] + b[j] * W[j, B] + gamma
                    if np.abs(np.abs(w3[B]) - 1).max() > 1e-9:
                        continue
                    angB = np.angle(w3[B]) / (np.pi / 2)
                    if np.abs(angB - np.round(angB)).max() > 1e-7:
                        continue
                    vals = np.zeros(D, dtype=np.int64)
                    vals[Y] = np.round(ang[j]).astype(np.int64) % 4
                    vals[B] = np.round(angB).astype(np.int64) % 4
                    if not is_phase(vals, F1, F2):
                        continue
                    M = np.stack([w1, W[j], I4[vals]], axis=1)
                    c, res, rk, sv = np.linalg.lstsq(M, t, rcond=None)
                    if np.linalg.norm(M @ c - t) < 1e-8 and (np.abs(c) > 1e-8).all():
                        found += 1
                        if len(examples) < 3:
                            examples.append((r.tolist(), phis[j].tolist(), vals.tolist(), np.round(c, 4).tolist()))
        if (r_i + 1) % 8 == 0:
            print(f"  ... {r_i+1}/{len(roots)} roots, {found} solutions   [{time.time()-t0:.0f}s]", flush=True)
    print(f"m = {m}: three-full-support rank-3 identities (with all c_j != 0, counted with multiplicity): {found}   [{time.time()-t0:.0f}s]")
    for ex in examples:
        print("  example (phi_1, phi_2, phi_3, c):", ex)


if __name__ == "__main__":
    main(int(sys.argv[1]))
