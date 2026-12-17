"""The 27-pair pattern. Rational calculations only. Largest matrix 8 by 8."""

from fractions import Fraction as F
from math import isqrt

from cycles import TURN
from pairs import T, check_pairs, log_bounds, require
from pressure import positive_def

FACE_RATE = F(36750482, 10**8)

# fmt: off
EDGES=(
   83, 46, 19, 38, 104, 89, 27, 14, 36, 3, 76, 95, 97, 64, 67, 102,
   15, 50, 0, 39, 98, 96, 60, 79, 51, 2, 93, 58, 4, 87, 48, 33,
   53, 10, 91, 56, 107, 54, 105, 22, 63, 40, 49, 16, 68, 101, 47, 30,
   32, 11, 88, 94, 78, 71, 106, 75, 74, 81, 45, 70, 23, 42, 100, 65,
   43, 34, 85, 86, 7, 84, 12, 41, 82, 99, 77, 62, 18, 35, 52, 31,
   66, 80, 6, 37, 103, 90, 26, 59, 44, 72, 20, 57, 24, 55, 69, 28,
   61, 8, 92, 73,
)
ALPHA=(
   104814219, 0, 92793540, 39118309, 74991750, 0, 67672334, 28933332,
   186045128, 0, 147032579, 61435873, 166587235, 0, 127570941, 54919185,
   127100877, 0, 111744096, 37895625, 210175615, 0, 170517812, 71698816,
   201074474, 0, 165103836, 61990971, 254979254, 0, 208071813, 87223289,
   112983397, 44779928, 116805042, 42590255, 72339379, 31582380, 86487628, 26711943,
   146668137, 38977073, 129349258, 57039103, 171168700, 116427175, 225407925, 96466319,
   114501442, 30736616, 99693025, 42439724, 159329786, 68356701, 183899767, 48529198,
   194021357, 53468533, 178181617, 69327218, 170367133, 45324512, 158621920, 59259259,
   239021948, 126109181, 196499234, 137526739, 226045324, 63064570, 188382735, 92018348,
   171469763, 114688577, 211643756, 101062303, 161838232, 76059584, 173363273, 67911094,
   199710026, 132516611, 239076109, 124078606, 54740578, 24458210, 57789827, 18665145,
   152671406, 104341720, 210428773, 79697621, 188111913, 88845019, 152220409, 102917393,
   231596701, 164794654, 232713082, 162975124, 227242751, 93208213, 213923578, 102777472,
   169863098, 78359151, 191143430, 73268424,
)
SPECTRAL=(
   10121148, 10123663, 10130526, 10123795, 10121174, 10132332, 10124388, 10128666,
   10235109, 10199599, 10219297, 10213619, 10204992, 10212771, 10215237, 10219693,
   10205647, 10215403, 10213047, 10243061, 10203882, 10196809, 10216959, 10216910,
   10174572, 10233611, 10237036,
)
# fmt: on
def grouped_counts():
    """The first digit is on the internal edge. Only the two tails survive."""

    def cell(l, r):
        return len(
            {
                a[1:] + b[1:]
                for a, _, _ in TURN[l]
                for b, _, _ in TURN[r]
                if (int(a[0]) - int(b[0])) % 3 == 1
            }
        )

    C = [[cell(l, r) for r in [(2, 1), (1, 2)]] for l in [(2, 1), (1, 2)]]
    require(C == [[4, 7], [7, 9]], "merged counts")
    for i in (0, 1):
        for j in (2, 3):
            require(
                189 * C[i][j - 2]
                <= T[i][i ^ 1] * T[j][j ^ 1] + T[i][j ^ 1] * T[j][i ^ 1],
                "two visits",
            )
    return C


def roundroot(q):
    return F(1 + isqrt(int(q * 10**10)), 10**5)


