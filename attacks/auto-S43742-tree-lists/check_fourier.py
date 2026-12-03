"""Checks for Section 7 of the README (Fourier argument for hitting families).

For random families of pairwise disjoint subcubes of F_2^n (not tree families in
general) and for the Paley tiling on 7 bits, with Z the uncovered set:

1. Frame inequality: sum_i 2^{w_i} P_i >= 2^n |Z|, P_i = #{(a,b) in Z^2 : a = b on R_i}.
2. Density lemma: sum_i delta_i >= 1, delta_i = largest density of Z in a subcube
   that fixes exactly the coordinates R_i.
3. Theorem D: F_prod(v_Z) >= 1 / (64 c^4); the least value of F_prod * c is printed.
4. Proposition E: 1_Z = sum over the intersection lattice of mu_R P_R 1_Z, and the
   resulting bound on the extent.
5. Proposition G: prod_j (1 - K / lambda_j) 1_Z = 0, K the average of the P_{R_i},
   lambda_j the distinct values of m(S) / c.
Pure Python, exact integers. Run through scripts/run_capped.py.
"""
import random
from fractions import Fraction


def random_family(n, rng, tries):
    """Greedy random packing: list of (fixed mask R, values a) of disjoint subcubes."""
    fam = []
    for _ in range(tries):
        w = rng.randint(1, n)
        R = sum(1 << j for j in rng.sample(range(n), w))
        a = rng.getrandbits(n) & R
        # two subcubes are disjoint iff they disagree on a commonly fixed coordinate
        if all((a ^ b) & R & S for S, b in fam):
            fam.append((R, a))
    return fam


def paley_family():
    fam = []
    for j in range(7):
        out = [(j + r) % 7 for r in (1, 2, 4)]
        inn = [(j - r) % 7 for r in (1, 2, 4)]
        fam.append(((1 << j) | sum(1 << l for l in out), 1 << j))
        fam.append(((1 << j) | sum(1 << l for l in inn), sum(1 << l for l in inn)))
    return fam


def zeros(n, fam):
    return [y for y in range(1 << n) if all((y ^ a) & R for R, a in fam)]


def fibre_counts(Z, R):
    cnt = {}
    for z in Z:
        cnt[z & R] = cnt.get(z & R, 0) + 1
    return cnt


def best_product_score(n, Z):
    """max over subcubes A of |A cap Z|^2 / |A|, as a Fraction (divide by |Z| for F_prod)."""
    best = Fraction(0)
    for R in range(1 << n):
        size = 1 << (n - bin(R).count("1"))
        m = max(fibre_counts(Z, R).values())
        best = max(best, Fraction(m * m, size))
    return best


def lattice(fam):
    sets = {R for R, _ in fam}
    grew = True
    while grew:
        grew = False
        for R in list(sets):
            for S in list(sets):
                if R & S not in sets:
                    sets.add(R & S)
                    grew = True
    return sets


def moebius(sets):
    """mu with sum over R in the lattice, R >= L, of mu_R = 1 for every L."""
    mu = {}
    for L in sorted(sets, key=lambda s: -bin(s).count("1")):
        mu[L] = 1 - sum(m for R, m in mu.items() if R != L and R & L == L)
    return mu


def multiplicities(fam):
    """Distinct values of m(S) = #{i : R_i contains S}, S in the down-closure."""
    seen, vals = set(), set()
    for R, _ in fam:
        S = R
        while True:
            if S not in seen:
                seen.add(S)
                vals.add(sum(1 for T, _ in fam if T & S == S))
            if S == 0:
                break
            S = (S - 1) & R
    return sorted(vals)


def apply_K(n, fam, g):
    """K g = average over the tiles of the conditional expectation onto R_i."""
    out = [Fraction(0)] * (1 << n)
    for R, _ in fam:
        tot = {}
        for y in range(1 << n):
            tot[y & R] = tot.get(y & R, 0) + g[y]
        size = 1 << (n - bin(R).count("1"))
        for y in range(1 << n):
            out[y] += tot[y & R] / size
    return [x / len(fam) for x in out]


def check_calculus(n, fam):
    """Proposition G: prod_j (1 - K / lambda_j) 1_Z = 0 over the distinct multiplicities."""
    Z = set(zeros(n, fam))
    g = [Fraction(1 if y in Z else 0) for y in range(1 << n)]
    ms = multiplicities(fam)
    for m in ms:
        Kg = apply_K(n, fam, g)
        g = [a - b * len(fam) / m for a, b in zip(g, Kg)]
    assert all(x == 0 for x in g), "operator identity fails"
    return len(ms)


def check_family(n, fam, check_identity):
    Z = zeros(n, fam)
    if not Z or not fam:
        return None
    c, nz = len(fam), len(Z)
    frame = 0
    dens = Fraction(0)
    for R, _ in fam:
        w = bin(R).count("1")
        cnt = fibre_counts(Z, R)
        frame += (1 << w) * sum(v * v for v in cnt.values())
        dens += Fraction(max(cnt.values()), 1 << (n - w))
    assert frame >= (1 << n) * nz, "frame inequality fails"
    assert dens >= 1, "density lemma fails"
    fprod = best_product_score(n, Z) / nz
    assert fprod * 64 * c ** 4 >= 1, "Theorem D fails"
    mu = moebius(lattice(fam))
    if check_identity:
        zset = set(Z)
        for y in range(1 << n):
            val = Fraction(0)
            for R, m in mu.items():
                if m:
                    cnt = fibre_counts(Z, R)
                    val += Fraction(m * cnt.get(y & R, 0), 1 << (n - bin(R).count("1")))
            assert val == (1 if y in zset else 0), "Moebius identity fails"
    # sqrt(xi) <= sum |mu_R| sqrt(|Z| / |A_R|)
    root = sum(abs(m) * (nz / (1 << (n - bin(R).count("1")))) ** 0.5 for R, m in mu.items())
    return c, nz, fprod, dens, len(mu), root * root


def main():
    rng = random.Random(7)
    r = check_family(7, paley_family(), True)
    print(f"Paley: c={r[0]} |Z|={r[1]} F_prod={r[2]} sum delta={r[3]}",
          f"lattice={r[4]} extent bound={r[5]:.1f}",
          f"distinct multiplicities={check_calculus(7, paley_family())}")
    worst_fc, worst_dens, worst_ext, count, most_s = 10.0, 10.0, 0.0, 0, 0
    for trial in range(600):
        n = rng.randint(3, 8)
        fam = random_family(n, rng, rng.choice([5, 20, 80, 400]))
        r = check_family(n, fam, trial < 150)
        if r is None:
            continue
        if trial < 150 and n <= 6:
            most_s = max(most_s, check_calculus(n, fam))
        count += 1
        c, nz, fprod, dens, _, ext = r
        worst_fc = min(worst_fc, float(fprod * c))
        worst_dens = min(worst_dens, float(dens))
        worst_ext = max(worst_ext, ext / c ** 2)
    print(f"{count} random families: least F_prod * c = {worst_fc:.3f},",
          f"least sum of delta_i = {worst_dens:.3f},",
          f"largest Moebius extent bound / c^2 = {worst_ext:.3f},",
          f"operator identity checked, up to {most_s} distinct multiplicities")


if __name__ == "__main__":
    main()
