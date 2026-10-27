"""Bevins-style substitutions in the abstract single-qubit setting.

A substitution of order j is a linear map Phi: C^2 -> (C^2)^{(x)j} with
Phi(u) = u^{(x)j}; its cost is max over the six rays d of the word rank of
Phi(d).  With x = Phi(a), y = Phi(b): x + w y = u^{(x)j} and the six images
are x, y, x + eta y (eta in {1,-1,i,-i}).

Lower bound: any two images span the plane, which contains u^{(x)j}, so
rank(image_s) + rank(image_s') >= W_j for all s != s', hence cost >= W_j/2.

Tools:
  galois_costs(j)    cost of the Q(i)-rational substitution x = E_j, y = O_j
  heuristic(words)   the first-letter grouping heuristic with all 720 ray
                     permutations
  latin_split(j)     exact search for cost-3 substitutions at j = 5 (both
                     x and y must have rank 3 and S_x + S_y a Latin solution)
  solve_ilp(j, ...)  the full coupled MILP (HiGHS)
"""

from __future__ import annotations

import itertools
import json
import os
import time
from typing import Any, Sequence

import numpy as np
import scipy.sparse as sp

import extend_search as X
import hword as H
import latin_search as L
import rank3 as R

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")

# image_s = alpha_s x + beta_s y, in letter order 0 1 + - i j
IMAGES: dict[str, tuple[complex, complex]] = {
    "0": (1, 0),
    "1": (0, 1),
    "+": (1, 1),
    "-": (1, -1),
    "i": (1, 1j),
    "j": (1, -1j),
}


def word_rank_exact(v: np.ndarray, max_rank: int = 3) -> tuple[int | None, list[tuple[str, complex]] | None]:
    """Exact word rank if <= max_rank (<= 3 supported), else (None, None)."""
    if float(np.max(np.abs(v))) < 1e-9:
        return 0, []
    e = X.rank1_word(v)
    if e is not None:
        return 1, [e]
    e2 = X.expand_rank_le2(v)
    if e2 is not None:
        return 2, e2
    if max_rank >= 3:
        e3 = R.expand_rank_le3(v)
        if e3 is not None:
            return 3, e3
    return None, None


def galois_costs(j: int) -> dict[str, Any]:
    E, O = H.galois_targets(j)
    out: dict[str, Any] = {}
    for s, (al, be) in IMAGES.items():
        v = al * E + be * O
        r, e = word_rank_exact(v, 3)
        out[s] = {"rank": r if r is not None else ">3", "expansion": [[w, [c.real, c.imag]] for w, c in e] if e else None}
    ranks = [o["rank"] for o in out.values()]
    out["cost"] = max(r for r in ranks) if all(isinstance(r, int) for r in ranks) else ">3"
    return out


# ----------------------------------------------------------------------------
# first-letter grouping heuristic
# ----------------------------------------------------------------------------


def heuristic(words: Sequence[str], tol: float = 1e-8) -> list[dict[str, Any]]:
    """Group a W_{j+1} identity by first letter and test all 720 ray permutations."""
    k = len(words[0])
    j = k - 1
    tgt = H.u_power(k)
    c, res = H.exact_coefs(words, tgt)
    assert res < 1e-8
    n = 2**j
    groups: dict[str, np.ndarray] = {s: np.zeros(n, dtype=complex) for s in H.LETTERS}
    sizes: dict[str, int] = {s: 0 for s in H.LETTERS}
    for w, cw in zip(words, c):
        groups[w[0]] += cw * H.word_vector(w[1:])
        sizes[w[0]] += 1
    hits = []
    tgt_j = H.u_power(j)
    rays = list(H.LETTERS)
    for perm in itertools.permutations(rays):
        pi = dict(zip(rays, perm))
        Xs = {s: groups[pi[s]] for s in rays}
        # unknown lambda_s (6 complex); Phi(d_s) = lambda_s X_{pi(s)}
        # consistency: Phi(d_+) = Phi(a) + Phi(b) etc, and Phi(u) = u^{(x)j}
        rows = []
        rhs = []
        for s in "+-ij":
            al, be = IMAGES[s]
            row = np.zeros((n, 6), dtype=complex)
            row[:, rays.index(s)] = Xs[s]
            row[:, 0] -= al * Xs["0"]
            row[:, 1] -= be * Xs["1"]
            rows.append(row)
            rhs.append(np.zeros(n, dtype=complex))
        row = np.zeros((n, 6), dtype=complex)
        row[:, 0] = Xs["0"]
        row[:, 1] = H.W8 * Xs["1"]
        rows.append(row)
        rhs.append(tgt_j)
        Mx = np.vstack(rows)
        b = np.concatenate(rhs)
        lam, *_ = np.linalg.lstsq(Mx, b, rcond=None)
        r = float(np.max(np.abs(Mx @ lam - b)))
        if r < tol:
            cost = max(sizes[pi[s]] if abs(lam[i]) > tol else 0 for i, s in enumerate(rays))
            hits.append({"perm": "".join(perm), "lambda": [[z.real, z.imag] for z in lam], "cost": cost, "residual": r})
    return hits


