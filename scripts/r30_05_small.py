"""Route 05 (round 30): exact small data for block compositions and rank-2 families on <= 6 qubits.

Usage: uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r30_05_small.py
For each 0/1 function: chi <= 2 decided exactly (S0180 shapes with explicit phase check, the
route 44 code; the X-shape phase check is only run on flats of dimension <= 4, otherwise the
answer is printed as '?'), exact F2 degree, and deg_eps for eps = 1/4, 1/8, 1/16 from exact
distances to RM(d,6) (r30_05_rm6.py). Functions on fewer than 6 qubits are padded with free
qubits (f tensor 1), which changes neither chi nor deg_eps.
"""
import itertools
from r29_44_lib import anf_degree, mask_to_vec
from r29_44_rank2 import flat_set, degree_on_hull, x_ok
from r29_44_flats import points
from r30_05_rm6 import RM6, syn

N = 64


def chi_le2(mask):
    if mask == 0:
        return 0
    F = flat_set(6)
    if mask in F:
        return 1
    if degree_on_hull(mask) <= 2:
        return 2
    unknown = False
    for A in F:
        if A & mask == mask and (A & ~mask) in F:
            return 2
        B = A ^ mask
        if B in F and (A & B) not in (A, B) and A < B:
            if max(bin(A).count("1"), bin(B).count("1")) > 16:
                unknown = True
            elif x_ok(A, B):
                return 2
    return "?" if unknown else ">=3"


def from_fun(fun, n):
    """Mask on 6 qubits of fun(x) for x in F_2^n, padded by 6-n free qubits."""
    return sum(1 << p for p in range(N) if fun(p & ((1 << n) - 1)))


def wt(x):
    return bin(x).count("1")


def compose(F, g, k, m):
    def h(x):
        z = [g((x >> (m * j)) & ((1 << m) - 1)) for j in range(k)]
        return F(z)
    return h, k * m


G = {"and2": (lambda y: y == 3, 2), "w3": (lambda y: wt(y) == 1, 3),
     "maj3": (lambda y: wt(y) >= 2, 3), "or2": (lambda y: y != 0, 2)}
FF = {"xor": lambda z: sum(z) % 2 == 1, "and": lambda z: all(z), "or": lambda z: any(z),
      "mod3_0": lambda z: sum(z) % 3 == 0, "mod3_1": lambda z: sum(z) % 3 == 1,
      "maj": lambda z: 2 * sum(z) > len(z)}

rm = RM6()
print("RM(3,6) coset weights: max", int(rm.minw.max()), "count>8", int((rm.minw > 8).sum()), flush=True)


def report(name, mask):
    d = anf_degree(mask_to_vec(mask, 6))
    de = [rm.deg_eps(mask, e) for e in (0.25, 0.125, 0.0625)]
    c = chi_le2(mask)
    print(f"{name:28s} |S|={wt(mask):2d} chi={c} deg={d} deg_1/4,1/8,1/16={de}", flush=True)
    return c, de


rows = []
for gname, (g, m) in G.items():
    for k in (2, 3):
        if k * m > 6:
            continue
        for fname, F in FF.items():
            if fname == "maj" and k == 2:
                continue
            h, n = compose(F, g, k, m)
            rows.append(report(f"{fname}_{k} o {gname}", from_fun(h, n)))

# (d) rank-2 shapes on 6 qubits, in AGL normal form: Q = 1_A * [q = b] with A = {x_0..x_{c-1} = 0}
# and q a canonical quadratic in the free coordinates; N = A2 minus A1 for coordinate flats.
print("--- (d) rank-<=2 normal forms on 6 qubits", flush=True)
best = {}
for c in range(4):
    free = list(range(c, 6))
    d = len(free)
    for h in range(d // 2 + 1):
        for lin in (0, 1):
            if 2 * h + lin > d:
                continue
            for b in (0, 1):
                def q(x, h=h, lin=lin, free=free):
                    v = sum(((x >> free[2 * i]) & 1) * ((x >> free[2 * i + 1]) & 1) for i in range(h))
                    return (v + (lin * ((x >> free[2 * h]) & 1) if lin else 0)) % 2
                mask = sum(1 << x for x in range(N) if all(not (x >> i) & 1 for i in range(c)) and q(x) == b)
                if mask == 0:
                    continue
                cc, de = report(f"Q c={c} h={h} lin={lin} b={b}", mask)
                best[cc] = [max(u, v) for u, v in zip(best.get(cc, [0, 0, 0]), de)]
for c1 in range(1, 6):
    for c2 in range(c1):
        A2 = sum(1 << x for x in range(N) if x & ((1 << c2) - 1) == 0)
        A1 = sum(1 << x for x in range(N) if x & ((1 << c1) - 1) == 0)
        cc, de = report(f"N codim {c2} minus {c1}", A2 & ~A1)
        best[cc] = [max(u, v) for u, v in zip(best.get(cc, [0, 0, 0]), de)]
print("max deg_eps over the normal forms, by chi:", best, flush=True)

print("--- references (chi from the ledger where known)", flush=True)
report("t3_0 (n=6, chi=3, S1429)", from_fun(lambda x: wt(x) % 3 == 0, 6))
report("t3_1 (n=6, chi in [4,6])", from_fun(lambda x: wt(x) % 3 == 1, 6))
report("maj6 |x|>=4", from_fun(lambda x: wt(x) >= 4, 6))
report("maj6 |x|>=3", from_fun(lambda x: wt(x) >= 3, 6))
import random
rng = random.Random(5)
for t in range(4):
    report(f"random #{t}", rng.getrandbits(64))
