# For every 3-qutrit stabilizer state a: the 27 (Qa, Q^2 a) index pairs (its stabilizer basis, as lines through a).
import numpy as np, itertools
D=__file__.rsplit('/',1)[0]
S=np.load(D+'/S3.npy'); N=len(S); w=np.exp(2j*np.pi/3)
pts=np.array(list(itertools.product(range(3),repeat=3)))
rng=np.random.default_rng(7); g=rng.normal(size=27)+1j*rng.normal(size=27)
def h(V):
    idx=np.argmax(abs(V)>1e-9,axis=1); C=V/V[np.arange(len(V)),idx][:,None]
    z=C@g; return np.round(z.real*1e6).astype(np.int64)*4000003+np.round(z.imag*1e6).astype(np.int64)
hs=h(S); assert len(set(hs.tolist()))==N
order=np.argsort(hs); hsorted=hs[order]
def lookup(V):
    k=h(V); pos=np.searchsorted(hsorted,k); assert np.all(hsorted[pos]==k); return order[pos]
I1=np.zeros((N,729),np.int32); I2=np.zeros((N,729),np.int32); c=0
for u in itertools.product(range(3),repeat=3):
    perm=((pts-np.array(u))%3)@np.array([9,3,1])
    for v in itertools.product(range(3),repeat=3):
        ph=w**((pts@np.array(v))%3)
        P1=S[:,perm]*ph; P2=P1[:,perm]*ph
        I1[:,c]=lookup(P1); I2[:,c]=lookup(P2); c+=1
o=np.argsort(I1,axis=1,kind='stable'); I1s=np.take_along_axis(I1,o,1); I2s=np.take_along_axis(I2,o,1)
m1=I1s[:,::27]; m2=I2s[:,::27]
assert np.all(I1s.reshape(N,27,27)==m1[:,:,None]) and np.all(I2s.reshape(N,27,27)==m2[:,:,None])
np.save(D+'/mate1.npy',m1); np.save(D+'/mate2.npy',m2); print('ok',m1.shape, (m1==np.arange(N)[:,None]).sum(1).min())