# ----------------------------------------------------------------------------
# exact cost-3 search at j = 5 via Latin splits
# ----------------------------------------------------------------------------


def latin_split(j: int, reps: Sequence[tuple[str, ...]], max_cost: int = 3) -> list[dict[str, Any]]:
    """Cost-<=max_cost substitutions with S_x, S_y a split of a minimal solution.

    Complete for j = 5, max_cost = 3 (rank x + rank y >= W_5 = 6 forces both
    ranks to be 3 and S_x, S_y disjoint, so their union is a Latin solution).
    """
    tgt = H.u_power(j)
    hits = []
    for S in reps:
        c, res = H.exact_coefs(S, tgt)
        assert res < 1e-8
        vecs = [cw * H.word_vector(w) for w, cw in zip(S, c)]
        idx = range(len(S))
        for rx in range(1, len(S)):
            if rx > max_cost or len(S) - rx > max_cost:
                continue
            for Sx in itertools.combinations(idx, rx):
                Sy = [i for i in idx if i not in Sx]
                x = sum(vecs[i] for i in Sx)
                y = sum(vecs[i] for i in Sy) / H.W8
                ranks = {"0": rx, "1": len(Sy)}
                ok = True
                exps = {}
                for s in "+-ij":
                    al, be = IMAGES[s]
                    r, e = word_rank_exact(al * x + be * y, max_cost)
                    if r is None:
                        ok = False
                        break
                    ranks[s] = r
                    exps[s] = e
                if ok:
                    hits.append(
                        {
                            "solution": list(S),
                            "S_x": [S[i] for i in Sx],
                            "S_y": [S[i] for i in Sy],
                            "ranks": ranks,
                            "cost": max(ranks.values()),
                            "expansions": {s: [[w, [cc.real, cc.imag]] for w, cc in e] for s, e in exps.items()},
                        }
                    )
    return hits


# ----------------------------------------------------------------------------
# coupled MILP
# ----------------------------------------------------------------------------


