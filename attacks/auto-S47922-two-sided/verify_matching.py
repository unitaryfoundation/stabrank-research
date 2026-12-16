"""Verify the marked matching estimate in MATCHING.md using rational arithmetic."""
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as Q
from pathlib import Path
import json
import subprocess
import tempfile

import verify_tilts as v

old, prior, require = v.old, v.prior, v.require
RHO = Q(161731021,10**9)
DELTA = Q(19,500)
PRICE = DELTA/(2*(1-25*DELTA))
ETA = Q(1,20000)
KAPPA = Q(5,4)
SCALE = 1 << 92


def profiles(text):
    tables = {25:defaultdict(Counter),24:defaultdict(Counter)}
    totals = {25:Counter(),24:Counter()}
    order = {}
    for line in text.strip().splitlines():
        if line.startswith("marks"):
            _,p,*marks = line.split()
            order[int(p)] = tuple(map(int,marks))
            continue
        p,w,k,s,n = map(int,line.split())
        require(0<=k<=p and k<=w<=128 and abs(s)<=min(k,p-k) and n>0,
                "signed enumerator row")
        totals[p][w]+=n
        for j in range(3):
            tables[p][w,k][j]+=n*s**j
    out = []
    for p,ref in [(25,old.MARKED),(24,old.MARKED_24)]:
        require(tuple(sorted(order[p]))==tuple(ref), "marks")
        require(totals[p]==old.rm27(), "Reed-Muller weights")
        a = tables[p]
        pr = {w:[a[w,k][0] for k in range(p+1)] for w in totals[p]}
        require(pr[32][:3]==([0,12,178] if p==25 else [0,22,258]),"weight 32")
        out.append(pr)
    return out,tables


def counts():
    path = Path(__file__).with_name("marks.cpp")
    with tempfile.TemporaryDirectory() as d:
        exe = str(Path(d)/"marks")
        subprocess.run(["c++","-O3","-std=c++20",str(path),"-o",exe],check=True)
        return subprocess.check_output([exe],text=True)


@lru_cache(None)
def moments(q,p):
    # Moments of signed mark sum at each marked weight.
    sums = [[0]*(p+1) for _ in range(3)]
    powers = [q**k for k in range(129)]
    for (w,k),line in data[p].items():
        if line[0]:
            for j in range(3):
                sums[j][k] += line[j]*powers[w-k]
    a,b,c = sums
    require(min(a)>0 and b[0]==b[-1]==0, "moment endpoints")
    return [x/y for x,y in zip(b,a)], [x/y for x,y in zip(c,a)]


