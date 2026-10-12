#!/usr/bin/env python3
"""Round 29 route 30 (referee of route 23): explicit chains, exact checks of S1060, S1061, S1062.
Usage: uv run --with numpy python scripts/r29_30_run.py INSTANCE SIGNS [emin]
INSTANCE: fan6 (L=1, s=1, m=5), fan10 (L=1, s=2, m=6), two10 (S0662 example, L=2, m=5),
          quarter6 (L=1, m=6), quarter10 (L=2, m=6).  SIGNS: string of + and - (one per non-root).
For every 0/1 vector of V (exact enumeration): S1060 decomposition (exact check, count <= bound),
S1061 decomposition for every choice of spine constants (exact check, count <= M - RHS);
with 'emin': exact Sigma(V), a_max, e^min(V,t)."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_30_lib import Chain
from r29_30_lat import zero_one, dvr_basis, emin, sigma_gq
import r29_30_dec as dec

bit = lambda x, j: (x >> j) & 1


def build(name, signs):
    sg = iter([1 if c == '+' else -1 for c in signs])
    m = 5 if name in ('fan6', 'two10') else 6
    L = 2 if name.endswith('10') and name != 'fan10' else 1
    ch = Chain(m, L)
    q0 = lambda x: (bit(x, 0) * bit(x, 1) + bit(x, 2)) & 1
    r = ch.add(0, range(1 << m), 1, {x: (-1) ** q0(x) for x in range(1 << m)})
    F = [frozenset(x for x in range(1 << m) if bit(x, 0) == 0 and bit(x, 2) == 0),
         frozenset(x for x in range(1 << m) if bit(x, 0) == 1 and bit(x, 2) == bit(x, 1))]
    Q = lambda x: (bit(x, 1) * bit(x, 3) + bit(x, 4)) & 1
    if name.startswith('fan'):
        if name == 'fan10':
            F = [frozenset(x for x in Fa if bit(x, 5) == v) for Fa in F for v in (0, 1)]
        for Fa in F:
            e = next(sg)
            ch.add(1, Fa, e, {x: e * (-1) ** Q(x) for x in Fa}, r, Fa)
    elif name == 'two10':
        par = [r, r]
        for k in (1, 2):
            new = []
            for a in range(2):
                e = next(sg)
                Fa = F[a]
                i = ch.add(k, Fa, e, {x: e * (-1) ** bit(x, k + 2) for x in Fa}, par[a], Fa)
                new.append(i)
            F = [ch.Z(i) for i in new]
            par = new
    else:                                       # quarter steps
        par = [r, r]
        cut = [(3, 4), (1, 5)]
        for k in range(1, L + 1):
            new = []
            for a in range(2):
                e = next(sg)
                Fa = F[a]
                u, v = cut[k - 1]
                w = {x: (e if bit(x, u) == 0 and bit(x, v) == 0 else -e) for x in Fa}
                new.append(ch.add(k, Fa, e, w, par[a], Fa))
            F = [ch.Z(i) for i in new]
            par = new
    ch.check()
    return ch


def main(name, signs, do_emin):
    print("%s signs %s:" % (name, signs), end=" ")
    report(build(name, signs), do_emin)


def report(ch, do_emin):
    st = ch.states()
    M = len(st)
    atom, sig, sols = zero_one(st)
    print("qubits %d M=%d L=%d atoms %d blocks %d, 0/1 vectors %d" %
          (ch.n, M, ch.L, len(sig), len(ch.B), len(sols)), flush=True)
    if do_emin:
        if M <= 7:
            from r26_04_amax import sigma_and_amax as SA
        else:
            from r29_02_rays import sigma_amax_rays as SA
        res = SA(st, return_sigma=True)
        bas = dvr_basis(sigma_gq(res['sigma']))
        print("  |Sigma|=%d exps=%s a_max=%s exps_B=%s" % (res['nsigma'], res['exps'], res['amax'],
                                                         res['exps_B']), flush=True)
    spine = [i for i, b in enumerate(ch.B) if b['k'] < ch.L]
    hist = {}
    for tv, c in sols:
        t = {p: int(tv[atom[p]].re) for p in range(len(atom)) if not tv[atom[p]].iszero()}
        e = emin(bas, tv) if do_emin else -1
        terms, bound = dec.theorem(ch, t)
        assert dec.verify(ch, t, terms) and len(terms) <= bound, "S1060 scheme failed"
        best, brhs = 10 ** 9, -10 ** 9
        for bb in itertools.product((0, 1), repeat=len(spine)):
            lt, rhs = dec.lemma(ch, t, dict(zip(spine, bb)))
            assert dec.verify(ch, t, lt) and len(lt) <= M - rhs, "S1061 scheme failed"
            best, brhs = min(best, len(lt)), max(brhs, rhs)
        h = hist.setdefault(e, [0, 0, 0, -99, 0])
        h[0] += 1; h[1] = max(h[1], len(terms)); h[2] = max(h[2], best)
        h[3] = max(h[3], brhs); h[4] += int(brhs <= 0)
        if do_emin and e == res['amax'] and h[0] <= 2:
            pat = {a: int(tv[a].re) for a in range(len(sig)) if any(x >= 0 for x in sig[a])}
            print("  deep t: atom pattern %s, piece coords %s" % (pat, [str(x.re) for x in c]))
    print("  depth: [#vectors, max S1060 terms, max min_beta S1061 terms, max_t max_beta RHS,"
          " #with max_beta RHS <= 0]")
    for e in sorted(hist):
        print("   ", e, hist[e])
    print("  all decompositions verified exactly", flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], len(sys.argv) > 3 and sys.argv[3] == 'emin')
