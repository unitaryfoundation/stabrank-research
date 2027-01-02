"""Additional tests of the cancellation on explicit small multigraphs.
The general argument in CYCLES.md uses the identities in cycles.py.
"""
from cycles import ONE, ZERO, add, scale, product_z, require, val, RAW, TURN
from itertools import product
from functools import lru_cache
@lru_cache(None)
def local0(f,bits,o=None,i=None):
    if o is None:return val(RAW,f,bits)
    if f[o]!=1 or f[i]!=2:return ZERO
    g=tuple(x for j,x in enumerate(f) if j not in (o,i))
    return val(TURN[o,i],g,bits)
def state(deg,edges,sign):
    f=[[0]*d for d in deg]
    for ((a,x),(b,y)),s in zip(edges,sign):
        f[a][x]=s
        f[b][y]=(-s)%3
    return [tuple(X)for X in f]
def forests(deg,edges,active):
    for marked in product(*[(0,s)if s else (0,)for s in active]):
        g=state(deg,edges,marked)
        if not all((t.count(1),t.count(2)) in ((0,0),(1,1))for t in g):continue
        dsu=list(range(len(deg)));sgn=1
        for ((a,_),(b,_)),s in zip(edges,marked):
            if s:
                if dsu[a]==dsu[b]:sgn*=-1
                else:dsu=[dsu[a]if v==dsu[b]else v for v in dsu]
        yield sgn, [(t.index(1),t.index(2))if any(t)else (None,None)for t in g]
def checkgraph(deg,edges):
    nt=0
    for sigma in product(range(3),repeat=len(edges)):
        f=state(deg,edges,sigma)
        C=list(forests(deg,edges,sigma))
        allsets=[]
        for j,d in enumerate(deg):
            vals=set()
            for b in product((0,1),repeat=6-d):
                vals.add(tuple(local0(f[j],b,*z[j]) for s,z in C))
            allsets.append(vals)
        if not any(sigma):
            require(len(C)==1,"empty flow")
            continue
        if len(C)==1:
            require(any(b=={(ZERO,)} for b in allsets),"active flow without cycles")
            continue
        for V in product(*allsets):
            z=ZERO
            for k,(s,_)in enumerate(C):
                z=add(z,scale(product_z(u[k]for u in V),s))
            require(z==ZERO,("packing cancellation",deg,edges,sigma,z))
            nt+=1
    print('Check graph',deg,'flows',3**len(edges),'packing tests',nt,'PASS')
def small():
    checkgraph([3,3],[((0,i),(1,i)) for i in range(3)])
    checkgraph([3,3,2],[((0,0),(0,1)),((1,0),(1,1)),((0,2),(2,0)),((2,1),(1,2))])
    checkgraph([3,3,3,3],[((0,0),(1,0)),((0,1),(2,0)),((0,2),(3,0)),((1,1),(2,1)),((1,2),(3,1)),((2,2),(3,2))])

if __name__=="__main__":
    print("Up to 729 flows, four vertices")
    small()
