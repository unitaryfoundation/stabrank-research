"""Test 7: magic phase P_T(z) = |z|/8 mod 1.
Claim: max over nonclassical degree<=2 Q of |<e(P_T), e(Q)>| <= (3/4)^{n/4}.
Random sampling (5000/n) + greedy local search over the structured/classical
family (d=0) and the full nonclassical family."""
import sys, time
import numpy as np

sys.path.insert(0, "/private/tmp/claude-501/-Users-farrokhlabib-Documents-stabrank-research/4974396d-8b0d-4b16-a166-1a42cd7eaa02/scratchpad")
from step2_lib import all_z, I4

SEED = 20260731


def setup(n):
    Z = all_z(n)
    w = Z.sum(1)
    fP = np.exp(2j * np.pi * w / 8.0)
    pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
    if pairs:
        Ppairs = np.array([Z[:, a] * Z[:, b] for (a, b) in pairs]).T  # 2^n x npairs
    else:
        Ppairs = np.zeros((1 << n, 0), dtype=np.int64)
    return Z, fP, Ppairs, pairs


def corr_batch(fP, Ppairs, Z, Mb, Lb, Db):
    """|E fP conj(f_Q)| for a batch of Q given as columns (mvec, l, d)."""
    quad = (Ppairs @ Mb) % 2
    lin = (Z @ Lb) % 2
    nl = Z @ Db
    k = (2 * ((quad + lin) % 2) + nl) % 4
    return np.abs((fP[:, None] * I4[k].conj()).mean(axis=0))


def exhaustive_max(n, Z, fP, Ppairs):
    """Exact max of |corr| over ALL nonclassical degree<=2 Q on n<=4 variables."""
    npr = Ppairs.shape[1]
    best = (0.0, None)
    for mm in range(1 << npr):
        mv = np.array([(mm >> j) & 1 for j in range(npr)], dtype=np.int64)
        quad = (Ppairs @ mv) % 2
        Lb = ((np.arange(1 << n)[None, :] >> np.arange(n)[:, None]) & 1).astype(np.int64)
        Db = Lb
        # batch over all l for each d
        for dd in range(1 << n):
            dv = Db[:, dd]
            nl = Z @ dv
            k = (2 * ((quad[:, None] + (Z @ Lb) % 2) % 2) + nl[:, None]) % 4
            c = np.abs((fP[:, None] * I4[k].conj()).mean(axis=0))
            j = int(np.argmax(c))
            if c[j] > best[0]:
                best = (float(c[j]), (mv.copy(), Lb[:, j].copy(), dv.copy()))
    return best


def local_search(rng, n, Z, fP, Ppairs, allow_d, restarts=25):
    """Greedy hill climbing on |corr|, flipping single bits of (m, l, d).
    Includes structured starts: Q=0 and random product forms (m=0)."""
    npr = Ppairs.shape[1]
    Npts = 1 << n
    sgnP = 1.0 - 2.0 * Ppairs            # (-1)^{P_j}, flip of quad bit j
    sgnL = 1.0 - 2.0 * Z                 # (-1)^{z_a}, flip of l_a
    iZ = I4[Z % 4]                       # i^{z_a} columns
    best = (0.0, None)
    for it in range(restarts):
        if it == 0:                      # start at Q = 0
            mv = np.zeros(npr, dtype=np.int64)
            lv = np.zeros(n, dtype=np.int64)
            dv = np.zeros(n, dtype=np.int64)
        elif it < 5:                     # product-form starts (m = 0)
            mv = np.zeros(npr, dtype=np.int64)
            lv = np.zeros(n, dtype=np.int64)
            dv = rng.integers(0, 2, n) if allow_d else np.zeros(n, dtype=np.int64)
        else:
            mv = rng.integers(0, 2, npr)
            lv = rng.integers(0, 2, n)
            dv = rng.integers(0, 2, n) if allow_d else np.zeros(n, dtype=np.int64)
        quad = (Ppairs @ mv) % 2
        lin = (Z @ lv) % 2
        nl = Z @ dv
        f = I4[(2 * ((quad + lin) % 2) + nl) % 4]
        cur = abs((fP * f.conj()).mean())
        improved = True
        while improved:
            improved = False
            g = fP * f.conj()             # candidate corr = |mean(g * conj(mult))|
            cm = np.abs(g @ sgnP) / Npts             # quad flips
            cl = np.abs(g @ sgnL) / Npts             # l flips
            cand = [("m", int(np.argmax(cm)), cm.max()),
                    ("l", int(np.argmax(cl)), cl.max())]
            if allow_d:
                # d_a 0->1 multiplies f by i^{z_a}; 1->0 by (-i)^{z_a}
                mult = np.where(dv[None, :] == 0, iZ, iZ.conj())
                cd = np.abs(g @ mult.conj()) / Npts
                cand.append(("d", int(np.argmax(cd)), cd.max()))
            typ, idx, val = max(cand, key=lambda t: t[2])
            if val > cur + 1e-12:
                improved = True
                cur = val
                if typ == "m":
                    mv[idx] ^= 1
                    f = f * sgnP[:, idx]
                elif typ == "l":
                    lv[idx] ^= 1
                    f = f * sgnL[:, idx]
                else:
                    f = f * (iZ[:, idx] if dv[idx] == 0 else iZ[:, idx].conj())
                    dv[idx] ^= 1
        if cur > best[0]:
            best = (cur, (mv.copy(), lv.copy(), dv.copy()))
    return best


