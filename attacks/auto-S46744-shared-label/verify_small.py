"""Integer checks for configuration tensors up to three qubits.

Python 3.10 or later. Exterior powers use reduction modulo 2 only for
lower bounds on ranks of matrices with integral entries.
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import comb


def check(ok,label):
    if not ok:
        raise ArithmeticError(label)


def gf2(vectors):
    basis = {}
    for x in vectors:
        while x:
            i = x.bit_length()-1
            if i not in basis:
                basis[i] = x
                break
            x ^= basis[i]
    return len(basis)


def cliff(p,q,pivot):
    # On the exterior algebra with pq generators, the (i,j) block
    # wedges generator i*q+j. For Q=x_00^2, block 00 also contracts.
    h = 1 << (p*q)
    def columns():
        for j in range(q):
            for mask in range(h):
                v = 0
                for i in range(p):
                    bit = 1 << (i*q+j)
                    if (mask&bit)==0 or (pivot and bit==1):
                        v |= 1 << (i*h+(mask^bit))
                yield v
    return gf2(columns())


def hankel(p,q):
    # Project the A entries a_ij to e_(i+j).
    d = p+q-1
    def columns():
        for j in range(q):
            for mask in range(1<<d):
                if mask.bit_count()!=p-1:
                    continue
                v = 0
                for i in range(p):
                    bit = 1<<(i+j)
                    if not mask&bit:
                        v |= 1<<((i<<d)+(mask|bit))
                yield v
    return gf2(columns())


def grid():
    # The products of three two-vectors have at most 3^3 independent
    # pairwise coordinate products. For four letters this is tight.
    v = [tuple(x**a*y**b*z**c for a,b,c in product(range(2),repeat=3))
         for x,y,z in product(range(4),repeat=3)]
    rows = [[x*y for i,x in enumerate(r) for y in r[i:]] for r in v]
    # Reduce modulo a prime on which 0,1,2,3 are distinct.
    basis = {}
    for r in rows:
        r = [x%101 for x in r]
        while any(r):
            i = next(j for j,x in enumerate(r) if x)
            if i not in basis:
                basis[i] = [x*pow(r[i],-1,101)%101 for x in r]
                break
            r = [(x-r[i]*y)%101 for x,y in zip(r,basis[i])]
    check(len(basis)==27 and 36-27>comb(4,2),"quadrics")


FULL = [(1,8,Q(2)),(2,4,Q(15,4))]
PART = [(1,d,2-Q(2,2**d)) for d in range(1,8)]+[
        (2,2,Q(19,8)),(2,3,Q(93,32))]
SCORE = [0,251,597,991,1420,1876,2356,2857,3375]


def ceiling(x):
    return -(-x.numerator//x.denominator)


def bound(item):
    p,q,j = item
    return Q(p+q,2),j,Q(SCORE[p*q],1000)


def enumeration():
    for item in PART+FULL:
        p,q,j = item
        f,h,u = bound(item)
        check(u**4>=Q(27,8)**4*Q(p*q,8)**5,"rounding")
        price = (7*f+6*h)/13
        if p*q<8:
            check(price-u>=Q(1,5),"partial surplus")
        else:
            check(price==Q(87,26),"full price")
        for a,b in ((p,q),(q,p)):
            check(2*cliff(a,b,p*q==8)>=j*(1<<(p*q)),"Clifford rank")
    check(20*Q(87,26)>64 and 19*(Q(27,8)-Q(87,26))<Q(3,5),"range")
    bad=[]
    count=0
    for x in range(20):
        for y in range(20-x):
            for i in range(3):
                for rest in combinations_with_replacement(PART,i):
                    tail = list(map(bound,rest))
                    f = Q(9,2)*x+3*y+sum(z[0] for z in tail)
                    c = 2*x+Q(15,4)*y+sum(z[1] for z in tail)
                    u = Q(27,8)*(x+y)+sum(z[2] for z in tail)
                    k = ceiling(max(f,c))
                    count+=1
                    if k<=64 and k<u:
                        bad.append((x,y,rest,k))
    check(bad==[(4,13,(),57)],"unique exception")
    print("Count patterns and exception",count,bad)
    for a,b in product(range(5),range(14)):
        d,e = 4-a,13-b
        values = [a+8*d+2*b+4*e,8*a+d+4*b+2*e,
                  Q(5*a+10*d+10*b+20*e,4),Q(10*a+5*d+20*b+10*e,4)]
        check(max(values)>57,"orientation")
    check(4*2+14*Q(15,4)>60,"eighteen blocks")
    # Exact cost obstruction for the single matrix multiplication target.
    for p in range(1,8):
        check(((2**(p+1)-1)**32>2**(37*p))==(p<=6),"CONF threshold")


if __name__=="__main__":
    grid()
    for p,q in product(range(1,6),repeat=2):
        check(hankel(p,q)==q*comb(p+q-1,p-1),"Hankel rank")
    enumeration()
    print("PASS")