def pull(seq,L,H,upper):
    coeff = [(-((-x*SCALE)//1) if upper else x*SCALE//1) for x in seq]
    return old.pullback(coeff,L,H)


def ratio(f,m,w,L,H):
    num = [x*y for x,y in zip(f,m)]
    low = pull(num,L,H,False)
    high = pull(num,L,H,True)
    den = [x*y for x,y in zip(f,w)]
    a,b = pull(den,L,H,False), pull(den,L,H,True)
    l,r = [],[]
    for i,j,u,z in zip(low,high,a,b):
        if not z:
            require(i==j==u==0,"endpoint with no slots")
            continue
        require(u>0,"positive slot count")
        l.append(Q(i,z if i>=0 else u))
        r.append(Q(j,u if j>=0 else z))
    grid = 10**9
    return Q(min(l)*grid//1,grid),Q(-((-max(r)*grid)//1),grid)


def prob(X):
    a,b = X
    return Q(a*a,a*a+b*b)


def ordinary(fs,q,L,H):
    loss = Q(0)
    for f,p in zip(fs,(25,24)):
        m,_ = moments(q,p)
        for w,a in [(range(p+1),prob(H)), (range(p,-1,-1),1-prob(L))]:
            l,r = ratio(f,m,w,L,H)
            loss+=a*max(l*l,r*r)
    return 600*PRICE*loss*Q(1443,1000)/5072


def sparse(fs,q,L,H):
    pairs = []
    for f,p in zip(fs,(25,24)):
        m,z = moments(q,p)
        lo,hi = ratio(f,m,range(p+1),L,H)
        require(0<lo<=hi<=Q(1,4),"sparse means")
        pairs.append((lo,hi))
        for y in (lo-KAPPA/50,hi+KAPPA/50):
            a = [f[k]*(KAPPA*k-Q(263,250)**k*(z[k]-2*y*k*m[k]+y*y*k*k))
                 for k in range(p+1)]
            require(min(pull(a,L,H,False))>=0,"sparse exponential moment")
    def c(x):
        return DELTA*(1+Q(x[0],x[1])**2)
    h,j = c(L),c(H)
    require(j<=Q(1,25) and KAPPA*j<1,"tilt bounds")
    (a,b),(d,e) = pairs
    cost = (h*a*d-KAPPA*j*j*(b*b+e*e)/2)/(1-(h*KAPPA)**2)
    require(cost>0, "negative correction")
    return -600*prob(L)*cost*Q(1442,1000)/5072


def cover(fs,d,q,L,H,depth=0):
    low = prob(L)>=prob((16,1000)) and prob(H)<=prob((30,1000))
    fee = (sparse if low else ordinary)(fs,q,L,H)
    try:
        return v.pieces(fs,d+fee,L,H)
    except ArithmeticError as exc:
        if depth>=14 or "AM-GM bound" not in str(exc):
            print("Failed piece",L,H,float(fee),flush=True)
            raise
        mid=tuple(sum(z) for z in zip(L,H))
        return cover(fs,d,q,L,mid,depth+1)+cover(fs,d,q,mid,H,depth+1)


def tails(profs):
    total=0
    for rows,lo,hi in [(prior.LOW,0,(68900,v.U)),(prior.HIGH,86000,(1,0))]:
        for row,L,H in v.intervals(rows,lo,hi):
            fs,d=v.tail(row,*profs)
            q=old.deep_factors(*row[1:4],*v.X)[0]
            cuts = [L,H] if H[1] else [L,(1,1),(3,2),(3,1),(10,1),H]
            if row[0]==0:
                cuts = [L]+[(i,v.U) for i in [1600,2100,2200,2250,2300,2400,3000,5500,9500]]+[H]
            for a,b in zip(cuts,cuts[1:]):
                t=cover(fs,d,q,a,b)
                total+=t
            print("through tail",row[0],"pieces",total,flush=True)
    return total


def avgs(p,e,values):
    # First p binomial transforms of B_s and B_{s+1}.
    den=e.denominator
    x,y=e.numerator,den-e.numerator
    scale=max(a.denominator for a in values)
    require(all(scale%a.denominator==0 for a in values),"dyadic charges")
    z=[int(a*scale) for a in values]
    c=[]
    for _ in range(p):
        step = [y*a+x*b for a,b in zip(z,z[1:])]
        c.append((Q(z[0]*den,step[0]),Q(z[1]*den,step[0])))
        z=step
    return [(1,1)]+c


def check_means(f,q,trial,L,H):
    p=len(f)-1
    m,_ = moments(q,p)
    e,values=trial
    av=avgs(p,e,values)
    for role in (0,1,2):
        w=range(p+1) if role==0 else range(p,-1,-1)
        u=[1]*(p+1) if role==0 else [a[role-1] for a in reversed(av)]
        for sign in (-1,1):
            # Drop k=0 from both sums. The signed total there vanishes.
            a=[Q(0)]+[f[k]*u[k]*(w[k]*ETA+sign*m[k]) for k in range(1,p+1)]
            require(min(pull(a,L,H,False))>=0,"category tag bound")


def center(profs):
    prev=bands=count=tests=total=0
    penalty=1200*PRICE*ETA**2*Q(1443,1000)/5072
    for a,b,mode,rows in json.loads(v.DATA.read_text()):
        require(a==prev and a<b<=1000,("band",a,b))
        prev=b
        bands+=1
        for row,L,H in v.intervals(rows,68900,(86000,v.U)):
            count+=1
            for fs,d,q,trials in v.one_row(row,Q(a,1000),Q(b,1000),mode,*profs,with_trials=True):
                tests+=1
                for f,tr in zip(fs,trials):
                    check_means(f,q,tr,L,H)
                total+=v.pieces(fs,d+penalty,L,H)
    require(prev==1000 and (bands,count,tests)==(26,222,699),"center coverage")
    print("Bands, rows, cases, pieces",bands,count,tests,total)
    return total


def run():
    global data
    profs,data=profiles(counts())
    v.RHO=RHO
    x,y=v.X
    b,z=old.circle_pair(471,1789)
    c=((1-b)*RHO/2-2*(1-x*b-y*z))/(3*(1+b))
    print("Exponent",c,float(c))
    require(c==Q(6263396905471127139373,721272336322200000000000)
            and c>Q(868381690,10**11),"exponent")
    require(old.exp_interval(Q(69314718,10**8))[1]<2 and
            69314718*14427>10**12,"binary entropy conversion")
    require(old.exp_interval(Q(1,20))[1]<Q(263,250),"Taylor bound")
    require(old.exp_interval(Q(1000,1443))[1]<2<old.exp_interval(Q(1000,1442))[0],
            "binary conversion")
    a=tails(profs)
    print("Tail pieces",a)
    b=center(profs)
    require(a==27 and b==699,"all pieces")
    print("Total",a+b)
    print("PASS")


if __name__=="__main__":
    run()
