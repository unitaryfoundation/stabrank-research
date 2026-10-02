import itertools, math, numpy as np
G=[g for g in itertools.product(range(4),repeat=4)]; N=len(G)
n=[np.array([g[j] for g in G]) for j in range(4)]; W=sum(n)
def s3(x): return np.where((x%4)<2,1.0,-1.0)
# supports: up to two parity constraints on block-weight functionals, plus freezes
funcs=[]
for T in range(1,16):
    funcs.append(sum(n[j] for j in range(4) if (T>>j)&1)%2)
supp=[np.ones(N,bool)]
for i,f in enumerate(funcs):
    supp += [f==0, f==1]
for i in range(15):
    for j in range(i+1,15):
        for a in (0,1):
            for b in (0,1):
                m_=(funcs[i]==a)&(funcs[j]==b)
                if m_.any(): supp.append(m_)
frz=[]
for modes in itertools.product([None,0,3],repeat=4):
    if all(v is None for v in modes): continue
    b=np.ones(N,bool)
    for j,v in enumerate(modes):
        if v is not None: b &= (n[j]==v)
    if b.any(): frz.append(b)
cols=[]
for a in range(4):
  for c in itertools.product(range(2),repeat=4):
    q=a*W.copy()
    for j in range(4): q=q+2*c[j]*(n[j]*(n[j]-1)//2)
    v=np.exp(1j*np.pi/2*(q%4))
    for m1 in supp: cols.append(v*m1)
    for m1 in frz: cols.append(v*m1)
D=np.array(cols,dtype=np.complex128).T
nz=np.linalg.norm(D,axis=0); D=D[:,nz>1e-9]; D=D/np.linalg.norm(D,axis=0)
K=np.round(np.concatenate([D.real,D.imag],axis=0).T,5)
_,ui=np.unique(K,axis=0,return_index=True); D=D[:,np.sort(ui)]
# the 64-product reference solution
def half(i,j):
    M=n[i]+n[j]
    return [((n[i]==0)&(n[j]==0)).astype(complex),((n[i]==3)&(n[j]==3)).astype(complex),
            np.ones(N,dtype=complex),((-1.0)**M).astype(complex),(1j**M).astype(complex),
            ((-1j)**M).astype(complex),(s3(n[i])*(M%2==1)).astype(complex),(s3(n[j])*(M%2==1)).astype(complex)]
P=np.array([a*b for a in half(0,1) for b in half(2,3)]).T
P=P/np.linalg.norm(P,axis=0)
base=D.shape[1]
D=np.concatenate([D,P],axis=1)
idx=list(range(base,D.shape[1]))
print("dict",D.shape,"products found in dict:",sum(1 for v in idx if v>=0),flush=True)
z=0.31415926535+0.2718281828j
y=np.array([z**sum(g) for g in G]); y=y/np.linalg.norm(y)
def resid(cs):
    if not cs: return 1.0
    Q,_=np.linalg.qr(D[:,cs]); return float(np.linalg.norm(y-Q@(Q.conj().T@y)))
def proj(cs):
    if not cs: return y
    Q,_=np.linalg.qr(D[:,cs]); return y-Q@(Q.conj().T@y)
def greedy(rng,jit,start,cap=90,tol=1e-9):
    cs=list(start)
    for _ in range(cap):
        if resid(cs)<tol: break
        sc=np.abs(D.conj().T@proj(cs))
        if jit: sc=sc*(1+jit*rng.standard_normal(len(sc)))
        for q in cs: sc[q]=-1
        cs.append(int(np.argmax(sc)))
    return cs if resid(cs)<tol else None
def prune(cs,tol=1e-9):
    cs=list(cs); ch=True
    while ch:
        ch=False
        for q in list(cs):
            rest=[u for u in cs if u!=q]
            if rest and resid(rest)<tol: cs,ch=rest,True
    return cs
best=[v for v in idx if v>=0]
assert resid(best)<1e-9, resid(best)
best=prune(best); print("seed r=",len(best),flush=True)
rng=np.random.default_rng(2)
for it in range(400):
    if len(best)<5: break
    k=rng.integers(2,5)
    dr=rng.choice(len(best),size=k,replace=False)
    keep=[q for i,q in enumerate(best) if i not in dr]
    sub=greedy(rng,0.25 if it%2 else 0.0,keep)
    if sub is None: continue
    cand=prune(sub)
    if len(cand)<len(best):
        best=cand; print("  r=",len(best),"log2/m=%.4f"%(math.log2(len(best))/12),flush=True)
wt=np.array([sum(g) for g in G]); Q,_=np.linalg.qr(D[:,best]); mx=0
for k in range(13):
    t=(wt==k).astype(complex); mx=max(mx,np.linalg.norm(t-Q@(Q.conj().T@t)))
np.save("/tmp/m12_best.npy",D[:,best])
print(f"FINAL S(12)<= {len(best)} log2/m={math.log2(len(best))/12:.4f} maxresid_Dicke={mx:.2e}",flush=True)
