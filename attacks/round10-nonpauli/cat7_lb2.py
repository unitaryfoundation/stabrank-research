"""For a pending representative: exact ranks (<=3 or >=4) of all 1022 4-qubit projections of A', then an
exhaustive search for a 5-qubit stabilizer group inside the cheap set for rank 4 of A'. Empty => chi(A')>=5."""
import sys, os, pickle, itertools, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC, clifford_to_Zlast, slices
from cpp_levels import build
rep=sys.argv[1]
prep=pickle.load(open(SC+'cat7_prep.pkl','rb')); A6=prep['A']; sym=pickle.load(open(SC+'cat7_sym.pkl','rb'))
L=build(); info=sym[rep]; eps,nm,b=info['eps'],info['nm'],info['beta']
Up,sg=clifford_to_Zlast(nm); Ap,Bp,beta=slices(A6,6,Up,eps,sg)
names5=[''.join(t) for t in itertools.product('IXYZ',repeat=5)][1:]
t0=time.time(); cheap=set(); hist={}
for nm2 in names5:
    U2,sg2=clifford_to_Zlast(nm2)
    for e2 in (1,-1):
        A2,_,_=slices(Ap,5,U2,e2,sg2)
        if np.linalg.norm(A2)<1e-12: hist['zero']=hist.get('zero',0)+1; cheap.add((nm2,-e2)); continue   # zero projection: treat as cheap (conservative)
        r=None
        if L.subspaces(4,A2,1): r=1
        elif L.spanning_pairs(4,A2): r=2
        elif L.subspaces(4,A2,3): r=3
        hist[r]=hist.get(r,0)+1
        if r is not None: cheap.add((nm2,-e2))
print(f"{rep}: projected ranks {hist}; cheap term-side signed 5-qubit Paulis for rank 4: {len(cheap)}  ({time.time()-t0:.0f}s)",flush=True)
def parse(nm,sign):
    x=z=0
    for i,c in enumerate(nm):
        if c in 'XY': x|=1<<(4-i)
        if c in 'ZY': z|=1<<(4-i)
    return x,z,sign
def mul(p,q):
    x1,z1,s1=p; x2,z2,s2=q; pc=lambda v: bin(v).count('1')
    e=(pc(x1&z1)+pc(x2&z2)+2*pc(z1&x2)-pc((x1^x2)&(z1^z2)))%4
    return (x1^x2,z1^z2,s1*s2),e
def commute(p,q): return (bin(p[0]&q[1]).count('1')+bin(p[1]&q[0]).count('1'))%2==0
allowed=sorted(parse(nm,s) for nm,s in cheap); cheapset=set(allowed)
def extend(group,start):
    if len(group)==32: return list(group)
    for i in range(start,len(allowed)):
        g=allowed[i]
        if g in group or any(not commute(g,h) for h in group): continue
        new=[]; ok=True
        for h in group:
            rr,e=mul(h,g)
            if e%2: ok=False; break
            rr=(rr[0],rr[1],rr[2]*(1 if e==0 else -1))
            if rr not in cheapset: ok=False; break
            new.append(rr)
        if not ok: continue
        res=extend(group|set(new),i+1)
        if res: return res
    return None
t0=time.time(); res=extend({(0,0,1)},0)
msg="a 5-qubit stabilizer group fits in the cheap set (inconclusive)" if res else "NO 5-qubit stabilizer group in the cheap set => chi(A')>=5"
print(f"{rep}: {msg}  ({time.time()-t0:.0f}s)",flush=True)
