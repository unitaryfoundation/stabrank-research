"""Route 41 (round 29): varpi-adic digits (varpi = 1+i, digits {0,1}) of integers.

Checks Proposition 2.4 of attacks/round29-depth/41-mod3-target.md: for 0 <= m < 2^(k+1),
digit 2k of m equals [m >= 2^k] (binary digit k), so with N = 2^(k+1)-1 free unit-weight
inputs the digit-2k function of their sum is exactly majority on N bits.
Usage: uv run --with numpy python scripts/r29_41_digits.py KMAX
"""
import sys


def digits(re, im, count):
    """first `count` varpi-adic digits of the Gaussian integer re + i*im."""
    out = []
    for _ in range(count):
        d = (re + im) & 1          # z mod varpi: parity of re+im
        out.append(d)
        re -= d
        # divide by 1+i: (re + i im)/(1+i) = ((re+im) + i(im-re))/2
        re, im = (re + im) // 2, (im - re) // 2
    return out


if __name__ == "__main__":
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    for k in range(kmax + 1):
        bad = [m for m in range(1 << (k + 1))
               if digits(m, 0, 2 * k + 1)[2 * k] != ((m >> k) & 1)]
        # also: digit 2k depends only on m mod 2^(k+1)
        dep = all(digits(m, 0, 2 * k + 1)[2 * k] == digits(m % (1 << (k + 1)), 0, 2 * k + 1)[2 * k]
                  for m in range(1 << (k + 3)))
        print(f"k={k}: digit 2k == binary digit k on [0,2^(k+1)): {not bad} "
              f"(bad={bad[:5]}); depends only on m mod 2^(k+1): {dep}")
