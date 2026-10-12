#!/usr/bin/env python3
"""Round 29 route 02: long sign chains (Definition 2.3 of attacks/round28-amax/02-bounds.md, card
S0562) with exact a_max by the atom/closed-flat ray enumerator scripts/r29_02_rays.py.

build_chain_rec is build_chain of scripts/r28_02_chain.py line for line (same random stream, same
states; checked by `python3 scripts/r29_02_chain.py same_as_r28 ...`), and in addition records
the level sets Z_k with their signs eps_k, so that the per-level depths
    e_k = e^min(V, eps_k 1_{Z_k x k})    (presented depth 2(k+1))
can be computed exactly: e_k < e_{k-1} + 2 means level k collapsed.  Optional extension (off by
default): force_codim = 1 or 2 fixes the codimension of the eps-matching flip; a two-digit value
ab uses codim a at level 0 and codim b at levels >= 1 (e.g. 21: halving chains).
Usage: python3 scripts/r29_02_chain.py L trials seed Mcap maxflats m same|free bias
            [check9] [Mmin] [force_codim] [only_trial]
"""
import sys, os, random, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r28_02_chain import partition_flats, rand_quadratic, matching_quadratic, check_target
from r26_04_amax import sigma_and_amax, smith_exponents, I4
from r29_02_rays import sigma_amax_rays


def build_chain_rec(L, rng, m=4, maxflats=3, same_T=False, bias=0.0, codim=2, force_codim=None):
    r = max(1, math.ceil(math.log2(L + 1))) if L > 0 else 1
    n = m + r
    N = 1 << n

    def enc(x, k):
        return x | (k << m)

    states, coeffs, info, levels = [], [], [], []
    G = set(range(1 << m))
    eps = {x: 1 for x in G}
    prev_parts = None
    for k in range(L + 1):
        c_k = ((-1) ** k) * 2.0 ** (k - L - 1)
        T = prev_parts if (same_T and prev_parts is not None) else partition_flats(G, rng, m)
        if len(T) > maxflats:
            return None
        Zk = set()
        for F in T:
            q = None
            if rng.random() < bias and len({eps[x] for x in F}) == 1:
                if force_codim is None:
                    cd = rng.choice((1, codim))
                elif force_codim < 10:
                    cd = force_codim
                else:                  # two digits: codim at level 0, codim at levels >= 1
                    cd = force_codim // 10 if k == 0 else force_codim % 10
                q = matching_quadratic(F, eps, rng, m, cd)
            if q is None:
                q = rand_quadratic(F, rng, m)
            s = np.full(N, -1, dtype=np.int64)
            for x in F:
                s[enc(x, k)] = 2 * q[x]
            states.append(s); coeffs.append(c_k)
            if k == 0:
                s0 = np.full(N, -1, dtype=np.int64)
                for x in F:
                    s0[enc(x, k)] = 0
                states.append(s0); coeffs.append(c_k)
            Zk |= {x for x in F if eps[x] == 1 - 2 * q[x]}
        info.append(("T", k, sorted(len(F) for F in T), len(Zk)))
        levels.append((k, {enc(x, k): eps[x] for x in Zk}, {enc(x, k): eps[x] for x in G}))
        if k == L:
            target_support = sorted(enc(x, k) for x in Zk)
            break
        if not Zk:
            return None
        Fs = partition_flats(Zk, rng, m, const=eps)
        if len(Fs) > maxflats:
            return None
        used = set()
        newG, neweps = set(), {}
        c_next = -2 * c_k
        shifts = []
        for F in Fs:
            ok = False
            cands = list(range(1 << m))
            rng.shuffle(cands)
            for c in cands:
                Fp = {x ^ c for x in F}
                if not (Fp & used):
                    ok = True
                    break
            if not ok:
                return None
            used |= Fp
            shifts.append(c)
            e = rng.choice((1, -1))
            s = np.full(N, -1, dtype=np.int64)
            sgn = eps[next(iter(F))]
            for x in F:
                s[enc(x, k)] = 0 if sgn == 1 else 2
                s[enc(x ^ c, k + 1)] = 0 if e == 1 else 2
            states.append(s); coeffs.append(c_next)
            newG |= Fp
            for x in Fp:
                neweps[x] = e
        info.append(("F", k, sorted(len(F) for F in Fs)))
        G, eps = newG, neweps
        prev_parts = [frozenset(x ^ c for x in F) for F, c in zip(Fs, shifts)]
    return dict(states=states, coeffs=coeffs, info=info, n=n, target_support=target_support,
                levels=levels)


