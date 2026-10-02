# n=5, stage 2: complete k=1 lift for rank-4 decompositions of T^5 over the cheap classes.
import numpy as np, itertools, time, pickle
from rank4lib import *
T5=kron(T,T,T,T,T)
out=pickle.load(open(SC+'t5_step1.pkl','rb'))
cheap=[k for k,v in out.items() if v['W3']]
LB4={}
def lb4(i):
    if i not in LB4: LB4[i]=lag_basis(S4[i],4,D4)
    return LB4[i]
def fibre_opts(i):
    o=[np.zeros(16,dtype=complex)]
    for lam in (1,1j,-1,-1j):
        for u in lb4(i): o.append(lam*u)
    return o
found=[]; ntrip=0; t00=time.time()
for key in cheap:
    v=out[key]; A,B,U,beta=v['A'],v['B'],v['U'],v['beta']
    for wkey,rays in v['W3'].items():
        rays=sorted(rays)
        for tr in itertools.combinations(rays,3):
            M=np.stack([S4[j] for j in tr],1)
            if np.linalg.matrix_rank(M,tol=1e-8)<3: continue
            d=np.linalg.lstsq(M,A,rcond=None)[0]
            if np.linalg.norm(M@d-A)>1e-8 or np.any(np.abs(d)<1e-7): continue
            ntrip+=1; t0=time.time()
            o0,o1,o2=[fibre_opts(j) for j in tr]
            O2=np.array(o2)                      # (65,16)
            for f0 in o0:
                b0=B-d[0]*f0
                for f1 in o1:
                    Rs=(b0-d[1]*f1)[None,:]-d[2]*O2
                    nz=np.linalg.norm(Rs,axis=1)>1e-8
                    for q in np.flatnonzero(nz):
                        s1=D4.get(canon(Rs[q]))
                        if s1 is not None:
                            terms=[unslice(S4[tr[0]],f0,5,U,beta),unslice(S4[tr[1]],f1,5,U,beta),unslice(S4[tr[2]],o2[q],5,U,beta),unslice(np.zeros(16),S4[s1],5,U,beta)]
                            Mt=np.stack(terms,1); c,_,rk,_=np.linalg.lstsq(Mt,T5,rcond=None)
                            okk=rk==4 and np.linalg.norm(Mt@c-T5)<1e-7
                            found.append((key,tr,okk)); print("FOUND rank-4 candidate",key,tr,"verified:",okk,flush=True)
            print(f"class {key} W {len(rays)} rays, triple {tr}: {time.time()-t0:.1f}s",flush=True)
print(f"triples processed: {ntrip}; rank-4 decompositions of T^5 found: {sum(1 for f in found if f[2])}; total {time.time()-t00:.0f}s",flush=True)
pickle.dump(found,open(SC+'t5_step2.pkl','wb'))