def main():
    rng = np.random.default_rng(SEED + 5)
    print("=" * 70)
    print("TEST 7: MAGIC PHASE  P_T(z)=|z|/8;  bound (3/4)^(n/4)")
    fails = []
    # exact max over ALL Q for small n (exhaustive)
    for n in (1, 2, 3, 4):
        Z, fP, Ppairs, pairs = setup(n)
        bound = 0.75 ** (n / 4)
        val, prm = exhaustive_max(n, Z, fP, Ppairs)
        mv, lv, dv = prm
        mp = [pairs[j] for j in np.flatnonzero(mv)]
        status = "OK" if val <= bound + 1e-12 else "VIOLATION"
        print(f"n={n} EXHAUSTIVE: max corr={val:.6f}  bound={bound:.6f} "
              f"[cos(pi/8)^n={np.cos(np.pi/8)**n:.6f}] {status}  "
              f"argmax: m={mp} l={lv.tolist()} d={dv.tolist()}")
        if val > bound + 1e-12:
            fails.append((n, val, bound, mp, lv.tolist(), dv.tolist()))
    for n in range(8, 13):
        Z, fP, Ppairs, pairs = setup(n)
        bound = 0.75 ** (n / 4)
        npr = Ppairs.shape[1]
        # 5000 random nonclassical Q
        best_rand = 0.0
        B = 5000
        chunk = 500
        for s in range(0, B, chunk):
            Mb = rng.integers(0, 2, (npr, chunk))
            Lb = rng.integers(0, 2, (n, chunk))
            Db = rng.integers(0, 2, (n, chunk))
            best_rand = max(best_rand, corr_batch(fP, Ppairs, Z, Mb, Lb, Db).max())
        # local search
        c_cls, prm_cls = local_search(rng, n, Z, fP, Ppairs, allow_d=False)
        c_ful, prm_ful = local_search(rng, n, Z, fP, Ppairs, allow_d=True)
        cosn = np.cos(np.pi / 8) ** n
        print(f"n={n}: bound={bound:.6f}  rand5000={best_rand:.6f}  "
              f"classical-LS={c_cls:.6f}  full-LS={c_ful:.6f}  "
              f"[cos(pi/8)^n={cosn:.6f}]")
        top = max(best_rand, c_cls, c_ful)
        if top > bound + 1e-12:
            which = prm_ful if c_ful >= c_cls else prm_cls
            mv, lv, dv = which
            mp = [pairs[j] for j in np.flatnonzero(mv)]
            fails.append((n, top, bound, mp, lv.tolist(), dv.tolist()))
        else:
            # report the maximizer found anyway
            src = max([(c_cls, prm_cls, "classical"), (c_ful, prm_ful, "full"),
                       (best_rand, None, "random")], key=lambda t: t[0])
            if src[1] is not None:
                mv, lv, dv = src[1]
                mp = [pairs[j] for j in np.flatnonzero(mv)]
                print(f"   best Q found ({src[2]}): m_pairs={mp} "
                      f"l={lv.tolist()} d={dv.tolist()}  ratio to bound="
                      f"{src[0]/bound:.4f}")
    for f in fails:
        print("COUNTEREXAMPLE (corr > bound):", f)
    print("TEST7:", "FAIL" if fails else "PASS")


if __name__ == "__main__":
    t0 = time.time()
    main()
    print(f"done in {time.time()-t0:.1f}s")
