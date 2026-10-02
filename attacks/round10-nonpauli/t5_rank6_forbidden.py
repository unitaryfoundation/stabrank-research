"""Which 5-qubit Pauli classes are forbidden for the optimal (rank-6) decompositions of T^5?
For each class with no 4-dim subspace (projected rank >=5): cheap-5 set of A_Q = 4-qubit signed Paulis (Q',eps')
with chi(Pi' A_Q) <= 4 (exact via 3-qubit enumeration up to m=4); if no 4-qubit stabilizer group fits in the
term-side cheap set, chi(A_Q) >= 6 and the class is forbidden for rank-6 terms."""
import sys, os, pickle, itertools, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC, clifford_to_Zlast, slices
from cpp_levels import build
L=build(); out5=pickle.load(open(SC+'t5_step1.pkl','rb'))
names4=[''.join(t) for t in itertools.product('IXYZ',repeat=4)][1:]
def parse(nm,sign):
    x=z=0
    for i,c in enumerate(nm):
        if c in 'XY': x|=1<<(3-i)
        if c in 'ZY': z|=1<<(3-i)
    return x,z,sign
def mul(p,q):
    x1,z1,s1=p; x2,z2,s2=q; pc=lambda v: bin(v).count('1')
    e=(pc(x1&z1)+pc(x2&z2)+2*pc(z1&x2)-pc((x1^x2)&(z1^z2)))%4
    return (x1^x2,z1^z2,s1*s2),e
def commute(p,q): return (bin(p[0]&q[1]).count('1')+bin(p[1]&q[0]).count('1'))%2==0
def group_fits(cheap):
    allowed=sorted(cheap); cs=set(allowed)
    def extend(group,start):
        if len(group)==16: return True
        for i in range(start,len(allowed)):
            g=allowed[i]
            if g in group or any(not commute(g,h) for h in group): continue
            new=[]; ok=True
            for h in group:
                rr,e=mul(h,g)
                if e%2: ok=False; break
                rr=(rr[0],rr[1],rr[2]*(1 if e==0 else -1))
                if rr not in cs: ok=False; break
                new.append(rr)
            if ok and extend(group|set(new),i+1): return True
        return False
    return extend({(0,0,1)},0)
targets=[k for k in out5 if os.path.exists(SC+f't5_step3_{k[0]}_{k[1]}.pkl') and not pickle.load(open(SC+f't5_step3_{k[0]}_{k[1]}.pkl','rb'))[1] and not out5[k]['W3']]
print("classes with projected rank >=5:",targets,flush=True)
for key in targets:
    A=out5[key]['A']; t0=time.time(); cheap=set(); hist={}
    for nm in names4:
        U,sg=clifford_to_Zlast(nm)
        for e in (1,-1):
            A3,_,_=slices(A,4,U,e,sg)
            if np.linalg.norm(A3)<1e-12: hist['zero']=hist.get('zero',0)+1; cheap.add(parse(nm,-e)); continue
            r=None
            for m in (1,2,3,4):
                if (L.spanning_pairs(3,A3) if m==2 else L.subspaces(3,A3,m)): r=m; break
            hist[r]=hist.get(r,0)+1
            if r is not None: cheap.add(parse(nm,-e))
    fits=group_fits(cheap)
    print(f"{key}: 3-qubit projected ranks {hist}; cheap-5 set {len(cheap)}; 4-qubit group fits: {fits} => chi(A_Q) {'>= 6: FORBIDDEN for rank-6 terms' if not fits else '= 5 or undecided'}  ({time.time()-t0:.0f}s)",flush=True)
