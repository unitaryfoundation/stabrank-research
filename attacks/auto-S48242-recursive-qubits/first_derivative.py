"""First derivative enclosure of the profile bound by the chain rule.

This check uses one-variable balls, a different form of the row sums
and no Taylor series. The parameters and the layout are shared with verify.py.
"""

from fractions import Fraction as F
from math import comb

from flint import arb as A
from flint import ctx
from shuffles import M, R, curvature, rat, require, trial

ctx.prec = 145
a = A(41054) / 100000
d = 1 - a
q = A(2) ** (-A(38984) / 100000)
c = 1 - q * A(2) ** (A(37095992412) / 10**11)


def derivative_box(x, params, der=True):
    (L, V, W, T, U), odds = params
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
    # A fraction r of each pool comes from A and the rest from B.
    # Evaluate the row sum as a binomial sum with the weight-one term discounted.
    for k, h, r, mult in [
        (6, d / 6, A(0), T),
        (6, 7 * d - 4 - d / 6, 4 * a / (4 * a + 3 * d), U),
        (7, 4 - 6 * d, 4 * a / (4 * a + 3 * d), U),
    ]:
        w = r * u + (1 - r) * v
        S0 = S1 = 0
        for j in range(k + 1):
            mass = (
                comb(k, j) * (1 - w) ** (k - j) * (mult * w) ** j * (q if j == 1 else 1)
            )
            S0 += mass
            if der:
                S1 += mass * (j / w - (k - j) / (1 - w))
        if der:
            dw = h * (S1 / S0 - k * mult.log())
            left += r * dw
            right += (1 - r) * dw
        else:
            total += h * (S0.log() - k * w * mult.log())
    common = 0
    for (k, n, j), theta in zip(R, odds, strict=True):
        w, units = (x, 10**9) if not j else (u, 410540000) if j < 0 else (v, 589460000)
        slots = -((-n * k) // units) * units
        norm = 1 - w + theta * w
        missing = (1 - w) / norm
        # One minus the probability of a discounted hit.
        sub = c * k * w * theta / norm * ((k - 1) * missing.log()).exp()
        if der:
            dl = 1 / w - (k - 1) / (1 - w) - k * (theta - 1) / norm
            g = (
                slots * ((theta - 1) / norm - theta.log()) - n * sub * dl / (1 - sub)
            ) / M
            if j == 0:
                common += g
            elif j < 0:
                left += g
            else:
                right += g
        else:
            total += (
                slots * norm.log() - slots * w * theta.log() + n * (1 - sub).log()
            ) / M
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
        (L, V, W, T, U), theta = pars
        require(abs(L) < 1 and all(q < z < 1 / q for z in (V, W, T, U)), "row tilt")
        require(all(A(98) / 100 < z < A(102) / 100 for z in theta), "face tilt")
        box = x + A(0, r.upper())
        value = derivative_box(x, pars, False)
        dx, dt = derivative_box(box, pars)
        if value + r * abs(dx) + 10 * box * (1 - box) * dt**2 < -rat(high) / 10**7:
            return 1
    require(depth < 48, "depth")
    return split(low, mid, depth + 1) + split(mid, high, depth + 1)


if __name__ == "__main__":
    print("Using 29 rows with depth at most 48")
    curvature()
    print("verified intervals", split(F(1, 1000000), F(99, 100)))
