"""First derivative enclosure of the profile bound by the chain rule.

This check uses one-variable balls, a different form of the row sums
and no Taylor series. The parameters and the layout are shared with restricted_masks.py.
"""

from fractions import Fraction as F
from math import comb

from flint import arb as A
from flint import ctx
from restricted_masks import M, R, curvature, rat, require, trial

ctx.prec = 145
a = A(36000) / 100000
d = 1 - a
q = A(2) ** (-A(387594) / 1000000)
c = 1 - q * A(2) ** (A(36751472300) / 10**11)


def derivative_box(x, params, der=True):
    L, V, W, U = params
    t = L * x * (1 - x)
    u = x + d * t
    v = x - a * t
    y = 1 - u
    z = 1 - v
    P = y * z + q * (V * u * z + W * y * v) + V * W * u * v
    B = z * z + 2 * q * W * z * v + W * W * v * v
    if der:
        left = a * ((y / u).log() + q.log() - 10 * V.log()) + (1 / q - 1) * 6600 / M
        left += 10 * a * ((q * V - 1) * z + W * (V - q) * v) / P
        right = d * ((z / v).log() - 10 * W.log())
        right += 10 * a * ((q * W - 1) * y + V * (W - q) * u) / P
        right += 10 * (d - a) * ((q * W - 1) * z + W * (W - q) * v) / B
    else:
        H = lambda w: -w * w.log() - (1 - w) * (1 - w).log()
        total = a * H(u) + d * H(v) + a * u * q.log() + 6600 * (1 / q - 1) * u / M
        total += (
            10 * a * (P.log() - u * V.log())
            + 5 * (d - a) * B.log()
            - 10 * d * v * W.log()
        )
    # The two longer Pauli rows use the entire population.
    common = 0
    for k, h in [(6, 7 * d - 4), (7, 4 - 6 * d)]:
        P0 = P1 = 0
        for j in range(k + 1):
            mass = comb(k, j) * (1 - x) ** (k - j) * (U * x) ** j * (q if j == 1 else 1)
            P0 += mass
            if der:
                P1 += mass * (j / x - (k - j) / (1 - x))
        if der:
            common += h * (P1 / P0 - k * U.log())
        else:
            total += h * (P0.log() - k * x * U.log())
    for k, j, h, n in R:
        r = {0: x, 1: v, -1: u}[h]
        base = k * r * (1 - r) ** (k - 1)
        if j:
            hit = comb(k, j) * r**j * (1 - r) ** (k - j)
            sub = 1 - c * ((1 - u) * base + u * hit)
            if der:
                left += n * c * (base - hit) / (M * sub)
                drow = (
                    -n
                    * c
                    * (
                        (1 - u) * base * (1 / r - (k - 1) / (1 - r))
                        + u * hit * (j / r - (k - j) / (1 - r))
                    )
                    / (M * sub)
                )
        else:
            sub = 1 - c * base
            if der:
                drow = -n * c * base * (1 / r - (k - 1) / (1 - r)) / (M * sub)
        if der:
            if h == -1:
                left += drow
            elif h == 1:
                right += drow
            else:
                common += drow
        else:
            total += n * sub.log() / M
    if not der:
        return total
    dt = d * left - a * right
    return left + right + common + L * (1 - 2 * x) * dt, dt


def split(low, high, depth=0):
    mid = (low + high) / 2
    r = rat((high - low) / 2)
    x = rat(mid)
    if r * 10 < x * (1 - x):
        pars = trial(float(mid))
        L, V, W, U = pars
        require(abs(L) < 1 and all(q < z < 1 / q for z in (V, W, U)), "row tilt")
        box = x + A(0, r.upper())
        value = derivative_box(x, pars, False)
        dx, dt = derivative_box(box, pars)
        if (
            value + r * abs(dx) + A(25) / 2 * box * (1 - box) * dt**2
            < -rat(high) / 10**7
        ):
            return 1
    require(depth < 48, "depth")
    return split(low, mid, depth + 1) + split(mid, high, depth + 1)


if __name__ == "__main__":
    print("Using", len(R), "rows with depth at most 48")
    curvature()
    print("verified intervals", split(F(1, 1000000), F(99, 100)))
