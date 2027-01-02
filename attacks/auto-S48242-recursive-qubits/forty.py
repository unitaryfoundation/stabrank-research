"""Rational verification of the 40-pair count, including the cubic term.
The largest matrix is 4 by 4. Run from this directory with Python 3.10+.
"""

from fractions import Fraction as F

from pairs import DOUBLE, T, check_pairs, log_bounds, require
from pressure import positive_def

# Adjacent entries give the two ports of an edge.
# fmt: off
EDGES=(
    140, 80, 43, 108, 42, 47, 31, 104, 115, 154, 157, 144, 124, 109, 120, 39,
    101, 10, 98, 141, 69, 28, 126, 3, 34, 73, 72, 67, 38, 79, 26, 105,
    16, 107, 22, 121, 152, 97, 77, 106, 91, 134, 93, 24, 53, 82, 131, 20,
    155, 30, 123, 44, 58, 99, 103, 18, 113, 156, 76, 159, 151, 50, 46, 11,
    132, 74, 75, 78, 2, 51, 61, 32, 84, 89, 102, 87, 112, 81, 117, 8,
    149, 40, 88, 83, 116, 71, 55, 142, 119, 122, 57, 68, 146, 85, 158, 86,
    35, 94, 62, 133, 23, 48, 63, 118, 139, 12, 147, 36, 27, 150, 60, 59,
    114, 96, 148, 129, 138, 137, 54, 52, 128, 19, 90, 64, 49, 110, 92, 145,
    153, 70, 125, 6, 130, 95, 0, 111, 135, 100, 14, 7, 66, 143, 65, 56,
    4, 127, 15, 136,
)
# Each row gives the four scalings times 10^8. Each zero is an absent port.
ALPHA=(
    162816345, 0, 143146509, 47910351,
    124862034, 0, 101870871, 38306297,
    312340436, 0, 269082080, 92935462,
    90303992, 0, 78611926, 34789412,
    307459126, 0, 259428913, 101943784,
    233502407, 0, 190159595, 78367362,
    277124834, 0, 222133428, 92437214,
    374297130, 0, 317055190, 129865748,
    362412087, 0, 308270439, 118133675,
    336405369, 0, 268256125, 110266339,
    211658480, 0, 160163263, 72123006,
    261851380, 0, 206602579, 81726791,
    143985655, 56517839, 149414762, 53850289,
    407599006, 282504754, 405080126, 284837093,
    326940986, 137984925, 346887112, 131748444,
    332612975, 90016218, 275995566, 124748700,
    290262526, 190174495, 386923293, 168855276,
    329928782, 93962617, 313515839, 112389089,
    345294773, 130719355, 246994403, 163456332,
    275848521, 114502740, 275015458, 121479301,
    344763188, 230156092, 414297987, 211799569,
    342171596, 124768764, 241569669, 158095779,
    383213302, 163171901, 289377031, 188723141,
    263714046, 69388815, 234575943, 88483199,
    296014095, 199376890, 374678655, 177461547,
    284906997, 105031572, 262875931, 112743216,
    242126928, 101757670, 274159107, 76402675,
    123685928, 54413148, 145216710, 38498888,
    368384386, 175228441, 296909603, 195488008,
    284633294, 75142755, 258430880, 94449273,
    207800200, 86001820, 237076967, 61170243,
    113242668, 42559710, 112716719, 30519001,
    197631958, 77688686, 219467569, 59090831,
    250367496, 163911775, 317133312, 144199817,
    64238556, 29041066, 68779601, 21929323,
    345022630, 232193474, 415670282, 215951991,
    292121332, 103556678, 308046271, 81924882,
    184770994, 50022259, 168759617, 72852155,
    321901130, 146646983, 322310119, 142328032,
    334367596, 136533156, 242134974, 157553139,
)
# Spectral norm bounds times 10^7 in pair order.
SPECTRAL=(
    10128712, 10123405, 10135940, 10117176, 10138394, 10137400, 10141678, 10141602,
    10143545, 10139733, 10132760, 10132128, 10192081, 10158698, 10196839, 10168994,
    10173079, 10167369, 10176741, 10190437, 10177273, 10180606, 10181716, 10176189,
    10172512, 10208940, 10161330, 10161029, 10179200, 10170769, 10163042, 10151716,
    10165093, 10175142, 10082813, 10170047, 10180340, 10162823, 10202627, 10177021,
)
# fmt: on
FACE_RATE = F(367514723, 10**9)


