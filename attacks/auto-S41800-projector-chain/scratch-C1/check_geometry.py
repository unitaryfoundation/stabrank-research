"""Referee C1: geometry of S47903 and the numerical inequalities of S47906.
Pure Python. Uses decimal at 50 digits for the two strict inequalities."""
import math, random
from decimal import Decimal as Dc, getcontext
getcontext().prec = 50

def corners(t, eta=1.0):
    y = math.sqrt(1 - t * t)
    return [(eta * t, eta * y), (-eta * t, eta * y), (-eta * t, -eta * y), (eta * t, -eta * y)]

random.seed(1)
worst = 0.0
for _ in range(20000):
    x, b, eta = (random.uniform(1e-3, 1 - 1e-3) for _ in range(3))
    c = x * b + math.sqrt(1 - x * x) * math.sqrt(1 - b * b)
    D = math.sqrt(1 - 2 * eta * c + eta * eta)
    for p, q in zip(corners(x), corners(b, eta)):
        worst = max(worst, abs(math.dist(p, q) - D))
    assert D <= 1 - eta * c + eta * eta / 2 + 1e-12
    assert 0 < c <= 1 + 1e-15
print("S47903: max |dist - sqrt(1-2 eta c+eta^2)| over 20000 samples:", worst)

def log2(z):
    return z.ln() / Dc(2).ln()

x, u, b = Dc("0.6"), Dc("0.84"), Dc("0.5")
yx, yu, yb = (1 - x * x).sqrt(), (1 - u * u).sqrt(), (1 - b * b).sqrt()
Wu = 2 * (u + yu)
lam = 4 * (1 - yu) / Wu
Lxu = 1 - x * u - yx * yu
Lxb = 1 - x * b - yx * yb
print("y_u =", yu, "\nW_u =", Wu, "\nlambda =", lam)
print("L_x(u) =", Lxu, "\nL_x(b) =", Lxb)
rate_code = 1 - log2(1 + Dc(2) ** (-lam))
print("1 - log2(1+2^-lambda) =", rate_code)
q1 = rate_code - 4 * Lxu / Wu
print("q1 = 1 - log2(1+2^-lambda) - 4 L_x(u)/W_u =", q1, " > 0.2036:", q1 > Dc("0.2036"))
q2 = ((1 - b) * Dc("0.2035") - 2 * Lxb) / (1 + b)
print("q2 = ((1-b) 0.2035 - 2 L_x(b))/(1+b) =", q2, " > 0.0582:", q2 > Dc("0.0582"))
print("lambda < 1:", lam < 1, "; 0.2035/2 =", Dc("0.2035") / 2)

# deficits at the target x = 0.6 after transport (per k, for large k)
g2 = Dc("0.0001") * Wu                    # R_0: H_{u,eta} <= eta[4k c_u - g2 k]
eta2 = g2 / 4                             # minimises -eta g2 + 2 eta^2
print("R_0: gamma =", g2, " eta =", eta2, " deficit/k =", eta2 * g2 - 2 * eta2 ** 2)
g1 = 2 * (1 + b) * (q2 - Dc("0.0582"))    # M: bracket <= -g1 k + O(log k)
eta1 = g1 / 4
print("M:   gamma =", g1, " eta =", eta1, " deficit/k =", eta1 * g1 - 2 * eta1 ** 2)

# swap value at eta S_u and triangle widths
A, B, A1, B1 = corners(0.84)
print("len A'->A:", math.dist(A1, A), " len A'->B:", math.dist(A1, B), " 2 y_u:", 2 * float(yu))
tb = corners(0.5)
print("triangle b=0.5 semiperimeter:", (math.dist(tb[0], tb[1]) + 2) / 2, " (1+b) =", 1.5)
print("W(S_x) for x=0.6:", (math.dist(*corners(0.6)[:2]) + math.dist(*corners(0.6)[1:3])), "= 2(x+y_x) = 2.8")

# random-code bound: expectation of 2^{-lam wt} over uniform image equals ((1+2^-lam)/2)^k
for k in (3, 6):
    lamf = float(lam)
    avg = sum(2 ** (-lamf * bin(v).count("1")) for v in range(2 ** k)) / 2 ** k
    print("k =", k, " mean 2^(-lam wt):", avg, " ((1+2^-lam)/2)^k:", ((1 + 2 ** -lamf) / 2) ** k)
