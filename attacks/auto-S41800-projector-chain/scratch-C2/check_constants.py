"""Referee C2: recompute every numerical constant of S47906 with 40-digit decimals,
and check the four transport distances of S47903 on a grid. Pure Python."""
from decimal import Decimal as D, getcontext
import math, itertools

getcontext().prec = 40
LN2 = D(2).ln()


def log2(v):
    return v.ln() / LN2


def y(t):
    return (1 - t * t).sqrt()


x, u, b = D("0.6"), D("0.84"), D("0.5")
yx, yu, yb = y(x), y(u), y(b)
Wx, Wu = 2 * (x + yx), 2 * (u + yu)
lam = 4 * (1 - yu) / Wu
Lxu = 1 - x * u - yx * yu
Lxb = 1 - x * b - yx * yb
print("y_x      =", yx)
print("y_u      =", yu)
print("y_b      =", yb)
print("W_x      =", Wx)
print("W_u      =", Wu)
print("lambda   =", lam, " (<1:", lam < 1, ")")
print("L_x(u)   =", Lxu)
print("L_x(b)   =", Lxb)
two_mlam = (-(lam * LN2)).exp()
q1 = 1 - log2(1 + two_mlam) - 4 * Lxu / Wu
print("1-log2(1+2^-lam)            =", 1 - log2(1 + two_mlam))
print("4 L_x(u)/W_u                =", 4 * Lxu / Wu)
print("q1 = 1-log2(1+2^-lam)-4L/W  =", q1, " > 0.2036:", q1 > D("0.2036"))
print("q1 - 0.2035 - 0.0001        =", q1 - D("0.2035") - D("0.0001"))
q2 = ((1 - b) * D("0.2035") - 2 * Lxb) / (1 + b)
print("q2 = ((1-b)0.2035-2L_x(b))/(1+b) =", q2, " > 0.0582:", q2 > D("0.0582"))
print("q2 - 0.0582                 =", q2 - D("0.0582"))
print("0.2035/2 =", D("0.2035") / 2, "  0.10175*2 =", D("0.10175") * 2)
# code existence: need r < k (1 - log2(1+2^-lam)) for r = floor(0.2035 k)
print("rate cap for the code 1-log2(1+2^-lam) =", 1 - log2(1 + two_mlam), "> 0.2035")

# deficits after transport (S47903): H_x <= 4k - eta*g*k + 2k eta^2, best eta = g/4
g1 = D("0.0001") * Wu
print("gamma_1 = 0.0001 W_u =", g1, " eta_1 = g1/4 =", g1 / 4, " deficit/k =", g1 * g1 / 8)
g2 = 2 * (1 + b) * (q2 - D("0.0582"))
print("gamma_2 = 2(1+b)(q2-0.0582) =", g2, " eta_2 = g2/4 =", g2 / 4, " deficit/k =", g2 * g2 / 8)

# explicit threshold: M-term deficit with the constant terms kept.
# H_x(M) <= 4k - eta*[2(1-b)(r-1) - 2(1+b)(log2 J + log2 R) - 4k L_x(b)] + 2k eta^2
def m_deficit(k, eta):
    r = math.floor(0.2035 * k)
    J = 2 * k + 1
    br = 2 * 0.5 * (r - 1) - 2 * 1.5 * (math.log2(J) + 0.0582 * k) - 4 * k * float(Lxb)
    return eta * br - 2 * k * eta * eta


eta2 = float(g2 / 4)
for k in (10**3, 10**5, 10**6, 10**7, 10**8):
    print("k=%d  bracket-based deficit of M at eta_2: %.6g" % (k, m_deficit(k, eta2)),
          "  best over eta: %.6g" % max(m_deficit(k, eta2 * s / 10) for s in range(1, 21)))

# S47903: the four distances
worst = 0.0
for xx, bb, ee in itertools.product((0.1, 0.5, 0.6, 0.84, 0.99), (0.05, 0.5, 0.6, 0.84, 0.97), (0.001, 0.3, 0.6, 0.999)):
    yxx, ybb = math.sqrt(1 - xx * xx), math.sqrt(1 - bb * bb)
    c = xx * bb + yxx * ybb
    Sx = [(xx, yxx), (-xx, yxx), (-xx, -yxx), (xx, -yxx)]
    Sb = [(bb, ybb), (-bb, ybb), (-bb, -ybb), (bb, -ybb)]
    target = math.sqrt(1 - 2 * ee * c + ee * ee)
    for p, q in zip(Sx, Sb):
        d = math.hypot(p[0] - ee * q[0], p[1] - ee * q[1])
        worst = max(worst, abs(d - target))
        assert target <= 1 - ee * c + ee * ee / 2 + 1e-15
    pts = Sx + [(ee * q[0], ee * q[1]) for q in Sb]
    assert len(set(pts)) == 8
print("S47903: max |distance - sqrt(1-2 eta c+eta^2)| over grid =", worst, "; 8 distinct sites: ok")
