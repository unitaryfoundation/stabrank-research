"""Explicit stabilizer decompositions of D^n_2 = 1_{|x|=2} for n <= 12, verified as vector identities, plus
fidelity-times-rank data.  Constructions:
  sieve(n):   n=4,5: (1_V - (-1)^{e_2} 1_V)/2 on V = even-weight subspace;  n=6: minus delta_{1^6};
              n=7: minus 1_{|x|=6} = 3 lines {1^7+e_{2k-1}, 1^7+e_{2k}} + point 1^7+e_7.
  tiling(n):  edge partition of K_n from dicke_tiling.best_tiling: K5/K6 sieve tiles (2/3 terms), C4 planes,
              edge pairs (lines), single edges (points): 1 term each.
  product blocking bound (numbers only): min_{a+b=n} chi(a) + chi(b) + ceil(a/2) ceil(b/2).
Run: uv run --with numpy python scripts/dicke_constructions.py nmax [--time T]   (exact F of partial sums for n <= 7)
"""
import sys, time, argparse
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from dicke_common import weights, sub_weight, dicke, is_stabilizer, fidelity_bound_state
from dicke_tiling import best_tiling
from dicke_fidelity import stab_fidelity


def sieve_terms(n, S=None):
    """terms of 1_{|x_S| = 2 mod 4, x_{S^c} = 0} (2 stabilizer vectors), S default all coordinates."""
    S = list(range(n)) if S is None else list(S)
    w, sw = weights(n), sub_weight(n, S)
    V = (w == sw) & (sw % 2 == 0)
    e2 = ((sw * (sw - 1) // 2) % 2)
    t1 = 0.5 * V.astype(np.complex128)
    t2 = -0.5 * V * (-1.0) ** e2
    return [t1, t2]


def point_set(n, pts):
    v = np.zeros(1 << n, dtype=np.complex128)
    v[list(pts)] = 1
    return v


def sieve_construction(n):
    terms = sieve_terms(n)
    if n == 6:
        terms.append(-point_set(n, [(1 << 6) - 1]))
    if n == 7:
        one = (1 << 7) - 1
        for k in range(3):
            terms.append(-point_set(n, [one ^ (1 << (2 * k)), one ^ (1 << (2 * k + 1))]))
        terms.append(-point_set(n, [one ^ (1 << 6)]))
    return terms


def tile_terms(n, kind, edges):
    if kind in ("C4", "pair", "edge"):
        return [point_set(n, [(1 << a) | (1 << b) for a, b in edges])]
    verts = sorted({v for e in edges for v in e})
    terms = sieve_terms(n, verts)
    if kind == "K6":
        terms.append(-point_set(n, [sum(1 << v for v in verts)]))
    return terms


def verify(n, terms):
    res = np.linalg.norm(sum(terms) - dicke(n, 2))
    ok = all(is_stabilizer(t, n) for t in terms)
    return res, ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nmax", type=int)
    ap.add_argument("--time", type=float, default=60)
    args = ap.parse_args()
    chi_best = {2: 1, 3: 2}
    rows = []
    for n in range(4, args.nmax + 1):
        t0 = time.time()
        cands = {}
        if n <= 7:
            cands["sieve"] = sieve_construction(n)
        b, tiles = best_tiling(n, time_limit=args.time)
        tt = []
        for kind, edges in tiles:
            tt.extend(tile_terms(n, kind, edges))
        cands["tiling(" + ",".join(k for k, _ in tiles if k.startswith("K")) + ")"] = tt
        prod = min(chi_best[a] + chi_best[n - a] + ((a + 1) // 2) * ((n - a + 1) // 2) for a in range(2, n - 1))
        best_name, best_terms = min(cands.items(), key=lambda kv: len(kv[1]))
        chi_best[n] = len(best_terms)
        F = fidelity_bound_state(n)
        line = f"n={n:2d}: "
        for name, terms in cands.items():
            res, ok = verify(n, terms)
            line += f"{name}: {len(terms)} terms (residual {res:.1e}, stabilizer terms {'ok' if ok else 'FAIL'}); "
        line += f"product blocking: {prod}; best {chi_best[n]}; chi/n^2 = {chi_best[n]/n**2:.4f}; F = {F:.5f}; F*best = {F*chi_best[n]:.4f}"
        print(line, flush=True)
        if n <= 7:
            # partial sums of the best construction and sieve states: exact F times number of terms
            psums = []
            acc = np.zeros(1 << n, dtype=np.complex128)
            for k, t in enumerate(best_terms, 1):
                acc = acc + t
                if k in (1, 2, 3, len(best_terms)) or k % 2 == 0:
                    Fk = stab_fidelity(acc, n)
                    psums.append(f"k={k}: F={Fk:.4f}, F*k={Fk*k:.3f}")
            sv = sum(sieve_terms(n))
            Fs = stab_fidelity(sv, n)
            print(f"    partial sums of '{best_name}': " + "; ".join(psums))
            print(f"    sieve state 1_(|x|=2 mod 4): support {int(np.abs(sv).sum())}, F = {Fs:.4f} (= N_2/2^(n-1) = {np.abs(sv).sum()/2**(n-1):.4f}), F*2 = {2*Fs:.4f}", flush=True)
        rows.append((n, chi_best[n]))
    print("summary n:best", rows)


if __name__ == "__main__":
    main()
