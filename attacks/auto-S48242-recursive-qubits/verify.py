"""First-derivative interval proof. Requires python-flint. See README.md.

A guess for the three tilts and the interpolation point is computed in binary64.
Those guesses are rounded and treated as arbitrary rational choices in the proof.
All tests that affect acceptance use integers, fractions or enclosing balls.
"""

from fractions import Fraction as F

from face import check_face
from flint import arb as Ball
from flint import ctx

ctx.prec = 128


def num(x):
    return Ball(x.numerator) / x.denominator


def require(ok):
    if not ok:
        raise RuntimeError("verification failed")


base = 10**7
rho = Ball(41035) / 100000
rest = 1 - rho
q = Ball(2) ** (-Ball(38987) / 100000)
discount = 1 - q * Ball(2) ** (Ball(37095992412) / 10**11)
pair = 10 * rho
twice = 5 - 10 * rho


def entropy(w):
    return -w * w.log() - (1 - w) * (1 - w).log()


# Arity, count per unit, one for a B-only row and zero for a uniform row.
ROWS = [
    (8, 4151023, 0),
    (19, 27996683, 0),
    (20, 10648433, 0),
    (50, 7098912, 0),
    (56, 6991167, 0),
    (121, 611159, 0),
    (135, 4507390, 0),
    (291, 637744, 0),
    (324, 1406838, 0),
    (699, 838451, 0),
    (780, 7883, 0),
    (1350, 58334, 0),
    (1507, 322029, 0),
    (2910, 109570, 0),
    (3248, 68094, 0),
    (5622, 33214, 0),
    (6274, 51616, 0),
    (10859, 20472, 0),
    (12118, 21673, 0),
    (20976, 20698, 0),
    (36308, 11413, 0),
    (62846, 6643, 0),
    (78269, 765, 0),
    (121398, 3487, 0),
    (135477, 861, 0),
    (261697, 1601, 0),
    (292048, 899, 0),
    (784066, 1366, 0),
    (1, 52034, 1),
    (7, 14319460, 1),
]


def trial(x):
    # floating-point guesses only
    import math

    f = math.log
    A0 = float(rho)
    D = 1 - A0
    ptr = 10 * A0
    rr = 5 - ptr
    Q0 = float(q)
    C = float(discount)
    l = -0.19 * x * (1 - x)
    J = K = 1 + 0.26 * (1 - 2 * x)
    U = 1 + 0.3 * (1 - 7 * x) * (1 - x) ** 5
    for _ in range(24):
        # Adjust V,W,U to match the desired means and take a damped step in t.
        u = x + D * l
        v = x - A0 * l
        P = (1 - u) * (1 - v) + Q0 * (J * u * (1 - v) + K * v * (1 - u)) + J * K * u * v
        B = (1 - v) ** 2 + 2 * Q0 * K * v * (1 - v) + K * K * v * v
        jj = (1 - v + Q0 * K * v) / (Q0 * (1 - v) + K * v)
        kk = (ptr * (1 - u + Q0 * J * u) / P + 2 * rr * (1 - v + Q0 * K * v) / B) / (
            ptr * (Q0 * (1 - u) + J * u) / P + 2 * rr * (Q0 * (1 - v) + K * v) / B
        )
        num = den = 0.0
        for s, h in [(6, 7 * D - 4), (7, 4 - 6 * D)]:
            l0 = 1 - x + U * x
            Z = l0**s - s * (1 - Q0) * U * x * (1 - x) ** (s - 1)
            num += (
                s
                * h
                * (l0 ** (s - 1) - (s - 1) * (1 - Q0) * U * x * (1 - x) ** (s - 2))
                / Z
            )
            den += s * h * (l0 ** (s - 1) - (1 - Q0) * (1 - x) ** (s - 1)) / Z
        J, K, U = jj, kk, num / den
        tt = (
            f(v * (1 - u) / ((1 - v) * u))
            + f(Q0)
            - 10 * f(J / K)
            + 66 / base / A0 * (1 / Q0 - 1)
        )
        for k, h, flag in ROWS:
            if flag:
                tt += (
                    h
                    / base
                    * C
                    * k
                    * (1 - v) ** (k - 2)
                    * (1 - k * v)
                    / (1 - C * k * v * (1 - v) ** (k - 1))
                    / D
                )
        l += 0.42 * tt / (D / (u * (1 - u)) + A0 / (v * (1 - v)))
    z = tuple(Ball(round(o * 10**10)) / 10**10 for o in (l / x / (1 - x), J, K, U))
    require(abs(z[0]) < 1 and all(q < h < 1 / q for h in z[1:]))
    return z


