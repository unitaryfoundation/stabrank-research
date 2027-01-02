"""Exact identities for an expansion over directed cycle packings.
Python 3.10+ standard library. Each scalar is u+v*z where z*z=z-1.
"""
from itertools import product
from math import prod
from fractions import Fraction

Z=(0,1)
ONE=(1,0)
ZERO=(0,0)
POWER=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
LETTERS=((1,0),(0,1),(-1,-1))
# The first three (respectively two) digits are the ordered ports.
RAW=[
    ("000000",-1,-1),
    ("000011",0,1),
    ("110000",1,1),
    ("110022",-1,0),
    ("120101",0,1),
    ("210110",0,1),
    ("020220",-1,0),
    ("200202",-1,0),
    ("121010",0,1),
    ("211001",0,1),
    ("001100",0,1),
    ("011111",-1,2),
    ("121111",1,-2),
    ("221122",1,-1),
    ("011212",1,-1),
    ("101221",1,-1),
    ("022002",-1,0),
    ("202020",-1,0),
    ("012121",1,-1),
    ("102112",1,-1),
    ("022222",2,-1),
    ("102222",-2,1),
    ("112200",-1,0),
    ("222211",1,-1),
]
# Keys are (outgoing port, incoming port). In every four-digit word the
# first digit is the unused port at degree 3. At degree 2 all four are physical.
TURN={
    (0,1): [("0000",-3,0),("1111",0,3),("2222",3,-3)],
    (0,2): [("0021",0,-3),("0102",0,-3),("1021",-3,3),("1210",-3,3),("2102",3,0),("2210",3,0)],
    (1,0): [("0000",-3,0),("1111",-3,0),("2222",-3,0)],
    (1,2): [("0012",0,-3),("0120",0,-3),("1012",-3,3),("1201",-3,3),("2120",3,0),("2201",3,0)],
    (2,0): [("0020",0,3),("0202",-3,0),("1001",-3,0),("1110",0,3),("2122",0,3),("2211",-3,0)],
    (2,1): [("0012",0,-3),("0201",-3,0),("1012",3,0),("1120",0,3)],
}

def require(ok,description):
    if not ok:
        raise ArithmeticError(description)

def add(x,y):
    return (x[0]+y[0],x[1]+y[1])

def scale(x,n):
    return x[0]*n,x[1]*n

def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d, a*d+b*c+b*d

def omega(k):
    return POWER[(2*k)%6]

def product_z(xs):
    y=ONE
    for x in xs:
        y=mul(y,x)
    return y

def val(data, f, bits):
    # Contract the prefix functionals and evaluate one binary coordinate.
    y=ZERO
    for word,u,v in data:
        a=tuple(map(int,word))
        require(len(a)==len(f)+len(bits),"word length")
        h=prod(LETTERS[i][b] for i,b in zip(a[len(f):],bits))
        phase=-sum((1+x)*i for i,x in zip(a,f))
        y=add(y,scale(mul((u,v),omega(phase)),h))
    return y

def run_local():
    require(len(RAW)==24 and len(set(w for w,r,s in RAW))==24,"word count")
    for bits in product((0,1),repeat=6):
        require(val(RAW,(),bits)==POWER[sum(bits)%6],"base identity")
    for m in (2,3):
        for bits in product((0,1),repeat=6-m):
            for f in product(range(3),repeat=m):
                h=val(RAW,f,bits)
                if 2 not in f:
                    b=ZERO if any(f) else product_z([(2,-1)]*m+[POWER[sum(bits)%6]])
                    require(h==b,("ordinary",m,bits,f,h,b))
                for o in range(m):
                    if f[o]!=1:
                        continue
                    combined=ZERO
                    for i in range(m):
                        if f[i]==2:
                            rem=tuple(f[j] for j in range(m) if j not in (i,o))
                            combined=add(combined,val(TURN[o,i],rem,bits))
                    require(h==combined,("split",m,f,bits,o,h,combined))
    A=[[len(TURN[o,i])if o!=i else 0 for i in range(3)] for o in range(3)]
    require(A==[[0,3,6],[3,0,6],[6,4,0]],"transition counts")
    print("Exact base and all incoming-edge identities PASS",A)


def counts(X,Y):
    return sum((int(v[0])-int(w[0]))%3==1 for v,*_ in X for w,*_ in Y)

def pair_check():
    lists=[RAW,TURN[2,1],TURN[1,2]]
    C=[[counts(a,b) for b in lists] for a in lists]
    require(C==[[189,30,48],[30,4,8],[48,8,12]],"shifted lists")
    # A directed internal edge has two orientations. Multiply the
    # lengths at its two ends and add to one-transition counts.
    ordinary=C[0][0]
    aa=2*len(TURN[0,1])*len(TURN[1,0])
    ab=C[1][0]+C[0][1]+2*len(TURN[0,1])*len(TURN[2,0])
    ba=C[0][2]+C[2][0]+2*len(TURN[0,2])*len(TURN[1,0])
    bb=2*len(TURN[0,2])*len(TURN[2,0])
    require((aa,ab,ba,bb)==(18,96,132,72),"quadratic counts")
    frac=Fraction(38,71)
    f=1-Fraction(5,8)*frac
    r2=Fraction(ba,ab)
    require(f==Fraction(189,284),"subdivision")
    require(2*ordinary>=3*aa and 2*ordinary>=3*f*bb,"diagonal")
    require((2*ordinary-3*aa)*(2*ordinary-3*f*bb)==9*ab*ba*f,"determinant")
    quartic=9*f*(r2*C[1][1]+C[1][2]+C[2][1]+C[2][2]/r2)/ordinary
    require(quartic==Fraction(5985,6248) and quartic<4,"quartic")
    require(ordinary==21*9 and 12*71+8*38==1156,"conversion")
    print("Pair coefficients PASS",aa,ab,ba,bb,"quartic",quartic)

def certify():
    run_local()
    pair_check()

if __name__=="__main__":
    certify()
