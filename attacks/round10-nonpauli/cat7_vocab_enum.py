"""Enumerate ALL 6-qubit stabilizer groups inside the rank-5 cheap set of cat_7 (the vocabulary V of possible
terms of a rank-5 decomposition), build their dense states, and report |V| and the sizes of the projected
vocabularies for each cheap class."""
import sys, os, glob, pickle, itertools, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ['UNKNOWN']='none'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cat7_vocab.py')).read().split('def search(r):')[0])   # reuse setup: ranks, orbit, parse, mul, commute
from rank4lib import clifford_to_Zlast, slices, canon
r=5; cheap=set()
for rep,rk in ranks.items():
    if rk is not None and rk<=r-1:
        for s in orbit(rep):
            x,z,sg=parse(s); cheap.add((x,z,-sg))
allowed=sorted(cheap); cs=set(allowed); print(f"rank-5 cheap set: {len(allowed)}",flush=True)
groups=[]; t0=time.time(); index={g:i for i,g in enumerate(allowed)}
def extend(group,start):
    if len(group)==64:
        groups.append(frozenset(group))
        if len(groups)%1000==0: print(f"  {len(groups)} groups so far ({time.time()-t0:.0f}s)",flush=True)
        return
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
        if not ok: continue
        # canonical augmentation: g must be the smallest element it adds
        if min(index[x] for x in new)<i: continue
        extend(group|set(new),i+1)
extend({(0,0,1)},0)
print(f"vocabulary: {len(groups)} allowed 6-qubit stabilizer groups  ({time.time()-t0:.0f}s)",flush=True)
# dense states: project |0...0> (or another basis state) onto the joint eigenspace
def state_of(group):
    for x0 in range(64):
        v=np.zeros(64,dtype=complex); v[x0]=1
        for (x,z,s) in group:
            if (x,z)==(0,0): continue
            # apply P = i^{x.z} X^x Z^z ; eigenvalue s
            w=np.zeros(64,dtype=complex)
            for y in range(64):
                ph=(1j)**(bin(x&z).count('1'))*((-1)**bin(z&y).count('1')); w[y^x]+=ph*v[y]
            v=(v+s*w)/2
        if np.linalg.norm(v)>1e-9: return v/np.linalg.norm(v)
    return None
V=np.array([state_of(g) for g in groups]); print("dense vocabulary built",V.shape,flush=True)
# check: each state's group is the intended one (sanity on a few)
from stabrank import pauli_filter as pf
prep2=pickle.load(open(SC+'cat7_prep.pkl','rb')); A6=prep2['A']
ov=np.abs(V.conj()@A6)**2; print(f"max overlap^2 of a vocabulary state with cat_7 (6-qubit picture, ||A||^2={np.linalg.norm(A6)**2:.3f}): {ov.max():.4f}; states with nonzero overlap: {(ov>1e-9).sum()}",flush=True)
# projected vocabulary sizes per cheap class
sym=pickle.load(open(SC+'cat7_sym.pkl','rb'))
for rep,rk in ranks.items():
    if rk is None or rk>4: continue
    info=sym[rep]; eps,nm,b=info['eps'],info['nm'],info['beta']; Up,sg=clifford_to_Zlast(nm)
    PV=[]; killed=0
    for v in V:
        a,bb,_=slices(v,6,Up,eps,sg)
        if np.linalg.norm(a)<1e-9: killed+=1
        else: PV.append(a/np.linalg.norm(a))
    # distinct projected rays
    keys=set(canon(a) for a in PV)
    print(f"  class {rep} (rank {rk}): killed vocabulary states {killed}, surviving {len(PV)}, distinct projected rays {len(keys)}",flush=True)
pickle.dump(dict(groups=list(groups),V=V),open(SC+'cat7_vocab_V.pkl','wb'))
