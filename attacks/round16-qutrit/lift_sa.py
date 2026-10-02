# Lift annealer: find r stabilizer states kappa_i on N=b+1+k qutrits with
#   T^{b+k} in span{ <tau^k *|_{first k} kappa_i }   (tau = T3)   =>  chi(T^{n+b}) <= r chi(T^n), n>=k.
import numpy as np, sys, time, itertools
from numba import njit
w=np.exp(2j*np.pi/3); xi=np.exp(2j*np.pi/9)
b,r,k,seed=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
sweeps=int(sys.argv[5]) if len(sys.argv)>5 else 2000000
N=b+2*k; m=b+k; D=3**N; d=3**m
# single-qutrit Clifford generators
Hm=np.array([[w**(i*j) for j in range(3)] for i in range(3)])/np.sqrt(3)
Sm=np.diag([1,1,w]).astype(complex); Xm=np.roll(np.eye(3),1,axis=0).astype(complex); Zm=np.diag([1,w,w*w])
gens=[Hm,Sm,Xm,Zm]
# closure -> all single-qutrit Cliffords mod phase
def key(M):
    i=np.argmax(abs(M.ravel())>1e-9); M=M/M.ravel()[i]*abs(M.ravel()[i]); return tuple(np.round(M.ravel(),6))
grp={key(np.eye(3,dtype=complex)):np.eye(3,dtype=complex)}; frontier=list(grp.values())
while frontier:
    nf=[]
    for M in frontier:
        for g in gens:
            Q=g@M; kq=key(Q)
            if kq not in grp: grp[kq]=Q; nf.append(Q)
    frontier=nf
C1=np.array(list(grp.values())); print('single-qutrit Cliffords',len(C1),flush=True)
t1=np.array([1,xi,xi*xi])/np.sqrt(3)
tau=t1
for _ in range(k-1): tau=np.kron(tau,t1)
tgt=t1
for _ in range(m-1): tgt=np.kron(tgt,t1)

@njit(cache=True)
def apply1(psi,M,q,N):
    out=np.zeros_like(psi); st=3**(N-1-q)
    for idx in range(psi.size):
        dgt=(idx//st)%3; base=idx-dgt*st
        for e in range(3):
            out[base+e*st]+=M[e,dgt]*psi[idx]
    return out
@njit(cache=True)
def applysum(psi,c,t_,pw,N):
    out=np.zeros_like(psi); sc=3**(N-1-c); stt=3**(N-1-t_)
    for idx in range(psi.size):
        dc=(idx//sc)%3; dt=(idx//stt)%3
        out[idx-dt*stt+((dt+pw*dc)%3)*stt]=psi[idx]
    return out
@njit(cache=True)
def applycz(psi,c,t_,pw,N):
    out=psi.copy(); sc=3**(N-1-c); stt=3**(N-1-t_)
    ph=np.array([1.0+0j,np.exp(2j*np.pi/3),np.exp(4j*np.pi/3)])
    for idx in range(psi.size):
        out[idx]*=ph[(pw*((idx//sc)%3)*((idx//stt)%3))%3]
    return out
@njit(cache=True)
def contract(psi,tauc,d):
    out=np.zeros(d,dtype=np.complex128)
    for j in range(tauc.size):
        out+=tauc[j]*psi[j*d:(j+1)*d]
    return out
@njit(cache=True)
def cost(V,tgt):
    # residual of tgt off span(columns V) via Gram-Schmidt
    r_=V.shape[1]; Q=np.zeros_like(V); res=tgt.copy(); 
    for i in range(r_):
        v=V[:,i].copy()
        for j in range(i):
            v-=np.vdot(Q[:,j],v)*Q[:,j]
        nv=np.sqrt(np.real(np.vdot(v,v)))
        if nv>1e-9:
            Q[:,i]=v/nv
            res-=np.vdot(Q[:,i],res)*Q[:,i]
    return np.sqrt(np.real(np.vdot(res,res)))
@njit(cache=True)
def anneal(K,C1,tauc,tgt,N,d,steps,T0,T1,seed):
    np.random.seed(seed); r_=K.shape[0]
    V=np.zeros((d,r_),dtype=np.complex128)
    for i in range(r_): V[:,i]=contract(K[i],tauc,d)
    cur=cost(V,tgt); best=cur; bestK=K.copy()
    for s in range(steps):
        T=T0*(T1/T0)**(s/steps)
        i=np.random.randint(r_); u=np.random.random()
        if u<0.5:
            new=apply1(K[i],C1[np.random.randint(C1.shape[0])],np.random.randint(N),N)
        else:
            c=np.random.randint(N); t_=np.random.randint(N-1)
            if t_>=c: t_+=1
            pw=1+np.random.randint(2)
            if u<0.75: new=applysum(K[i],c,t_,pw,N)
            else: new=applycz(K[i],c,t_,pw,N)
        old=V[:,i].copy(); V[:,i]=contract(new,tauc,d)
        nc=cost(V,tgt)
        if nc<=cur or np.random.random()<np.exp((cur-nc)/T):
            K[i]=new; cur=nc
            if cur<best:
                best=cur; bestK=K.copy()
                if best<1e-9: break
        else: V[:,i]=old
    return best,bestK
rng=np.random.default_rng(seed)
K=np.zeros((r,D),complex); K[:,0]=1
# scramble
for i in range(r):
    for _ in range(40):
        K[i]=apply1(K[i],C1[rng.integers(len(C1))],rng.integers(N),N)
        c,t_=rng.choice(N,2,replace=False); K[i]=applysum(K[i],c,t_,1,N)
t0=time.time()
best,bK=anneal(K,C1,tau.conj(),tgt,N,d,sweeps,0.3,0.002,seed)
print(f'lift b={b} r={r} k={k} seed={seed} best={best:.3e} time={time.time()-t0:.0f}s',flush=True)
if best<1e-9: np.save(__file__.rsplit('/',1)[0]+f'/lift_b{b}_r{r}_k{k}_s{seed}.npy',bK)
