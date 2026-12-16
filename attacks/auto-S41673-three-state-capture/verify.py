"""Finite checks for the capture arguments. Python 3.10+."""
from fractions import Fraction as Q
from itertools import combinations, product


def check(claim, message):
    if not claim:
        raise ArithmeticError(message)


def constants():
    # Use endpoints separately according to monotonicity.
    l, u = Q(141421356237, 10**11), Q(141421356238, 10**11)
    check(l*l < 2 < u*u, "sqrt(2)")
    a, b = 12-8*u, 12-8*l  # lower and upper theta
    f, h = (2+l)/4, (2+u)/4
    s, t = l/4, u/4  # lower and upper sigma
    check(b/l < Q(1, 2), "two non-top branches")
    check(((1+(u-1)**2)/2)**2 < Q(1, 2), "two non-top letters")
    check(a > Q(1, 2) and b < Q(687, 1000), "second fidelity")
    check(3*s > 1 and s/32 > Q(1, 128), "Gram determinant")
    check(h**-3 + Q(27, 20) > Q(2958, 1000), "factor lower endpoint")
    check(f**-3 + Q(27, 20) < Q(2959, 1000), "factor upper endpoint")
    check(f**-6 < Q(259, 100), "small code")
    check(f**-2 + (1+u/8)/(1-u/8) < Q(281, 100), "m <= 2")
    check(b < (Q(9, 8)-Q(1, 4))**2, "non-top third")
    check((Q(9, 8)**2)/(1-Q(1, 16)) == Q(27, 20), "m = 3")
    check((2*b+Q(1, 2))/(1-t) < Q(29, 10), "no top, low")
    check(3*b*(Q(3, 2)-s)/(Q(3, 2)*(1-t)) < Q(244, 100), "no top, high")
    check(Q(9, 10) <= 4*a/3, "one top, low")
    check((1+8*b/3)/4 <= 2*a-Q(1, 2), "one top, high")
    check(1+8*b/3 < Q(284, 100), "one top")
    check(Q(3, 4)-b > Q(6, 100), "two top, high")
    check(Q(13, 4*256)+Q(1, 32) == Q(45, 1024) > Q(43, 1000), "two top, equal")
    check(Q(3, 4)-2*Q(3, 32)-Q(1, 4)-u/8 > Q(13, 100), "two top, unequal")
    check(f**-8 < 4 and h**-9 > 4, "cutoff")
    check(b < Q(3,4), "non-top case g <= 1/4")
    check(1-u/2+2*(1-b) > Q(91,100), "intersection slack")
    for d,g,k in [(1,u/2,30),(2,Q(1,2),56),(3,u/4,83)]:
        check((f**-d-1)*(1+g)<Q(k,100),"pair criterion for d="+str(d))
    print("All rational comparisons passed")


def phase_cases():
    # The sign of the real part in (3) is bilinear in t^k and t^l.
    # Check the four corners of the slightly larger square [0,5/12]^2
    # using Gaussian integers. 5/12 > sqrt(2)-1.
    check(17**2 > 2*12**2, "enclosing interval")
    pairs = list(product((0, 1), repeat=2))
    domains = [[(0, 0)]] + [[(0, 0), p] for p in pairs[1:]] + [pairs]
    n = 0
    for domain, a, b, sign in product(domains, (1, 1j, -1j), (1, 1j, -1j), (1, -1)):
        L = sum(a.conjugate()**j*b**k*sign**(j*k) for j, k in domain)
        for x, y in product((0, 5), repeat=2):
            w = L*(12+a*x)*(12+b.conjugate()*y)
            check(w.real >= 0, "high pair alignment")
            n += 1
    print("Phase corners checked", n)


def quadratic_averages():
    n = 0
    for d in range(1, 5):
        edges = list(combinations(range(d), 2))
        for linear in product(range(4), repeat=d):
            for q in product(range(2), repeat=len(edges)):
                total = 0
                for x in product(range(2), repeat=d):
                    exponent = sum(i*j for i, j in zip(x, linear))
                    exponent += 2*sum(a*x[i]*x[j] for a, (i, j) in zip(q, edges))
                    total += (1, 1j, -1, -1j)[exponent % 4]
                r, s = int(total.real), int(total.imag)
                check(abs(s) <= 2**(d-1), "imaginary part")
                check(r >= 0 or r*r+s*s <= 4**(d-1), "negative half-plane")
                if d == 1:
                    check(2*r >= r*r+s*s, "support intersection dimension one")
                n += 1
    print("Quadratic averages through dimension four", n)


def check_two_top():
    # The difference after clearing denominators has degree <= 3 in
    # each of c,A,B,p,R after multiplying by 1+c. Interpolation on a rational grid checks it identically.
    for c, A, B, p, R in product((Q(0), Q(1, 16), Q(1, 8), Q(1, 4)), repeat=5):
        D = 1-c*c-A+c*B
        w = 2/(1+c)+(p-2*R/(1+c)+(A+B)/(1+c)**2)*(1-c*c)/D
        rhs = 1-p+(3+p)*c*c-2*A+2*(1-c)*R
        check((3-w)*D-rhs == (1-3*c)*(2*c-B), "equation (8)")
    print("Two-top identity checked by rational interpolation")



