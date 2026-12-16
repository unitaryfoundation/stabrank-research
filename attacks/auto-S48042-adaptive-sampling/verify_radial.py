"""Arithmetic for the finite radial estimates in RADIAL.md."""
from fractions import Fraction as Q
from math import comb, isqrt
from pathlib import Path
import json

import verify_basis as b

check,down,up = b.check,b.down,b.up
FILE = Path(__file__).with_name("radial.json")
P = 1 << 256


def sum_pair(x,y):
    return x[0]+y[0],x[1]+y[1]


def mult(x,y):
    return b.mul_interval(*x,*y)


def radial(m,a,row):
    """Expectations of products of j signs, using a square on the cube."""
    check(0<=a<=m and 0<len(row)<=m+1-a and min(row)>=0,"kernel")
    base=sum(u*u*comb(m,i) for i,u in enumerate(row,a))
    check(base>0,"density")
    values=[]

    # The square has degree at most twice the highest occupied level.
    for j in range(min(m,2*(a+len(row)-1))+1):
        val=0
        for i,u in enumerate(row,a):
            for h in range(max(0,i+j-m),min(i,j)+1):
                k=i+j-2*h
                if a<=k<a+len(row):
                    val+=u*row[k-a]*comb(j,h)*comb(m-j,i-h)
        values.append(Q(val,base))
    check(values[0]==1 and all(0<=x<=1 for x in values),"expectations")
    return values


def series(y,f):
    """Enclose the even and odd parts of sum f[j] y^j / j!."""
    z=abs(y)
    r,s=z.numerator,z.denominator
    a=c=P
    lo,hi=[P,0],[P,0]
    for j,g in enumerate(f[1:],1):
        a=a*r//(s*j)
        c=-((-c*r)//(s*j))
        lo[j%2]+=a*g.numerator//g.denominator
        hi[j%2]+=-((-c*g.numerator)//g.denominator)
    even,odd=[(Q(x,P),Q(u,P))for x,u in zip(lo,hi)]
    return even,odd if y>=0 else (-odd[1],-odd[0])


def circ(x):
    a,c=sum_pair(*b.hyper(x))
    return a-x*x/2,c-x*x/2


def exp_range(x):
    a,c=sum_pair(*b.hyper(x))
    return a+1+x,c+1+x


def saving(row):
    n,r,h,classes=row
    s=h+len(classes)
    check(1<=r<=n and 1<=h<s<=n,"length")
    p=Q(2,1<<r)
    polys=[]
    rates=[]
    bias=[]
    for f,m,a,cs in classes:
        F=radial(m,a,cs)
        check(len(F)>=3 and 0<f<=10**7 and F[1]>0,"class parameters")
        rates.append(Q(f,10**7))
        polys.append(F)
        bias.append(F[1])
    rates=[Q(1)]*h+rates
    bias=[Q(1)]*h+bias
    count=[p*comb(n,j)*f for j,f in enumerate(rates,1)]
    g=[b.pow_interval(b.TLO,b.THI,j) for j in range(1,s+1)]
    g=[(w*l,w*u) for w,(l,u) in zip(bias,g)]
    share=[(v[0]-w[1],v[1]-w[0]) for v,w in zip(g,g[1:]+[(0,0)])]
    check(min(u for u,v in share)>0, "ordered prices")
    main=sum(c*w[0] for c,w in zip(count,g))
    overflow=0
    for (f,m,a,cs),mu,(_,w) in zip(classes,count[h:],g[h:],strict=True):
        root=(mu-m)**2+mu
        u=Q(isqrt(root.numerator*P*P//root.denominator)+1,P)
        check(u*u>root,"root")
        overflow+=w*(mu-m+u)/2
    cost=dep=0
    for d in range(n+1):
        shifts=[p*k*f for f,k in zip(rates,b.kraw(n,d,s),strict=True)]
        x=D=0
        for price,v in zip(share[:h],shifts[:h],strict=True):
            x+=v
            D+=mult(price,circ(x))[1]
        v,z=b.hyper(x)
        E,O=(1+v[0],1+v[1]),(x+z[0],x+z[1])
        C=exp_range(x)
        for price,y,F in zip(share[h:],shifts[h:],polys,strict=True):
            # Keep terms of even total degree for the cost. For the
            # circuits keep all degrees within each allowed support.
            e,o=series(y,F)
            E,O=(sum_pair(mult(E,e),mult(O,o)),
                 sum_pair(mult(E,o),mult(O,e)))
            C=mult(C,sum_pair(*series(y,[Q(1)]*len(F))))
            x+=y
            v=1+x+x*x/2
            D+=mult(price,(C[0]-v,C[1]-v))[1]
        W=mult(b.pow_interval(1+b.TLO,1+b.THI,n-d),
               b.pow_interval(1-b.THI,1-b.TLO,d))
        cost+=comb(n,d)*mult((E[0]-1,E[1]-1),(W[0]-1,W[1]-1))[1]
        dep+=comb(n,d)*D
    dep/=p*(1<<n)
    cost/=1<<n
    check(0<=cost and 0<=dep,"losses")
    out=down((main-overflow-dep-cost)/p)
    check(0<out<b.FLO**(-n)-1,"saving")
    print(n,r,"certified saving on a full list",float(out),flush=True)
    return out


def solve(n,parts):
    need=Q(3)
    Z=up(b.FLO**(-n)-1)
    total=0
    for j,row in enumerate(parts):
        check(row[0]==n,"length")
        L=1<<row[1]
        S=saving(row)
        step=S/(L-1)
        R=L if j+1<len(parts) else b.ceiling(need*(Z+step)/(1+need*step))
        check(0<R<=L,"list length")
        total+=R
        need-=R/(Z-(R-1)*step)
    check(need<=0,"threshold")
    return total



COUNTS = {
    180: 7171111108703,
    200: 170208146884614,
    256: 1207992009365908747,
}


if __name__=="__main__":
    cases=json.loads(FILE.read_text())
    check([n for n,rows in cases]==list(COUNTS),"coverage")
    for n,rows in cases:
        count=solve(n,rows)
        check(count==COUNTS[n],"count")
        print("Copies and bound",n,count)
    print("PASS")
