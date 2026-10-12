"""Route 48: own check of S1306 (cat_6, cat_7) and of the cat-adapted QPG span of T^6 (S1304).
Rays: every vector of V_6 is weight-symmetric on even weights (complete candidate list); for the
direct sums V_6 (+) C_1 V_6 and V_6|0> (+) C_1 V_6|1> a stabilizer state restricts to stabilizer
states (or 0) on the two halves, so candidates are u + lam w with u, w rays or 0, lam in mu_4.
usage: uv run --with numpy python scripts/r29_48_cat.py
"""
import itertools
from r29_48_span import *

HALF = (Fr(1, 2), Fr(0), Fr(0), Fr(0))


def e2(x):
    w_ = pc(x); return (w_ * (w_ - 1) // 2) % 2


def V6():
    s1 = [-1] * 64; s1[0] = 0; s1[63] = 3
    s2 = [0 if pc(x) % 2 == 0 else -1 for x in range(64)]
    s3 = [2 * e2(x) if pc(x) % 2 == 0 else -1 for x in range(64)]
    return [tuple(s1), tuple(s2), tuple(s3)]


def C1(s, n, q):
    """C_1 = X_q S_q^dagger on qubit q (bit q)."""
    out = []
    for x in range(1 << n):
        y = x ^ (1 << q)
        out.append(-1 if s[y] < 0 else (s[y] + 3 * (y >> q & 1)) % 4)
    return tuple(out)


def tplus(n):
    return [IPOW[(pc(x) // 2) % 4] if pc(x) % 2 == 0 else ZERO for x in range(1 << n)]


def norm1(code):
    nz = [x for x, c in enumerate(code) if c >= 0]
    return tuple(-1 if c < 0 else (c - code[nz[0]]) % 4 for c in code)


def rays_direct(A, B):
    """rays of span(A) (+) span(B) (disjoint supports) from the ray lists A, B of the summands."""
    out = set(norm1(a) for a in A) | set(norm1(b) for b in B)
    for a in A:
        for b in B:
            for lam in range(4):
                c = tuple(a[x] if a[x] >= 0 else ((b[x] + lam) % 4 if b[x] >= 0 else -1) for x in range(len(a)))
                if is_stab(c):
                    out.add(norm1(c))
    return sorted(out)


def report(label, basis, rays, target, rational=True):
    ex = [v for v in smith_vpi([kvec(r) for r in rays]) if v < INF]
    ds = []
    for B in itertools.combinations(rays, len(basis)):
        c = solve([kvec(s) for s in B], target)
        if c in (None, "dependent"):
            continue
        ds.append(max(0, -min(vpi(z) for z in c)))
    unit = "varpi" if rational else "pi"
    ds = [d // 2 if rational else d for d in ds] if rational else ds
    print(label, "rays", len(rays), "pi-exps", ex, "bases", len(ds), "e_min (%s)" % unit, min(ds),
          "depths", sorted(set(ds)), flush=True)


def main():
    b6 = V6(); tp6 = tplus(6)
    c = solve([kvec(s) for s in b6], tp6)
    want = [scal(Fr(2), ONE), scal(Fr(1, 2), sub(I_, ONE)), scal(Fr(-1, 2), add(I_, ONE))]
    print("cat_6 = 2 s1 + (i-1)/2 s2 - (1+i)/2 s3 exactly:", c == want, " pi-vals", [vpi(z) for z in c])
    r6 = []
    for a in itertools.product(range(-1, 4), repeat=4):  # values on weights 0, 2, 4, 6
        if max(a) < 0:
            continue
        code = tuple(a[pc(x) // 2] if pc(x) % 2 == 0 else -1 for x in range(64))
        if is_stab(code) and solve([kvec(s) for s in b6], kvec(code)) not in (None, "dependent"):
            r6.append(norm1(code))
    r6 = sorted(set(r6))
    print("V_6 rays:", len(r6), " = basis up to phase:", set(r6) == set(norm1(s) for s in b6))
    report("cat_6 span:", b6, r6, tp6)
    # T^6 = cat_6 + w C_1 cat_6, cat-adapted QPG decomposition
    q6 = b6 + [C1(s, 6, 5) for s in b6]
    ct = solve([kvec(s) for s in q6], t_vec(6))
    print("T^6 coefficients = (a_j, w a_j):", ct == c + [mul(W, z) for z in c], " pi-vals", [vpi(z) for z in ct])
    rq = rays_direct(r6, [C1(s, 6, 5) for s in r6])
    report("T^6 QPG span:", q6, rq, t_vec(6), rational=False)
    # cat_7 = cat_6 |0> + i C_1 cat_6 |1>, new qubit = bit 0
    up = lambda s: tuple(s[X >> 1] if X % 2 == 0 else -1 for X in range(128))
    dn = lambda s: tuple(-1 if X % 2 == 0 or s[X >> 1] < 0 else (s[X >> 1] + 1) % 4 for X in range(128))
    b7 = [up(s) for s in b6] + [dn(C1(s, 6, 5)) for s in b6]
    c7 = solve([kvec(s) for s in b7], tplus(7))
    print("cat_7 coefficients = (a_j, a_j):", c7 == c + c)
    r7 = rays_direct([up(s) for s in r6], [dn(C1(s, 6, 5)) for s in r6])
    report("cat_7 span:", b7, r7, tplus(7))


if __name__ == "__main__":
    main()
