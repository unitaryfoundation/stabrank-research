# Dictionary of Pauli triples E|tau> = a + xi mu1 P a + xi^2 mu2 P^2 a on m qutrits (m=2,3);
# decide whether T^m lies in the span of <= 2 of them (plus plain stabilizer states).
import numpy as np, itertools, sys, time
sys.path.insert(0,__file__.rsplit('/',1)[0])
from phi import T
from stabrank.stabilizer_extent import enumerate_stabilizer_states
SP=__file__.rsplit('/',1)[0]
m=int(sys.argv[1]); d=3**m
w=np.exp(2j*np.pi/3); xi=np.exp(2j*np.pi/9)
def canon(C):
    idx=np.argmax(abs(C)>1e-9,axis=1); return C/C[np.arange(len(C)),idx][:,None]
def dedupe(S):
    C=canon(S); key=np.round(np.concatenate([C.real,C.imag],1)*1e6).astype(np.int64)
    _,f=np.unique(key,axis=0,return_index=True); return C[np.sort(f)]
S=dedupe(enumerate_stabilizer_states(m,3)); N=len(S); print('states',N,flush=True)
pts=np.array(list(itertools.product(range(3),repeat=m)))
# Pauli X^u Z^v action: (P a)(x) = w^{v.(x)} a(x-u)
paulis=[(u,v) for u in itertools.product(range(3),repeat=m) for v in itertools.product(range(3),repeat=m) if any(u) or any(v)]
perm={}; zph={}
for u in set(p[0] for p in paulis):
    src=((pts-np.array(u))%3)@(3**np.arange(m-1,-1,-1)); perm[u]=src
for v in set(p[1] for p in paulis): zph[v]=w**(pts@np.array(v)%3)
mus=[(w**i,w**j) for i in range(3) for j in range(3)]
t=T(m); t=t/np.linalg.norm(t)
rng=np.random.default_rng(5); G=rng.normal(size=(2,d))+1j*rng.normal(size=(2,d)); H=rng.normal(size=(2,d))+1j*rng.normal(size=(2,d))
gt=G@t
F=[];LAB=[]
t0=time.time()
for ia in range(N):
    a=S[ia]
    A1=np.array([zph[v]*a[perm[u]] for u,v in paulis])             # P a
    ov=abs(A1@a.conj())/np.vdot(a,a).real
    keep=ov<1e-9; A1=A1[keep]; P=[p for p,k in zip(paulis,keep) if k]
    C=canon(A1); key=np.round(np.concatenate([C.real,C.imag],1)*1e6).astype(np.int64)
    _,f=np.unique(key,axis=0,return_index=True)
    for j in f:
        u,v=P[j]; a1=A1[j]; a2=zph[v]*a1[perm[u]]
        V=np.array([a+xi*m1*a1+xi*xi*m2*a2 for m1,m2 in mus])
        V/=np.linalg.norm(V,axis=1)[:,None]
        c=V@t.conj(); g=V@G.T-np.outer(c,gt)                       # functionals of component off t
        res=np.sqrt(np.maximum(1-abs(c)**2,0))
        hh=V@H.T; F.append(np.stack([g[:,1]/g[:,0],res,hh[:,1]/hh[:,0]],1)); LAB+= [(ia,u,v,k) for k in range(9)]
    if ia%3000==0: print(ia,time.time()-t0,flush=True)
# plain stabilizer states too
Sn=S/np.linalg.norm(S,axis=1)[:,None]; c=Sn@t.conj(); g=Sn@G.T-np.outer(c,gt)
hh=Sn@H.T; F.append(np.stack([g[:,1]/g[:,0],np.sqrt(np.maximum(1-abs(c)**2,0)),hh[:,1]/hh[:,0]],1)); LAB+=[(i,None,None,-1) for i in range(N)]
F=np.concatenate(F); print('dictionary size',len(F),'min residual to T^m of one term',F[:,1].real.min(),flush=True)

def groups(z,tol=1e-7):
    o=np.lexsort((z.imag,np.round(z.real/tol/10)));zs=z[o]
    new=np.ones(len(z),bool); new[1:]=(abs(np.diff(zs.real))>tol)|(abs(np.diff(zs.imag))>tol)
    gid=np.cumsum(new)-1; out=np.empty(len(z),int); out[o]=gid; return out
gh=groups(F[:,2]); _,rep=np.unique(gh,return_index=True); print('distinct vectors',len(rep))
gf=groups(F[rep,0]); u,cnt=np.unique(gf,return_counts=True)
print('collinear-off-T classes of size>=2:',(cnt>=2).sum())
hits=[rep[np.nonzero(gf==x)[0]] for x in u[cnt>=2]]
import pickle; pickle.dump((hits,[ [LAB[i] for i in h] for h in hits]),open(SP+f'/triples_hits_m{m}.pkl','wb'))
for h in hits[:5]: print([LAB[i] for i in h])
