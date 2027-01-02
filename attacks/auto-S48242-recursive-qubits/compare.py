"""Hold the layout fixed and substitute the Appendix E rate of Tang et al."""

from fractions import Fraction as Q
from flint import arb as A, arb_series as S
import shuffles as proof


def rate(b, p):
    proof.b = b
    proof.pf = p
    proof.q = (-b * A(2).log()).exp()
    proof.c = 1 - ((p - b) * A(2).log()).exp()
    proof.curvature()


def run():
    print("29 row types and series of length three")
    x = Q(990015, 16000000)
    z = proof.rat(x)
    old = A(1339).log() / (28 * A(2).log())
    new = proof.pf
    b = proof.b
    for p, sign in ((new, -1), (old, 1)):
        rate(b, p)
        pars = proof.trial(float(x))
        val = proof.evaluate(S([z, 1]), pars)[0] / z
        print("p", p, "quadratic upper estimate divided by x", val)
        proof.require(sign * val > 0, "sign of the test value")
    rate(A(389843) / 10**6, old)
    print("0.389843 with 1339, intervals", proof.test(Q(1, 10**6), Q(99, 100)))


if __name__ == "__main__":
    run()