def solve_ilp(
    j: int,
    M: float = 8.0,
    time_limit: float | None = None,
    threads: int = 0,
    verbose: bool = True,
    warm: dict[str, list[str]] | None = None,
    xy_bound: float = 64.0,
    cost_upper: float | None = None,
) -> dict[str, Any]:
    import highspy

    t0 = time.time()
    A = H.word_matrix(j)
    n, N = A.shape
    Ar, Ai = H._real_split(A)
    I = sp.identity(N, format="csc")
    In = sp.identity(n, format="csc")
    S = 6
    # variable layout: for s: z (N), cr (N), ci (N); then xr, xi, yr, yi (n each); C
    def zcol(s: int) -> int:
        return s * 3 * N

    def crcol(s: int) -> int:
        return s * 3 * N + N

    def cicol(s: int) -> int:
        return s * 3 * N + 2 * N

    base = S * 3 * N
    xr, xi, yr, yi = base, base + n, base + 2 * n, base + 3 * n
    Ccol = base + 4 * n
    nvar = Ccol + 1
    blocks: list[sp.coo_matrix] = []
    lo: list[np.ndarray] = []
    hi: list[np.ndarray] = []
    row0 = 0

    def add(block_entries: list[tuple[int, Any]], nrows: int, l: np.ndarray, h: np.ndarray) -> None:
        nonlocal row0
        for col, mat in block_entries:
            m = sp.coo_matrix(mat)
            blocks.append(sp.coo_matrix((m.data, (m.row + row0, m.col + col)), shape=(nrows + row0, nvar)))
        lo.append(l)
        hi.append(h)
        row0 += nrows

    wj = H.u_power(j)
    for s, letter in enumerate(H.LETTERS):
        al, be = IMAGES[letter]
        al, be = complex(al), complex(be)
        # Re: Ar cr - Ai ci - Re(al) xr + Im(al) xi - Re(be) yr + Im(be) yi = 0
        add(
            [
                (crcol(s), Ar),
                (cicol(s), -Ai),
                (xr, -al.real * In),
                (xi, al.imag * In),
                (yr, -be.real * In),
                (yi, be.imag * In),
            ],
            n,
            np.zeros(n),
            np.zeros(n),
        )
        # Im: Ai cr + Ar ci - Im(al) xr - Re(al) xi - Im(be) yr - Re(be) yi = 0
        add(
            [
                (crcol(s), Ai),
                (cicol(s), Ar),
                (xr, -al.imag * In),
                (xi, -al.real * In),
                (yr, -be.imag * In),
                (yi, -be.real * In),
            ],
            n,
            np.zeros(n),
            np.zeros(n),
        )
        for sgn in (1.0, -1.0):
            for col in (crcol(s), cicol(s)):
                add([(col, sgn * I), (zcol(s), -M * I)], N, np.full(N, -np.inf), np.zeros(N))
        # C - sum z >= 0
        add([(zcol(s), -np.ones((1, N))), (Ccol, np.ones((1, 1)))], 1, np.zeros(1), np.full(1, np.inf))
    # x + w y = u^{(x)j}
    add([(xr, In), (yr, H.W8.real * In), (yi, -H.W8.imag * In)], n, wj.real, wj.real)
    add([(xi, In), (yi, H.W8.real * In), (yr, H.W8.imag * In)], n, wj.imag, wj.imag)
    # pair cuts: z^s + z^s' >= W_j
    Wj = H.restriction_lower_bounds(j)[j]
    for s1, s2 in itertools.combinations(range(S), 2):
        add([(zcol(s1), np.ones((1, N))), (zcol(s2), np.ones((1, N)))], 1, np.full(1, float(Wj)), np.full(1, np.inf))
    # every block was built with the row count known at the time; pad to row0
    parts = []
    for b in blocks:
        b2 = sp.coo_matrix((b.data, (b.row, b.col)), shape=(row0, nvar))
        parts.append(b2)
    Amat = sp.csc_matrix(sum(parts[1:], parts[0]))
    row_lo = np.concatenate(lo)
    row_hi = np.concatenate(hi)
    col_lo = np.full(nvar, -M)
    col_hi = np.full(nvar, M)
    for s in range(S):
        col_lo[zcol(s) : zcol(s) + N] = 0
        col_hi[zcol(s) : zcol(s) + N] = 1
    col_lo[base:Ccol] = -xy_bound
    col_hi[base:Ccol] = xy_bound
    col_lo[Ccol] = 0
    col_hi[Ccol] = cost_upper if cost_upper is not None else N
    cost = np.zeros(nvar)
    cost[Ccol] = 1.0
    integrality = np.zeros(nvar, dtype=int)
    for s in range(S):
        integrality[zcol(s) : zcol(s) + N] = 1
    integrality[Ccol] = 1

    h = highspy.Highs()
    h.setOptionValue("output_flag", verbose)
    if threads:
        h.setOptionValue("threads", threads)
    if time_limit is not None:
        h.setOptionValue("time_limit", float(time_limit))
    h.setOptionValue("mip_rel_gap", 0.0)
    h.setOptionValue("mip_abs_gap", 0.0)
    h.setOptionValue("mip_feasibility_tolerance", 1e-9)
    lp = highspy.HighsLp()
    lp.num_col_ = nvar
    lp.num_row_ = row0
    lp.col_cost_ = cost
    lp.col_lower_ = col_lo
    lp.col_upper_ = col_hi
    lp.row_lower_ = row_lo
    lp.row_upper_ = row_hi
    lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
    lp.a_matrix_.start_ = Amat.indptr.astype(np.int32)
    lp.a_matrix_.index_ = Amat.indices.astype(np.int32)
    lp.a_matrix_.value_ = Amat.data.astype(float)
    lp.integrality_ = [highspy.HighsVarType.kInteger if v else highspy.HighsVarType.kContinuous for v in integrality]
    h.passModel(lp)
    if warm is not None:
        # warm: dict letter -> words; x, y from the Galois plane or given explicitly
        sol = np.zeros(nvar)
        xw = np.asarray(warm.get("x", H.galois_targets(j)[0]), dtype=complex)
        yw = np.asarray(warm.get("y", H.galois_targets(j)[1]), dtype=complex)
        sol[xr : xr + n] = xw.real
        sol[xi : xi + n] = xw.imag
        sol[yr : yr + n] = yw.real
        sol[yi : yi + n] = yw.imag
        Cval = 0
        for s, letter in enumerate(H.LETTERS):
            al, be = IMAGES[letter]
            v = al * xw + be * yw
            ws = warm[letter]
            if ws:
                cs, res = H.exact_coefs(ws, v)
                assert res < 1e-6
                for w, cc in zip(ws, cs):
                    idx = H.support_from_words([w])[0]
                    sol[zcol(s) + idx] = 1
                    sol[crcol(s) + idx] = cc.real
                    sol[cicol(s) + idx] = cc.imag
            Cval = max(Cval, len(ws))
        sol[Ccol] = Cval
        H.set_highs_solution(h, sol)
    h.run()
    info = h.getInfo()
    x = np.asarray(h.getSolution().col_value)
    out: dict[str, Any] = {
        "j": j,
        "status": h.modelStatusToString(h.getModelStatus()),
        "wall": time.time() - t0,
        "dual_bound": float(info.mip_dual_bound),
        "lower_bound_pairs": (Wj + 1) // 2,
    }
    if len(x) == nvar:
        xv = x[xr : xr + n] + 1j * x[xi : xi + n]
        yv = x[yr : yr + n] + 1j * x[yi : yi + n]
        images = {}
        cost_found = 0
        for s, letter in enumerate(H.LETTERS):
            supp = [int(i) for i in np.where(x[zcol(s) : zcol(s) + N] > 0.5)[0]]
            ws = H.words_from_support(j, supp)
            al, be = IMAGES[letter]
            v = al * xv + be * yv
            cs, res = H.exact_coefs(ws, v) if ws else (np.array([]), float(np.max(np.abs(v))))
            images[letter] = {"words": ws, "coefs": [[cc.real, cc.imag] for cc in cs], "residual": res}
            cost_found = max(cost_found, len(ws))
        out["cost"] = cost_found
        out["C_var"] = float(x[Ccol])
        out["x"] = [[z.real, z.imag] for z in xv]
        out["y"] = [[z.real, z.imag] for z in yv]
        out["images"] = images
        out["phi_residual"] = float(np.max(np.abs(xv + H.W8 * yv - wj)))
    return out


