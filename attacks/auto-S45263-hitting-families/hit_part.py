"""Near-tilings from random subcube partitions: tiles = the c largest pieces, Z = the rest.

Partitions come from a random walk of splits (along a free coordinate) and merges (two pieces with
the same fixed set differing in one value), which reaches non-tree partitions. For each c the
script keeps the family with the largest subcube extent xi_sub (LP of hit_lp.py).
Usage: script <n> <cmax> <seed> <samples> <walk>. Run from the repository root.
"""
import sys
import numpy as np

n, CMAX, SEED, SAMPLES, WALK = (int(a) for a in sys.argv[1:6])
sys.argv = [sys.argv[0], str(n), "1", str(SEED), "1", "1"]
sys.path.insert(0, "attacks/auto-S45263-hitting-families")
import hit_lp as H  # noqa: E402

rng = np.random.default_rng(SEED)
FULL = (1 << n) - 1


def walk():
    P = {(0, 0)}
    for _ in range(WALK):
        L = list(P)
        m, v = L[rng.integers(len(L))]
        if rng.random() < 0.55:
            free = [j for j in range(n) if not m >> j & 1]
            if free:
                b = 1 << free[rng.integers(len(free))]
                P.remove((m, v))
                P |= {(m | b, v), (m | b, v | b)}
        else:
            fixed = [j for j in range(n) if m >> j & 1]
            if fixed:
                b = 1 << fixed[rng.integers(len(fixed))]
                if (m, v ^ b) in P:
                    P -= {(m, v), (m, v ^ b)}
                    P.add((m & ~b, v & ~b))
    return list(P)


def main():
    best = {}
    for s in range(SAMPLES):
        P = sorted(walk(), key=lambda t: bin(t[0]).count("1"))
        for c in range(1, min(CMAX, len(P) - 1) + 1):
            tiles = P[:c]
            z = H.zero_set(tiles)
            x, _ = H.xi_sub(z)
            if x is not None and x > best.get(c, (0,))[0]:
                best[c] = (x, int(z.sum()), len(P), H.fmt(tiles))
        if s % 200 == 0:
            print(f"sample {s}: " + " ".join(f"{c}:{best[c][0]:.2f}" for c in sorted(best)), flush=True)
    for c in sorted(best):
        x, zs, p, t = best[c]
        print(f"c={c}: xi_sub={x:.4f} |Z|={zs} pieces={p} tiles {t}", flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    main()