def log_bounds(x):
    # ln x = 2 atanh((x-1)/(x+1)), round outwards to keep fractions small.
    u = (x - 1)/(x + 1)
    check(abs(u) <= Q(7, 10), "log series domain")
    u2, term, total = u*u, u, Q(0)
    for j in range(60):
        total += 2*term/(2*j+1)
        term *= u2
    tail = 2*abs(term)/(121*(1-u2))
    scale = 10**23
    return Q((total-tail)*scale//1, scale), Q((total+tail)*scale//1+1, scale)


def power_bounds(x, a):
    lo, hi = log_bounds(x)
    check(a > 0 and max(abs(a*lo), abs(a*hi)) <= 2, "exp domain")
    def exp_bound(t, sign):
        term, total = Q(1), Q(1)
        for i in range(1, 40):
            term *= t/i
            total += term
        # omitted terms from number 40, ratio <= 2/41
        y = total + sign * abs(term*t/40)*2
        return Q(y*10**22//1 + (sign == 1), 10**22)
    return exp_bound(a*lo, -1), exp_bound(a*hi, 1)


def block_bounds():
    c = Q(70710678118654752440, 10**20)
    u = c+Q(1, 10**20)
    check(c*c < Q(1, 2) < u*u, "c")
    F, H = (1+c)/2, (1+u)/2
    log2 = lambda x: log_bounds(x)[1]/log_bounds(Q(2))[0]
    rate = -log_bounds(H)[1]/log_bounds(Q(2))[1]
    low = (c/2, 1-u, 2*c-1)
    for m, lim in zip(low, (783, 882, 724)):
        check(-log_bounds(2*m*(1-m))[0] < Q(lim, 1000), "uniform alpha")
    for d, alpha, r in [(1,"1.286","0.0888206"), (2,"2.04915","0.0557418"),
                        (4,"3.61003","0.0316405"), (8,"6.738","0.0169521"),
                        (16,"13","0.0087864")]:
        a = Q(alpha)
        beta = 2/(2*a+1)
        def fmax(x):
            s = power_bounds(x, beta)[0]+power_bounds(1-x, beta)[0]
            return 2-power_bounds(s, 1/(a*beta))[0]
        b, x, y = map(fmax, low)
        check((d+1)*b < 1 and x+d*y < 1, "(13)")
        check(rate/(2*a) > Q(r), "block rate")
        print("D", d, "alpha", alpha, "both endpoints below", float(max((d+1)*b,x+d*y))+1e-12)

    p, P = Q("0.6603018384"), Q("0.6603018385")
    b0 = lambda x: 1/(8*(1-x*x))
    check(power_bounds(b0(F),p)[0]+power_bounds(F,p)[0] > Q(3,2), "p lower")
    check(power_bounds(b0(H),P)[1]+power_bounds(H,P)[1] < Q(3,2), "p upper")
    check(1-P > (1-c)/(3+c)*(1+P), "signs of odd coefficients")
    check(1/F < 2*c, "imaginary component")
    check(rate*p > Q("0.1508437738"), "product rate")
    check(rate*p-log2(Q(6,5))/2 > Q("0.01932657"), "matching rate")
    ghz = lambda m: 2-Q(4,5)**(m-1)
    check(ghz(3)**7 > 8, "GHZ tail")
    for m in (1,2,4,5,6):
        check(ghz(m)**3 < ghz(3)**m, "GHZ finite")
    check(rate*p-log2(ghz(3))/3 > Q("0.00297489"), "GHZ rate")
    print("Product, matching and GHZ inequalities passed")


def seventh():
    c = Q(70710678118654752440, 10**20)
    u = c+Q(1,10**20)
    check(c*c < Q(1,2) < u*u,"seventh projection c")
    F,G = (1+c)/2,(1+u)/2
    p,P = Q("0.6842295239271"),Q("0.6842295239272")
    def root(y,j,k):
        return sum(power_bounds(x,j)[k] for x in (4*y*y/3,Q(1,2),y))
    check(root(F,p,0)>Q(5,2)>root(G,P,1),"root in (19)")
    check(1-P>(1-c)/(3+c)*(1+P),"coefficient condition")
    def bb(x):
        t = 2*u-1
        return x/(2*t-t*t*x)
    end = sum(power_bounds(bb(j*c/4),P)[0] for j in (1,3))
    end += 2*power_bounds((1+3*F)/4,P)[0]
    check(end>Q("3.001"),"far endpoint")
    d,D = (1-G)/G,(1-F)/F
    a,b = 2*p/(1+p),2*P/(1+P)
    h = (power_bounds(Q(1,2),b)[0]+power_bounds(Q(3,2),a)[0])/2
    check(4*(1-h)<Q(".082"),"eta")
    check(4*(power_bounds(1+d/4,p)[0]-1)>Q(".115"),"chord")
    A,B = power_bounds(4*G*G/3,p)[1],power_bounds(Q(1,2),p)[1]
    excess = Q(".115")*power_bounds(F,P)[0]-(1+P)*Q(".082")*(A*D*D+B)
    check(excess>Q(".013"),"near-center coefficient")
    rate = -p*log_bounds(G)[1]/log_bounds(Q(2))[1]
    check(rate>Q("0.15630997461"),"new product")
    for m,r in [(2,"0.02479277170"),(3,"0.00844109079")]:
        penalty = log_bounds(2-Q(4,5)**(m-1))[1]/(m*log_bounds(Q(2))[0])
        check(rate-penalty>Q(r),"new restricted rate")
    print("Extra projection verified, product rate above",float(rate)-1.e-13)


if __name__ == "__main__":
    constants()
    phase_cases()
    quadratic_averages()
    check_two_top()
    block_bounds()
    seventh()
    print("PASS")