def cubic(M, d, rho):
    # ||M||_2 < rho and d*rho <= 1/2.
    require(rho > 1 and 0 <= d and d * rho <= F(1, 2), "quartic and cubic")
    positive_def(
        [
            [
                rho**2 * (i == j) - sum(u * v for u, v in zip(M[i], M[j]))
                for i in range(4)
            ]
            for j in range(4)
        ]
    )
    caps = []
    for i, row in enumerate(M):
        m = max(sum(t * t for t in row), sum(w[i] ** 2 for w in M))
        caps.append(m / (1 + m))
    require(max(caps) < F(1, 2), "port cap")
    # A majorizing vector is obtained by filling the largest caps first.
    rem = F(1)
    L = F(0)
    for cap in sorted(caps, reverse=True):
        t = min(cap, rem)
        rem -= t
        L += t * t
    require(rem == 0, "caps")
    g = (1 - L) * (F(1, 2) - d / 6) - rho**2 / 4
    h = (1 - L) * (1 - 2 * L) / 6 - rho * d / 16
    require(g > 0 and h >= 0, "higher terms")
    # Pick the tangency point on a rational grid. Only the subsequent
    # inequalities matter for the proof.
    u = round((rho - 1) / (2 * g + (1 + 2 * h / g) * (rho - 1)) * 10**6)
    u = F(u, 10**6)
    p = 10**9

    def enough(e):
        # h*s^3 >= 2u*h*s^2-u^2*h*s
        return e >= 0 and (
            rho - 1 + h * u * u <= e
            or (rho - 1 + h * u * u - e) ** 2
            <= 4 * e * (g + 2 * h * u + e * (1 - L) / 2)
        )

    low, high = 0, p
    while high - low > 1:
        mid = (low + high) // 2
        if enough(F(mid, p)):
            high = mid
        else:
            low = mid
    require(enough(F(high, p)), "bound")
    return 1 + F(high, p)


def check_forty():
    check_pairs()
    n, s = 40, 12
    e, tilts, spectral = EDGES, ALPHA, SPECTRAL
    active = [j for j in range(4 * n) if j % 4 != 1 or j // 4 >= s]
    require(n >= s >= 0 and s % 2 == 0, "omissions")
    require(
        sorted(e) == active and len(tilts) == 4 * n and len(spectral) == n, "template"
    )
    require(
        all(x >= 0 and (x > 0) == (j in active) for j, x in enumerate(tilts)), "tilts"
    )
    pi = {a: e[i ^ 1] for i, a in enumerate(e)}
    A = [F(x, 10**8) for x in tilts]
    W = F(1)
    for i in range(n):
        U = [A[j] for j in range(4 * i, 4 * i + 4)]
        V = [1 / A[pi[j]] if j in pi else F(0) for j in range(4 * i, 4 * i + 4)]
        M = [
            [F(t, 63) * U[j] * V[l] for l, t in enumerate(row)]
            for j, row in enumerate(T)
        ]
        d = max(
            F(t, 21) * U[j] * V[j ^ 1] * U[l + 2] * V[(l ^ 1) + 2]
            for j, row in enumerate(DOUBLE)
            for l, t in enumerate(row)
        )
        rho = F(spectral[i], 10**7)
        W *= cubic(M, d, rho)
    base = 21**n * 3 ** (s // 2)
    width = 12 * n + 2 * s
    require(189**n == 3 ** (len(e) // 2) * base, "base")
    require(base == 21**40 * 3**6 and width == 504, "width")
    lower = log_bounds(2)[0]
    upper = (log_bounds(base)[1] + log_bounds(F(10351909, 10**7))[1] / 2) / (
        width * lower
    )
    require(upper < FACE_RATE, "face exponent")
    require(W < F(10351909, 10**7), "square")
    print("40 pairs. Product of squares < 1.0351909, c_F < 0.367514723")
    return W


if __name__ == "__main__":
    check_forty()