def emin_list(res, vecs):
    """exact e^min(V, x) for integral x in V (dicts point -> +-1): by Smith exponents,
    e^min(x) = sum exps(L_S) - sum exps(L_S + R x)."""
    sigma, atom = res["sigma"], res["atom"]
    K = len(sigma[0])
    base = sum(res["exps"])
    M = len(res["exps"])
    size = [0] * K
    for a in atom:
        size[a] += 1
    out = []
    for x in vecs:
        col = [(0, 0)] * K
        cnt = [0] * K
        okc = True
        for p, sg in x.items():
            a = atom[p]
            v = (sg, 0)
            if col[a] != (0, 0) and col[a] != v:
                okc = False
            col[a] = v
            cnt[a] += 1
        if not okc or any(cnt[a] not in (0, size[a]) for a in range(K)):
            out.append(None)          # not atom-constant: x not in V
            continue
        ex = smith_exponents(sigma + [col])
        out.append(base - sum(ex) if len(ex) == M else None)   # None: x not in V
    return out


def same_as_r28(argv):
    """check that build_chain_rec reproduces r28_02_chain.build_chain exactly."""
    from r28_02_chain import build_chain
    L, trials, seed, maxflats, m, mode, bias = (int(argv[0]), int(argv[1]), int(argv[2]),
                                                int(argv[3]), int(argv[4]), argv[5], float(argv[6]))
    r1, r2 = random.Random(seed), random.Random(seed)
    nb = nsame = 0
    for tr in range(trials):
        a = build_chain(L, r1, m=m, maxflats=maxflats, same_T=(mode == "same"), bias=bias)
        b = build_chain_rec(L, r2, m=m, maxflats=maxflats, same_T=(mode == "same"), bias=bias)
        if (a is None) != (b is None):
            nb += 1
            continue
        if a is None:
            continue
        if a["info"] == b["info"] and len(a["states"]) == len(b["states"]) and \
                all(np.array_equal(s, t) for s, t in zip(a["states"], b["states"])):
            nsame += 1
        else:
            nb += 1
    print("same_as_r28: %d chains identical, %d differ" % (nsame, nb))


def main(argv):
    L, trials, seed = int(argv[0]), int(argv[1]), int(argv[2])
    Mcap, maxflats, m = int(argv[3]), int(argv[4]), int(argv[5])
    same_T, bias = (argv[6] == "same"), float(argv[7])
    check9 = int(argv[8]) if len(argv) > 8 else 0
    Mmin = int(argv[9]) if len(argv) > 9 else 0
    fc = int(argv[10]) if len(argv) > 10 else 0
    only = int(argv[11]) if len(argv) > 11 else -1
    rng = random.Random(seed)
    hist, nmis = {}, 0
    print("args", argv, flush=True)
    for tr in range(trials):
        ch = build_chain_rec(L, rng, m=m, maxflats=maxflats, same_T=same_T, bias=bias,
                             force_codim=(fc if fc else None))
        if ch is None or (only >= 0 and tr != only):
            continue
        M = len(ch["states"])
        if M > Mcap or M < Mmin:
            continue
        mult = int(sum((s >= 0).astype(int) for s in ch["states"]).max())
        integral, supp = check_target(ch)
        t0 = time.time()
        try:
            res = sigma_amax_rays(ch["states"], return_sigma=True, flat_limit=200000)
        except ValueError:
            continue
        except RuntimeError as e:
            print("trial %d: M=%d skipped (%s)" % (tr, M, e), flush=True)
            continue
        dt = time.time() - t0
        if check9 and M <= 9:
            r1 = sigma_and_amax(ch["states"])
            if r1["nsigma"] != res["nsigma"] or r1["exps"] != res["exps"]:
                nmis += 1
                print("MISMATCH trial %d: pivot %d %s rays %d %s" % (tr, r1["nsigma"], r1["exps"],
                      res["nsigma"], res["exps"]), flush=True)
        ez = ew = None
        if res["amax"] is not None:
            ez = emin_list(res, [lv[1] for lv in ch["levels"]])
            ew = emin_list(res, [lv[2] for lv in ch["levels"][1:]])
        key = (M, res["amax"])
        hist[key] = hist.get(key, 0) + 1
        print("trial %d: lev=%d m=%d n=%d M=%d mult=%d int=%s a_max=%s |Sigma|=%d expsB_max=%d "
              "eZ=%s eG=%s closed=%d maxd=%d %.1fs structure %s" %
              (tr, L + 1, m, ch["n"], M, mult, integral, res["amax"], res["nsigma"],
               max(res["exps_B"]), ez, ew, res["stats"]["closed"], res["stats"]["maxd"], dt,
               ch["info"]), flush=True)
    print("histogram (M, a_max):", dict(sorted(hist.items(), key=str)), "mismatches", nmis, flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "same_as_r28":
        same_as_r28(sys.argv[2:])
    else:
        main(sys.argv[1:])
