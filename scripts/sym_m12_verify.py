import sys, itertools, numpy as np
sys.path.insert(0,'scripts')
from dicke_common import is_stabilizer
V=np.load('/tmp/m12_best.npy')      # 256 x r  (grid (3,3,3,3))
G=[g for g in itertools.product(range(4),repeat=4)]
gidx={g:i for i,g in enumerate(G)}
m=12; x=np.arange(1<<m)
ns=[]
for j in range(4):
    w=np.zeros(1<<m,dtype=np.int64)
    for i in range(3*j,3*j+3): w+=(x>>i)&1
    ns.append(w)
col=np.array([gidx[(int(ns[0][k]),int(ns[1][k]),int(ns[2][k]),int(ns[3][k]))] for k in range(1<<m)])
full=np.array([V[:,k][col] for k in range(V.shape[1])])
bad=[k for k in range(full.shape[0]) if not is_stabilizer(full[k],m)]
wt=np.array([bin(int(i)).count('1') for i in x])
A=full.T; Q,_=np.linalg.qr(A); mx=0
for k in range(13):
    t=(wt==k).astype(complex); mx=max(mx,np.linalg.norm(t-Q@(Q.conj().T@t)))
print(f"terms={full.shape[0]} non_stabilizer={len(bad)} max_resid_Dicke_on_F2^12={mx:.2e}")
rng=np.random.default_rng(0)
r=rng.standard_normal(1<<m)+1j*rng.standard_normal(1<<m); r/=np.linalg.norm(r)
print("control: residual of a random vector =", np.linalg.norm(r-Q@(Q.conj().T@r)))
g=rng.standard_normal(13)+1j*rng.standard_normal(13)
t=sum(g[k]*(wt==k) for k in range(13)); t=t/np.linalg.norm(t)
print("random symmetric state residual =", np.linalg.norm(t-Q@(Q.conj().T@t)))
print("rank of the 63 terms =", np.linalg.matrix_rank(A))
