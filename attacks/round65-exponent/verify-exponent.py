"""Independent rational check of the certified RM(2,7) partial-swap exponent."""
from collections import Counter
from fractions import Fraction
from math import comb


def alternating_rank_counts(dimension):
    # Border an alternating matrix by one vector and its transpose.
    # Vectors in its column space preserve the rank. Other vectors add two.
    counts = Counter({0: 1})
    for d in range(dimension):
        next_counts = Counter()
        for rank, count in counts.items():
            next_counts[rank] += count * 2**rank
            outside = 2**d - 2**rank
            if outside:
                next_counts[rank + 2] += count * outside
        counts = next_counts
    return counts


def rm_weights(dimension):
    length = 2**dimension
    weights = Counter()
    for rank, count in alternating_rank_counts(dimension).items():
        # There are two constants and 2**rank compatible linear terms.
        bias = 2 ** (dimension - rank // 2)
        for sign in (-1, 1):
            weights[(length + sign * bias) // 2] += count * 2**rank
        weights[length // 2] += count * 2 * (length - 2**rank)
    return weights


def weighted_average(weights, length, singles, q):
    # Average over all ways to select the coordinates with only one swap.
    coefficients = Counter()
    for w, count in weights.items():
        for overlap in range(max(0, singles + w - length), min(w, singles) + 1):
            choices = comb(w, overlap) * comb(length - w, singles - overlap)
            coefficients[2*w - overlap] += count * choices
    return sum(count * q**power for power, count in coefficients.items()) / comb(length, singles)


def verify():
    u, v = Fraction(1407, 2465), Fraction(2024, 2465)
    assert u*u + v*v == 1
    decay = 2*(1-v)/(u+v)
    assert decay == Fraction(882, 3431)
    q = Fraction(83679, 100000)
    assert q**decay.denominator > Fraction(1, 2**decay.numerator)

    weights = rm_weights(7)
    assert sum(weights.values()) == 2**29
    assert all(w % 8 == 0 for w in weights)
    average = weighted_average(weights, 128, 31, q)
    upper = Fraction(6877, 1000)
    assert average < upper and upper**500 < 2**1391
    information = 29 - Fraction(1391, 500)
    pairs = 2*128 - 31
    cost = 2*pairs + 128
    denominator = 1 + u - information / pairs
    assert 0 < v / denominator < 1
    bound = (1-u)*information/(cost*denominator)
    assert bound == Fraction(312059745, 23309949007)
    print(f"RM(2,7) counts by Hamming weight: {dict(sorted(weights.items()))}")
    print(f"Certified exponent {bound} = {float(bound):.12f}")


if __name__ == "__main__":
    verify()
