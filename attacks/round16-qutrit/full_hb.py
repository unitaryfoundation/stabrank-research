# Heat-bath min-rank search for a 4-qutrit target where every move scans the FULL stabilizer dictionary (7,439,040 states),
# using psi = sum_j |j> (x) mu_j Q^j a  (a: 3-qutrit state, (Qa,Q^2a) from mates.py, mu in cube roots) plus pure |j>(x)a.
import numpy as np, sys, time
D=__file__.rsplit('/',1)[0]; sys.path.insert(0,D)
from phi import Phi, T
S=np.load(D+'/S3.npy'); m1=np.load(D+'/mate1.npy'); m2=np.load(D+'/mate2.npy'); N=len(S); Sc=S.conj()
w=np.exp(2j*np.pi/3); MU=np.array([[w**i,w**j] for i in range(3) for j in range(3)])   # 9 x 2
name,r,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); sweeps=int(sys.argv[4]) if len(sys.argv)>4 else 60
T0=float(sys.argv[5]) if len(sys.argv)>5 else 0.03
import itertools
tg={'Phi':Phi,'T':T,'Ts':T}[name](4); tg=tg/np.linalg.norm(tg)
if name=='Ts':   # three-slice cost: sum_s dist(A_s, span)^2, A_s = sum-slices of T^4 (equivalent to T in span, by Galois)
    sm=np.array([sum(x)%3 for x in itertools.product(range(3),repeat=4)])
    TG=[np.where(sm==k,tg,0) for k in range(3)]; TG=[t/np.linalg.norm(t) for t in TG]
else: TG=[tg]       # index = x1 x2 x3 x4, x1 most significant
# slice along the FIRST qutrit: y.reshape(3,27)[j]
def overlaps(y):
    Y=y.reshape(3,27); O=[Sc@Y[j] for j in range(3)]                     # <S_i|y_j>
    mixed=(O[0][:,None,None]+MU[None,None,:,0].conj()*O[1][m1][:,:,None]+MU[None,None,:,1].conj()*O[2][m2][:,:,None])/np.sqrt(3)
    return mixed.reshape(-1), np.concatenate(O)                          # N*27*9 mixed, 3N pure
def vec(k):
    if k<N*243:
        a,rem=divmod(k,243); q,m=divmod(rem,9)
        return np.concatenate([S[a],MU[m,0]*S[m1[a,q]],MU[m,1]*S[m2[a,q]]])/np.sqrt(3)
    j,i=divmod(k-N*243,N); v=np.zeros((3,27),complex); v[j]=S[i]; return v.reshape(-1)
rng=np.random.default_rng(seed); tot=N*243+3*N
cur=[int(x) for x in rng.integers(0,tot,r)]; best=9; t0=time.time()
for sw in range(sweeps):
    Tm=T0*(1e-3/T0)**(sw/max(sweeps-1,1))
    for i in rng.permutation(r):
        oth=[vec(k) for t_,k in enumerate(cur) if t_!=i]
        Q,_=np.linalg.qr(np.array(oth).T); num=np.zeros(tot); c0=0.0
        for t_ in TG:
            res=t_-Q@(Q.conj().T@t_); c0+=np.vdot(res,res).real
            a,b=overlaps(res); num+=np.concatenate([abs(a)**2,abs(b)**2])
        den=np.ones(tot)
        for k in range(Q.shape[1]):
            a,b=overlaps(Q[:,k]); den-=np.concatenate([abs(a)**2,abs(b)**2])
        gain=np.where(den>1e-9,num/np.maximum(den,1e-12),0)
        Rr=np.sqrt(np.maximum(c0-gain,0))
        p=np.exp(-(Rr-Rr.min())/Tm); p/=p.sum(); cur[i]=int(rng.choice(tot,p=p))
        if Rr[cur[i]]<best: best=Rr[cur[i]]; bestset=list(cur)
    print(f' sweep {sw} best={best:.4e} min-now={Rr.min():.4e} t={time.time()-t0:.0f}s',flush=True)
    if best<1e-7: break
V=np.array([vec(k) for k in bestset]).T; c=np.linalg.lstsq(V,tg,rcond=None)[0]
print(f'fullhb {name}_4 r={r} seed={seed} best={best:.3e} verify={np.linalg.norm(V@c-tg):.3e} time={time.time()-t0:.0f}s',flush=True)
if best<1e-7: np.save(D+f'/solutions/fullhb_{name}4_r{r}_s{seed}.npy',V)
