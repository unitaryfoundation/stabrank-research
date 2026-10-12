"""Round 30 route 07: every optimal (3-term) decomposition of W_6 = t restricted to {x_7 = 1}.

Points y in F_2^6 with x_7 = parity(y) = 1.  W_6 = (W_5 on F = {bit5 = 0}) + delta_{y=32}.
(1) All decompositions of W_5 (on the 4-flat F) with <= 3 terms, by the double quotient
    (s1 over ALL 36,720 states of F; classes in C^16 / span(s1, t) compared mod a prime,
    every candidate re-solved exactly).
(2) [[S0185]](ii): no piece of an optimal W_6 decomposition lies inside {x_6 = 1} and the
    restriction to {x_6 = 0} is an optimal W_5 decomposition with the same coefficients; so
    each optimal W_6 decomposition is a lift |0>a_j + |1> mu_j P_j a_j (S0373) of one of them
    with sum_j c_j mu_j P_j a_j = delta_{32}.  Lifts: all 5-qubit Paulis with odd X-part on
    bits 0..4, mu in mu_4 or 0; the third lift is looked up (meet in the middle).
Writes logs/r30_07_w6.json (states as 64 codes 0,1,i,-1,-i over y; exact coefficients).
usage: uv run --with numpy python scripts/r30_07_w6.py
"""
import sys
import os
import json
import time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_41_stab import stab_states                      # noqa: E402
from r29_41_exact import solve, depth, cstr, g as gq      # noqa: E402
import r30_07_lib as L                                   # noqa: E402

pc = L.pc
F = [y for y in range(32) if pc(y) % 2 == 1]             # chart order: F[z] = y
assert len(F) == 16
S4 = stab_states(4)
# chart z (4 bits) -> point: use an affine chart of F
p0, basis, span = F[0], [], {0}
for y in F[1:]:
    v = y ^ p0
    if v not in span:
        basis.append(v)
        span |= {s ^ v for s in span}
chart = []
for z in range(16):
    y = p0
    for k in range(4):
        if (z >> k) & 1:
            y ^= basis[k]
    chart.append(y)
assert sorted(chart) == F
t5 = np.array([1.0 if pc(y) == 1 else 0.0 for y in chart], dtype=np.complex128)
SM, TM = L.to_mod(S4), L.to_mod(t5)


def w5_decompositions():
    found, t0 = set(), time.time()
    for a in range(len(S4)):
        s1 = S4[a]
        pq = next(((p, q) for p in range(16) for q in range(p + 1, 16)
                   if abs(s1[p] * t5[q] - s1[q] * t5[p]) > 0.5), None)
        if pq is None:
            found.add((a,))
            continue
        p, q = pq
        d = s1[p] * t5[q] - s1[q] * t5[p]
        A = S4[:, p] * t5[q] - S4[:, q] * t5[p]
        B = s1[p] * S4[:, q] - s1[q] * S4[:, p]
        Rm = (L.to_mod(np.array([d]))[0] * SM - L.to_mod(A)[:, None] * SM[a][None, :]
              - L.to_mod(B)[:, None] * TM[None, :]) % L.PR
        M, nz, h = L.proj_classes(Rm)
        for b in np.nonzero(~nz)[0]:
            if b != a:
                found.add(tuple(sorted((a, int(b)))))
        live = np.nonzero(nz)[0]
        order = live[np.argsort(h[live], kind="stable")]
        for grp in L.dup_groups(order, h[order]):
            for i in range(len(grp)):
                for j in range(i + 1, len(grp)):
                    b, c = int(grp[i]), int(grp[j])
                    if a not in (b, c) and np.array_equal(M[b], M[c]):
                        C3 = np.stack([s1, S4[b], S4[c]], axis=1)
                        if abs(np.linalg.det(C3.conj().T @ C3)) > 0.5:   # independent triple
                            found.add(tuple(sorted((a, b, c))))
        if a % 5000 == 0:
            print(f"  s1 {a}/{len(S4)} candidates {len(found)} ({time.time() - t0:.0f}s)",
                  flush=True)
    good = {1: [], 2: [], 3: []}
    for D in sorted(found):
        c = solve([S4[i] for i in D], t5)
        if c is not None and all(z != (0, 0) for z in c):
            good[len(D)].append((D, c))
    return good


def y_vec(chart_vec):
    v = np.zeros(64, dtype=np.complex128)
    for z, y in enumerate(chart):
        v[y] = chart_vec[z]
    return v


def lifts(a):
    """Distinct mu P a on the points y + 32 (P: X^alpha Z^z on bits 0..4, alpha odd)."""
    seen, out = set(), [np.zeros(64, dtype=np.complex128)]
    for alpha in range(32):
        if pc(alpha) % 2 == 0:
            continue
        for zz in range(32):
            v = np.zeros(64, dtype=np.complex128)
            for u in range(32):
                v[u | 32] = (-1) ** pc(zz & (u ^ alpha)) * a[u ^ alpha]
            nzi = np.nonzero(np.abs(v) > 1e-9)[0]
            key = tuple(np.round(v / v[nzi[0]], 6).tolist())
            if key not in seen:
                seen.add(key)
                for mu in (1, 1j, -1, -1j):
                    out.append(mu * v / v[nzi[0]])
    return out


def code(v):
    tab = {(0, 0): 0, (1, 0): 1, (0, 1): 2, (-1, 0): 3, (0, -1): 4}
    return [tab[(int(round(z.real)), int(round(z.imag)))] for z in v]


def main():
    t0 = time.time()
    good = w5_decompositions()
    print(f"W_5: rank-1 {len(good[1])}, 2-term {len(good[2])}, 3-term {len(good[3])} "
          f"decompositions ({time.time() - t0:.0f}s)", flush=True)
    W6 = np.array([1.0 if (pc(y) == 1) else 0.0 for y in range(64)], dtype=np.complex128)
    delta = np.zeros(64, dtype=np.complex128)
    delta[32] = 1
    out, seen = [], set()
    for D, c in good[3]:
        cs = [float(z[0]) + 1j * float(z[1]) for z in c]
        A = [y_vec(S4[i]) for i in D]
        O = [lifts(a) for a in A]
        k3 = {tuple(np.round(v, 6).tolist()): i for i, v in enumerate(O[2])}
        for i1, l1 in enumerate(O[0]):
            for i2, l2 in enumerate(O[1]):
                need = (delta - cs[0] * l1 - cs[1] * l2) / cs[2]
                i3 = k3.get(tuple(np.round(need, 6).tolist()))
                if i3 is None:
                    continue
                terms = [A[0] + l1, A[1] + l2, A[2] + O[2][i3]]
                cc = solve(terms, W6)
                assert cc is not None, "lift failed the exact check"
                key = tuple(sorted(tuple(code(v / v[np.nonzero(np.abs(v) > 1e-9)[0][0]]))
                                   for v in terms))
                if key in seen:
                    continue
                seen.add(key)
                out.append({"states": [code(v) for v in terms], "coeffs": [cstr(z) for z in cc],
                            "depth": depth(cc)})
    print(f"W_6: {len(out)} optimal decompositions, depths "
          f"{sorted(set(o['depth'] for o in out))} ({time.time() - t0:.0f}s)", flush=True)
    od = "attacks/round30-structure/logs" if os.path.isdir("attacks/round30-structure") else "logs"
    os.makedirs(od, exist_ok=True)
    json.dump({"decompositions": out}, open(f"{od}/r30_07_w6.json", "w"))


if __name__ == "__main__":
    main()
