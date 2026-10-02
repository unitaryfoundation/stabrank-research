import numpy as np, sys, time
SP=__file__.rsplit('/',1)[0]
w=np.exp(2j*np.pi/3); xi=np.exp(2j*np.pi/9)
bl,name,r,seed=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
sweeps=int(sys.argv[5]) if len(sys.argv)>5 else 300
d=np.load(SP+'/young_'+bl.replace(',','_')+'.npz'); V=d['V']*np.sqrt(d['mult']); wt=d['wt']
V/=np.linalg.norm(V,axis=1)[:,None]
tg={'T':xi**wt,'Phi':w**((wt//3)%3)}[name]*np.sqrt(d['mult']); tg/=np.linalg.norm(tg)
rng=np.random.default_rng(seed); N=len(V)
def resid_all(others):
    # residual^2 of tg after adding each dictionary vector to span(others)
    if len(others):
        Q,_=np.linalg.qr(V[others].T); 
        res=tg-Q@(Q.conj().T@tg); Vp=V-(V@Q.conj())@Q.T
    else: res=tg; Vp=V
    nv=np.sum(abs(Vp)**2,1); ov=abs(Vp.conj()@res)**2
    gain=np.where(nv>1e-9,ov/np.maximum(nv,1e-12),0)
    return np.maximum(np.vdot(res,res).real-gain,0)
cur=list(rng.choice(N,r,replace=False)); best=9; t0=time.time()
for sw in range(sweeps):
    T=0.05*(1e-3/0.05)**(sw/max(sweeps-1,1))
    for i in rng.permutation(r):
        others=cur[:i]+cur[i+1:]
        R=np.sqrt(resid_all(others))
        p=np.exp(-(R-R.min())/T); p[others]=0; p/=p.sum()
        cur[i]=int(rng.choice(N,p=p))
        c=R[cur[i]]
        if c<best: best=c; bestset=list(cur)
    if best<1e-7: break
print(f'young {bl} {name} r={r} seed={seed} best={best:.3e} sweeps={sw+1} time={time.time()-t0:.0f}s',flush=True)
if best<1e-7: np.save(SP+f'/ysol_{bl.replace(",","_")}_{name}_r{r}_s{seed}.npy',np.array(bestset))
