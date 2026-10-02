"""Driver: exact flat rank of various targets via flatsat.solve.
usage: python targets.py <name> <args...> <rmin> <rmax>
names: dicke n k | g m (weights 1..2 on F_2^m) | ball m R (weight <= R) |
       kab a b (delta_{a,1} x delta_{b,1} on a+b qubits) | kabred a b (reduced: delta_{a,1} x [|v|<=1], a+b-1 qubits) |
       e4 m | mod m M S (indicator |y| mod M in S, S comma-separated) | layers m S (|y| in S)"""
import sys
from f2_flatrank_sat import solve

def popc(x): return bin(x).count("1")

def target(name, args):
    if name == "dicke":
        n, k = args; return n, [1 if popc(x) == k else 0 for x in range(1 << n)]
    if name == "g":
        (m,) = args; return m, [1 if popc(x) in (1, 2) else 0 for x in range(1 << m)]
    if name == "ball":
        m, R = args; return m, [1 if popc(x) <= R else 0 for x in range(1 << m)]
    if name == "kab":
        a, b = args; n = a + b
        return n, [1 if popc(x & ((1 << a) - 1)) == 1 and popc(x >> a) == 1 else 0 for x in range(1 << n)]
    if name == "kabred":
        a, b = args; n = a + b - 1
        return n, [1 if popc(x & ((1 << a) - 1)) == 1 and popc(x >> a) <= 1 else 0 for x in range(1 << n)]
    if name == "e4":
        (m,) = args
        from math import comb
        return m, [comb(popc(x), 4) % 2 for x in range(1 << m)]
    if name == "mod":
        m, M, S = args[0], args[1], set(args[2:])
        return m, [1 if popc(x) % M in S else 0 for x in range(1 << m)]
    if name == "layers":
        m, S = args[0], set(args[1:])
        return m, [1 if popc(x) in S else 0 for x in range(1 << m)]
    raise ValueError(name)

if __name__ == "__main__":
    name = sys.argv[1]
    nums = list(map(int, sys.argv[2:]))
    rmin, rmax = nums[-2], nums[-1]
    n, tgt = target(name, nums[:-2])
    tag = name + "_" + "_".join(map(str, nums[:-2]))
    for r in range(rmin, rmax + 1):
        res, flats, dt = solve(n, tgt, r, tag, timeout=840)
        print(tag, "r =", r, res, f"{dt:.1f}s", flush=True)
        if res == "SAT":
            for F in flats:
                print("  dim", len(F).bit_length() - 1, sorted(format(x, f"0{n}b")[::-1] for x in F))
            break
        if res == "TIMEOUT":
            break
