"""Reproduce scalar and finite stabilizer checks for GENERATORS.md.

Uses the elementary rational bounds in the companion verifier.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from functools import lru_cache
from pathlib import Path
if Path(__file__).with_name("verify_capture.py").is_file():
    from verify_capture import log_bounds, power_bounds, check
else:
    from verify import log_bounds, power_bounds, check


ROWS = [
    # kind, maximum size (0 means any), p, C, claimed exponent, trial minimizer
    ("factors",2,"0.5920399","4.218179166","0.0609573476","0.9140503118"),
    ("ghz",3,"0.5791453","4.598725193","0.0456256302","0.9077792072"),
    ("ghz",0,"0.5886801","4.318082646","0.0430199686","0.9123519591"),
    ("factors",4,"0.5191528","6.344807412","0.0271945837","0.8843172124"),
    ("factors",6,"0.4892333","7.246833096","0.0173980929","0.8745873050"),
    ("factors",8,"0.4729555","7.755945449","0.0127703382","0.8696113782"),
    ("factors",11,"0.4588603","8.210016789","0.0091197026","0.8654403198"),
]


def rates():
    c = Q(70710678118654752440,10**20)
    d = c+Q(1,10**20)
    check(2*c*c<1<2*d*d,"c")
    f,g = (1+c)/2,(1+d)/2
    l,h=log_bounds(Q(2))
    k=-log_bounds(g)[1]/h

    def log2(x):
        return log_bounds(x)[1]/l

    for kind,b,P,A,R,T in ROWS:
        p,C,r,v = map(Q,(P,A,R,T))
        check(0<p<=Q(2,3) and C>=0,"domain")
        # Check the bracket on each side of its unique zero. Evaluate
        # at v, bounding the error with monotonicity of the bracket.
        x,y = v-Q(1,10**9),v+Q(1,10**9)
        check(g<x<y<1,"trial point")
        def bracket(q,H):
            z = 1/(8*(q-H*H))
            lo,hi=power_bounds(z,p)
            return (2+C-2*H*H*hi/(q-H*H),
                    2+C-2*H*H*lo/(q-H*H))
        low,high = bracket(x,f),bracket(y,g)
        check(low[1]<0<high[0],"bracket sign change")
        derivative = 2*max(-bracket(x,g)[0],bracket(y,f)[1])
        # p*m^(p-1)<2. The expression increases in F.
        value = (2+C)*power_bounds(v,p)[0]+2*power_bounds(v/(8*(v-f*f)),p)[0]
        value += 2*power_bounds(f,p)[0]
        check(value-derivative*(y-x)>5+C,"inequality (2)")
        if kind=="factors":
            penalty = log2((6+C)/(5+C))*Q(b-1,b)
        else:
            loss = lambda m: log2(2-((4+C)/(5+C))**(m-1))/m
            penalty = max(loss(m) for m in range(1,(b or 10)+1))
            check(penalty==loss(b or 4),"largest cost GHZ")
            if b==0:
                check(penalty>Q(1,11),"tail for GHZ")
        check(p*k-penalty>r,"rate")
        print(kind,b,"above",R)

    C,D = 16*f*f-2,16*g*g-2
    x,y = (5+C)/(6+C),(5+D)/(6+D)
    a = -log_bounds(y)[1]/(-log_bounds(f)[0])
    b = -log_bounds(x)[0]/(-log_bounds(g)[1])
    check(Q(".4168100614")<a<b<Q(".4168100615"),"p star")
    r = -log_bounds(y)[1]/h
    check(Q(".095218881735")<r and -log_bounds(x)[0]/l<Q(".095218881736"),"rho")
    start = 2/(6+D)
    end = 2/(6+C)
    lower = start/(2-start)
    for j,val in enumerate([".0952188817",".0093610462",".0009483930",
                            ".0000987515",".0000105348",".0000011477"],start=1):
        check(r>Q(val),"r_"+str(j))
        print("Generator weight",j,"above",val)
        r -= (end**j-lower**j)/(j*l)

def span_rank(words):
    rows={}
    for x in words:
        while x:
            q=x.bit_length()
            if q not in rows:
                rows[q]=x
                break
            x ^= rows[q]
    return len(rows)


def graphs(n):
    # Columns use consecutive bit pairs for X and Z.
    edges = list(combinations(range(n),2))
    for g in range(1<<len(edges)):
        rows = [1<<(2*i) for i in range(n)]
        for j,(u,v) in enumerate(edges):
            if (g>>j)&1:
                rows[u] ^= 2<<(2*v)
                rows[v] ^= 2<<(2*u)
        yield tuple(rows)


def dimension_table(rows):
    n = len(rows)
    def d(b):
        B = [v<<(2*i) for i,v in enumerate(b)]
        return 2*n-span_rank(list(rows)+B)
    return [d(b) for b in product((1,2,3),repeat=n)]


@lru_cache(None)
def direct(data,eta,t):
    if len(data)==1:
        return t**data[0]
    m=len(data)//3
    kids = [direct(data[i:i+m],eta,t) for i in range(0,len(data),m)]
    check(min(kids)>=t*max(kids),"prefix comparison")
    check(sum(kids)>=(2+t)*max(kids),"three continuations")
    return eta*sum(kids)+(1-3*eta)*max(kids)


@lru_cache(None)
def measure(rows,C):
    # Compute the normalized Bellman cost via Pauli postselection.
    if not rows:
        return Q(1)
    costs=[]
    rho=(5+C)/(6+C)
    for v in (1,2,3):
        pivot = next((w for w in rows if (w&3) not in (0,v)),None)
        out=[]
        for w in rows:
            if (w&3) not in (0,v):
                w ^= pivot
            if w>>2:
                out.append(w>>2)
        basis=[]
        for w in out:
            if span_rank(basis+[w])>len(basis):
                basis.append(w)
        check(len(basis)+1==len(rows),"remaining rank")
        y=measure(tuple(basis),C)
        costs.extend([y,0 if pivot is None else y])
    v=(sum(costs)+C*max(costs))/(5+C)
    check(v>=max(costs),"individual cost bound")
    return v


def finite():
    # These identities of the two recursions hold at all C, so use
    # rational trial values. No floating-point tests supply a rate.
    count=0
    for n in range(1,6):
        for rows in graphs(n):
            data=tuple(dimension_table(rows))
            C=Q(9+count%4)
            eta=2/(6+C)
            rho=(5+C)/(6+C)
            check(direct(data,eta,Q(1,2))==rho**n*measure(rows,C),"recursion")
            count+=1
        direct.cache_clear()
        measure.cache_clear()
    print("Graph-state Bellman tests",count)


if __name__=="__main__":
    rates()
    finite()
    print("PASS")