def certificate(M, d, rho, k, N=1000):
    require(1 < rho and 0 <= d < 1, "magnitudes")
    L = F(9, 25)
    # At a maximizing point the squared radius fractions are bounded by
    # these caps. Check the largest possible sum of their squares.
    caps = []
    for i, row in enumerate(M):
        m = max(sum(t * t for t in row), sum(w[i] ** 2 for w in M))
        caps.append(m / (1 + m))
    rem = F(1)
    f = F(0)
    for a in sorted(caps, reverse=True):
        z = min(a, rem)
        rem -= z
        f += z * z
    require(rem == 0 and f < L, "caps")
    A = [
        [
            F(0) if (i < 4) == (j < 4) else (M[i][j - 4] if i < 4 else M[j][i - 4])
            for j in range(8)
        ]
        for i in range(8)
    ]
    v = [int(sum(row) > 0) for row in A]
    require(sum(v) == 2 * k and k in (3, 4), "ports")
    # A rational trial vector obtained by power iteration with rounding
    for _ in range(84):
        w = [a + sum(t * u for t, u in zip(row, v)) for a, row in zip(v, A)]
        top = max(w)
        v = [round(t * 10**8 / top) for t in w]
    S = sum(u * u for u in v)
    lam = F(7, 10)
    positive_def(
        [
            [lam * (i == j) + (rho - lam) * v[i] * v[j] / S - A[i][j] for j in range(8)]
            for i in range(8)
        ]
    )
    var = sum(F(v[i] ** 2 + v[i + 4] ** 2, S) ** 2 for i in range(4)) - F(1, k)
    require(var >= 0, "angular variance")
    dy = roundroot(var)
    d = F(-(-d * 10**6 // 1), 10**6)
    require(d <= 1 and F(141422, 10**5) ** 2 >= 2, "rounding")
    require(
        (1 - L) * (F(1, 2) - d / 6) - rho**2 / 4 > 0
        and (1 - L) * (1 - 2 * L) / 6 - rho * d / 16 >= 0,
        "high angle",
    )
    e = F(0)
    # Subdivide sin(angle) into N intervals. K decreases, H increases.
    for j in range(N):
        K = rho - (rho - lam) * F(j, N) ** 2
        if K <= 1:
            break
        H = min(L, F(1, k) + (dy + F(141422, 10**5) * F(j + 1, N)) ** 2)
        g = (1 - H) * (F(1, 2) - d / 6) - K**2 / 4
        h = (1 - H) * (1 - 2 * H) / 6 - K * d / 16
        # h*s^3 >= h*(2u*s^2-u^2*s)
        u = F(round((K - 1) / (2 * g + (1 + 2 * h / g) * (K - 1)) * 10**6), 10**6)

        def ok(E, K=K, h=h, u=u, g=g, H=H):
            a = K - 1 + h * u * u - E
            return a <= 0 or a * a <= 4 * E * (g + 2 * h * u + E * (1 - H) / 2)

        if not ok(e):
            lo = int(e * 10**9)
            hi = 10**7
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if ok(F(mid, 10**9)):
                    hi = mid
                else:
                    lo = mid
            e = F(hi, 10**9)
            require(ok(e), "local bound")
    return 1 + e


def check_twenty_seven():
    n, s = 27, 8
    check_pairs()
    C = grouped_counts()
    require(len(SPECTRAL) == n and len(ALPHA) == 4 * n, "sizes")
    active = [j for j in range(4 * n) if j % 4 != 1 or j // 4 >= s]
    require(sorted(EDGES) == active, "matching")
    pi = {a: EDGES[i ^ 1] for i, a in enumerate(EDGES)}
    alpha = [F(a, 10**8) for a in ALPHA]
    require(all((a > 0 if i in pi else a == 0) for i, a in enumerate(alpha)), "scales")
    W = F(1)
    for i in range(n):
        X = alpha[4 * i : 4 * i + 4]
        Y = [1 / alpha[pi[t]] if t in pi else F(0) for t in range(4 * i, 4 * i + 4)]
        M = [
            [F(t, 63) * X[j] * Y[l] for l, t in enumerate(row)]
            for j, row in enumerate(T)
        ]
        d = max(
            F(t, 21) * X[j] * Y[j ^ 1] * X[l + 2] * Y[(l ^ 1) + 2]
            for j, row in enumerate(C)
            for l, t in enumerate(row)
        )
        rho = F(SPECTRAL[i], 10**7)
        z = certificate(M, d, rho, 3 if i < s else 4)
        W *= z
    top = F(1 + W * 10**7 // 1, 10**7)
    b = (log_bounds(21**n * 3 ** (s // 2))[1] + log_bounds(top)[1] / 2) / (
        (12 * n + 2 * s) * log_bounds(2)[0]
    )
    require(
        len(EDGES) == 100
        and 189**n == 3 ** (len(EDGES) // 2) * (21**n * 3 ** (s // 2)),
        "base",
    )
    require(top <= F(10270001, 10**7) and b < FACE_RATE, "exponent")
    print(
        "27 pairs, 50 edges. Product of squared bounds < 1.0270001, face exponent < 0.36750482"
    )


if __name__ == "__main__":
    check_twenty_seven()