def compute(X, guesses, derivative=True):
    L, V, W, U = guesses
    z = L * X * (1 - X)
    A = X + (1 - rho) * z
    B = X - rho * z
    A0 = 1 - A
    B0 = 1 - B
    X0 = 1 - X

    # Bernstein form, including an oriented difference of adjacent coefficients
    def field(X, Y, Q):
        return 1 - X + Q * Y * X

    low = field(B, W, q)
    high = V * (q * B0 + W * B)
    P = A0 * low + A * high
    Q = B0 * low + B * W * (q * B0 + W * B)
    lo = 1 - X + U * X
    weights = [(6, 7 * (1 - rho) - 4), (7, 4 - 6 * (1 - rho))]
    if derivative:
        common = -4 * U.log()
        left = (
            rho * ((A0 / A).log() + q.log() - 10 * V.log())
            + 66 * (1 / q - 1) / base
            + pair * (high - low) / P
        )
        right = (
            rest * ((B0 / B).log() - 10 * W.log())
            + pair * (W * (q * A0 + V * A) - (A0 + q * V * A)) / P
            + twice * 2 * (W * (q * B0 + W * B) - low) / Q
        )
    else:
        total = (
            rho * entropy(A)
            + rest * entropy(B)
            + rho * A * q.log()
            + 66 * (1 / q - 1) * A / base
            + pair * P.log()
            + twice * Q.log()
            - 10 * (rho * A * V.log() + rest * B * W.log())
            - 4 * X * U.log()
        )
    for length, density in weights:
        R = lo**length - length * (1 - q) * U * X * X0 ** (length - 1)
        if derivative:
            common += (
                density
                * length
                * (
                    (U - 1) * lo ** (length - 1)
                    - (1 - q) * U * X0 ** (length - 2) * (1 - length * X)
                )
                / R
            )
        else:
            total += density * R.log()
    logy = X0.log()
    for k, n, h in ROWS:
        y, x = (B0, B) if h else (X0, X)
        p = y ** (k - 1) if h else ((k - 1) * logy).exp()
        J = 1 - discount * k * x * p
        if derivative:
            tran = n * discount * k * p * (k * x - 1) / (base * y * J)
            if h:
                right += tran
            else:
                common += tran
        else:
            total += n * J.log() / base
    if not derivative:
        return total
    dx = left + right + common
    dt = rest * left - rho * right
    return dx + L * (1 - 2 * X) * dt, dt


def run(l, r, dep=0):
    # Hold all four trial constants fixed on this interval.
    z = (l + r) / 2
    o = num(z)
    h = num((r - l) / 2)
    if h * 8 < o * (1 - o):
        uv = trial(float(z))
        require(abs(uv[0]) < 1 and all(q < c < 1 / q for c in uv[1:]))
        B = o + Ball(0, h.upper())
        val = compute(o, uv, False)
        dx, dt = compute(B, uv)
        bound = val + h * abs(dx) + B * (1 - B) * (dt**2) * 50 / 9
        if bound < -num(r) / 10**7:
            return 1
    require(dep < 43)
    return run(l, z, dep + 1) + run(z, r, dep + 1)


if __name__ == "__main__":
    print(
        "Largest objects are 30 density records and a recursion stack of depth at most 43."
    )
    check_face()
    require(Ball(1338942114) / 10**6 < Ball(2) ** (28 * Ball(37095992412) / 10**11))
    require(rho * rho * rest > Ball(9) / 100 and 0 < q < 1 and 0 < discount < 1)
    require(rest > rho > 0 and 7 * rest > 4 > 6 * rest)
    require(all(k >= 1 and n > 0 and h in (0, 1) for k, n, h in ROWS))
    require(
        all((v * base).denominator == 1 for v in [F(41035, 100000), F(58965, 100000)])
    )
    require(sum(n for k, n, h in ROWS) == 79999912)
    require(
        -2 * (1 - q * q) * pair * rho * rest
        + 2 * rho * rho * twice * (1 / q**2 - 1)
        + sum(
            2 * discount * k * (k - 1) * n * rho * rho / base / (1 - discount)
            for k, n, h in ROWS
            if h
        )
        < 0
    )
    require(
        entropy(Ball(1) / 100) + (rho - Ball(1) / 100 - Ball(66) / base) * q.log()
        < -Ball(4) / 100
    )
    print(
        "c_sym < 0.38987. Number of certified intervals", run(F(1, 1000000), F(99, 100))
    )