def save(name: str, rec: Any) -> None:
    os.makedirs(RES, exist_ok=True)
    json.dump(rec, open(os.path.join(RES, name), "w"), indent=1)


if __name__ == "__main__":
    import sys

    mode = sys.argv[1]
    if mode == "galois":
        for j in range(1, 7):
            t0 = time.time()
            g = galois_costs(j)
            print(f"j={j}: cost {g['cost']}  ranks", {s: g[s]["rank"] for s in H.LETTERS}, f"{time.time()-t0:.1f}s", flush=True)
            save(f"galois_j{j}.json", g)
    elif mode == "heuristic":
        lat = json.load(open(os.path.join(RES, "latin_solutions.json")))
        allhits = {}
        for k in sorted(lat, key=int):
            for S in lat[k]:
                hits = heuristic(S)
                allhits[" ".join(S)] = hits
                print(f"k={k} {S}: {len(hits)} consistent permutations; costs {sorted({h['cost'] for h in hits})}", flush=True)
        extra = sys.argv[2:]
        for path in extra:
            for S in json.load(open(path)):
                hits = heuristic(S)
                allhits[" ".join(S)] = hits
                print(f"{path} {S}: {len(hits)} consistent permutations; costs {sorted({h['cost'] for h in hits})}", flush=True)
        save("heuristic_hits.json", allhits)
    elif mode == "latin_split":
        j = int(sys.argv[2])
        lat = json.load(open(os.path.join(RES, "latin_solutions.json")))
        reps = [tuple(s) for s in lat[str(j)]]
        t0 = time.time()
        hits = latin_split(j, reps, max_cost=3)
        print(f"j={j}: {len(hits)} cost<=3 substitutions from Latin splits ({time.time()-t0:.0f}s)", flush=True)
        for hh in hits:
            print("  ", hh["S_x"], hh["S_y"], hh["ranks"])
        save(f"latin_split_j{j}.json", hits)
    elif mode == "ilp":
        j = int(sys.argv[2])
        tl = float(sys.argv[3]) if len(sys.argv) > 3 else 600.0
        th = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        g = galois_costs(j)
        warm = None
        if isinstance(g["cost"], int):
            warm = {s: [w for w, _ in g[s]["expansion"]] for s in H.LETTERS}
        else:
            vand = tuple(c * j for c in H.LETTERS[: j + 1])
            warm = {s: list(vand) for s in H.LETTERS}
            warm["1"] = []
            warm["x"] = H.u_power(j)
            warm["y"] = np.zeros(2**j)
        out = solve_ilp(j, time_limit=tl, threads=th, warm=warm)
        print(json.dumps({kk: v for kk, v in out.items() if kk not in ("x", "y", "images")}, indent=1), flush=True)
        if "images" in out:
            for s, im in out["images"].items():
                print(" ", s, im["words"], f"res={im['residual']:.1e}")
        save(f"subst_ilp_j{j}.json", out)
