# Decide chi(T3^3)=5: need 5 stabilizer states whose images in C^27/V_3 have rank 2.
# Fix i; in the quotient by V_3+<s_i> the other 4 must be collinear -> projective hashing.
import numpy as np, sys, time
SP=__file__.rsplit('/',1)[0]
S=np.load(SP+'/S3.npy'); N=len(S)
w9=np.exp(2j*np.pi/9)
def t(a):
    v=np.array([1,w9**a,w9**(2*a)])/np.sqrt(3); return np.kron(np.kron(v,v),v)
V=np.array([t(1),t(4),t(7)]); Q,_=np.linalg.qr(V.T)          # 27x3 orthonormal
R0=S-(S@Q.conj())@Q.T                                       # rows: components off V_3
rng=np.random.default_rng(1); G=rng.normal(size=(3,27))+1j*rng.normal(size=(3,27))
A=R0@G.T                                                    # N x 3 functionals
n0=np.sum(abs(R0)**2,1)
best=0; hist={}
lo,hi=int(sys.argv[1]),int(sys.argv[2]); t0=time.time()
for i in range(lo,hi):
    r=R0[i]; c=(R0@r.conj())/n0[i]
    nk=n0-abs(c)**2*n0[i]
    ok=nk>1e-9
    a=A-np.outer(c,G@r)
    a=a[ok]; idx=np.nonzero(ok)[0]
    # projective invariants; guard small denominators by choosing largest functional
    f=np.stack([a[:,1]/a[:,0],a[:,2]/a[:,0]],1)
    key=np.round(np.concatenate([f.real,f.imag],1)*1e5).astype(np.int64)
    u,inv,cnt=np.unique(key,axis=0,return_inverse=True,return_counts=True)
    m=cnt.max(); hist[m]=hist.get(m,0)+1
    if m>=3:
        b=np.argmax(cnt); grp=idx[inv.ravel()==b]
        # exact verify rank
        M=np.vstack([R0[i][None],R0[grp]]); rk=np.linalg.matrix_rank(M,tol=1e-8)
        print('i',i,'group',grp.tolist(),'rank off V',rk,flush=True)
    if (~ok).sum()>1: print('i',i,'states inside V+s_i:',np.nonzero(~ok)[0].tolist(),flush=True)
print('range',lo,hi,'max-bucket histogram',hist,'time',time.time()-t0)
