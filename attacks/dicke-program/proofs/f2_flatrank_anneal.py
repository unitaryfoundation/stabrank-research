"""Simulated annealing for F_2 flat decompositions: find r flats whose XOR is the target.
usage: python anneal.py <name> <args...> <r> <seconds> [seed]"""
import sys, time, random
from f2_flatrank_targets import target

def flat_points(n, rows, bvec):
    """points x with rows[k].x = bvec[k] for all k; rows as bitmasks."""
    pts = []
    for x in range(1 << n):
        ok = True
        for row, bb in zip(rows, bvec):
            if bin(row & x).count("1") & 1 != bb: ok = False; break
        if ok: pts.append(x)
    return pts

def mask_of(pts):
    m = 0
    for x in pts: m |= 1 << x
    return m

def random_flat(n, rng, cmax=None):
    c = rng.randint(0, n if cmax is None else cmax)
    rows = [rng.randrange(1, 1 << n) for _ in range(c)]
    bvec = [rng.randrange(2) for _ in range(c)]
    pts = flat_points(n, rows, bvec)
    if not pts: return random_flat(n, rng, cmax)
    return (tuple(rows), tuple(bvec), mask_of(pts))

def mutate(n, flat, rng):
    rows, bvec, _ = flat
    rows, bvec = list(rows), list(bvec)
    op = rng.random()
    if op < 0.3 and rows:          # change one row
        k = rng.randrange(len(rows)); rows[k] = rng.randrange(1, 1 << n)
    elif op < 0.5 and rows:        # flip a b
        k = rng.randrange(len(rows)); bvec[k] ^= 1
    elif op < 0.7 and len(rows) < n:   # add an equation
        rows.append(rng.randrange(1, 1 << n)); bvec.append(rng.randrange(2))
    elif op < 0.9 and rows:        # remove an equation
        k = rng.randrange(len(rows)); rows.pop(k); bvec.pop(k)
    else:                          # xor a row into another
        if len(rows) >= 2:
            k, l = rng.sample(range(len(rows)), 2); rows[k] ^= rows[l]; bvec[k] ^= bvec[l]
        elif rows:
            rows[0] ^= 1 << rng.randrange(n)
    pts = flat_points(n, rows, bvec)
    if not pts: return None
    return (tuple(rows), tuple(bvec), mask_of(pts))

def run(n, tgt, r, seconds, seed):
    rng = random.Random(seed)
    T = mask_of([x for x in range(1 << n) if tgt[x]])
    flats = [random_flat(n, rng) for _ in range(r)]
    def cost(fl):
        acc = T
        for f in fl: acc ^= f[2]
        return bin(acc).count("1")
    cur = cost(flats); best = cur
    t0 = time.time(); temp = 2.0; it = 0
    while time.time() - t0 < seconds and cur > 0:
        it += 1
        j = rng.randrange(r)
        newf = mutate(n, flats[j], rng) if rng.random() < 0.85 else random_flat(n, rng)
        if newf is None: continue
        old = flats[j]; flats[j] = newf
        c = cost(flats)
        if c <= cur or rng.random() < pow(2.718, -(c - cur) / temp):
            cur = c
            if c < best: best = c
        else:
            flats[j] = old
        if it % 2000 == 0:
            temp = max(0.3, temp * 0.98)
    return cur, flats, it

if __name__ == "__main__":
    name = sys.argv[1]; nums = list(map(int, sys.argv[2:]))
    seed = nums.pop() if len(nums) >= 4 and name != "mod" else 1
    r, seconds = nums[-2], nums[-1]
    n, tgt = target(name, nums[:-2])
    t0 = time.time()
    for s in range(seed, seed + 1000):
        if time.time() - t0 > seconds: break
        cur, flats, it = run(n, tgt, r, min(60, seconds - (time.time() - t0)), s)
        if cur == 0:
            print(name, nums[:-2], "r =", r, "FOUND seed", s, f"{time.time()-t0:.0f}s", flush=True)
            for rows, bvec, m in flats:
                pts = [x for x in range(1 << n) if (m >> x) & 1]
                print("  dim", len(pts).bit_length() - 1, sorted(format(x, f"0{n}b")[::-1] for x in pts))
            sys.exit(0)
    print(name, nums[:-2], "r =", r, "not found", f"{time.time()-t0:.0f}s", flush=True)
