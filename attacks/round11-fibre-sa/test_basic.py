import numpy as np, time
from fibre_sa import *
rng=np.random.default_rng(1)
for m in (1,2,3,4,5):
    tl=Tools(m); ok=0
    v=tl.random_state(rng)
    for _ in range(300):
        assert is_stabilizer(v), m
        w=tl.mutate(v,rng)
        if w is not None: v=w
        if rng.random()<0.1: v=tl.random_state(rng)
    F=tl.fibre(v); assert F.shape==(4*2**m+1,2**m)
    U=slicing_clifford('X'*(m+1))
    for j in rng.integers(0,len(F),20):
        s=unslice(v,F[j],U,0); assert is_stabilizer(s)
    # negatives
    a,b=tl.random_state(rng),tl.random_state(rng)
    print(m,"ok; random sum stabilizer?",is_stabilizer(a+0.7*b), " T stab?",is_stabilizer(t_state(m)))
print(t_classes(4), len(t_classes(4)),len(t_classes(5)),len(t_classes(7)))
# n=3 X-slice exhaustive sanity: expect 4 of 289
psi=t_state(3); A,B,U,beta=slices(psi,'IIX',1); tl=Tools(2)
w=np.exp(1j*np.pi/4); t1=np.array([1,0,0,1j])/np.sqrt(2); t2=np.array([0,1,1,0])/np.sqrt(2)
d=np.linalg.lstsq(np.array([t1,t2]).T,A,rcond=None)[0]; print("A resid",np.linalg.norm(np.array([t1,t2]).T@d-A))
F1,F2=tl.fibre(t1),tl.fibre(t2); h=0
for f1 in F1:
    for f2 in F2:
        h+=is_stabilizer(B-d[0]*f1-d[1]*f2) if np.linalg.norm(B-d[0]*f1-d[1]*f2)>1e-9 else 0
print("n=3 hits",h)
t0=time.time(); res=fibre_anneal(B,[t1,t2],d,1,tl,rng,iters=20000); print(res['cost'],res['its'],time.time()-t0)
print(verify(psi,assemble([t1,t2],d,res,U,beta))[:2])
