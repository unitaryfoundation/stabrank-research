import numpy as np, itertools, sys
sys.path.insert(0,__file__.rsplit('/',1)[0])
from phi import Phi
from stabrank.stabilizer_extent import enumerate_stabilizer_states
SP=__file__.rsplit('/',1)[0]
def dedupe(S):
    idx=np.argmax(abs(S)>1e-9,axis=1); C=S/S[np.arange(len(S)),idx][:,None]
    key=np.round(np.concatenate([C.real,C.imag],1)*1e6).astype(np.int64)
    _,f=np.unique(key,axis=0,return_index=True); C=C[np.sort(f)]
    return C/np.linalg.norm(C,axis=1)[:,None]
def min_rank_le3(S,t):
    t=t/np.linalg.norm(t); ov=abs(S.conj()@t)
    print(' max overlap',ov.max())
    R0=S-np.outer(S@t.conj(),t); n0=np.sum(abs(R0)**2,1)
    # rank2: two states with parallel images
    rng=np.random.default_rng(0); G=rng.normal(size=(3,S.shape[1]))+1j*rng.normal(size=(3,S.shape[1]))
    A=R0@G.T
    def buckets(a):
        f=np.stack([a[:,1]/a[:,0],a[:,2]/a[:,0]],1)
        key=np.round(np.concatenate([f.real,f.imag],1)*1e5).astype(np.int64)
        u,inv,cnt=np.unique(key,axis=0,return_inverse=True,return_counts=True); return inv.ravel(),cnt
    inv,cnt=buckets(A); print(' rank2 witnesses (parallel pairs):',(cnt>=2).sum())
    hits=[]
    for i in range(len(S)):
        r=R0[i]; c=(R0@r.conj())/n0[i]; nk=n0-abs(c)**2*n0[i]; ok=nk>1e-9
        a=(A-np.outer(c,G@r))[ok]; idx=np.nonzero(ok)[0]
        inv,cnt=buckets(a)
        for b in np.nonzero(cnt>=2)[0]:
            g=idx[inv==b]
            for pair in itertools.combinations(g,2):
                tup=(i,)+tuple(int(x) for x in pair)
                if np.linalg.matrix_rank(S[list(tup)].T)==3: hits.append(tuple(sorted(tup)))
    hits=sorted(set(hits)); print(' rank3 decompositions:',len(hits),hits[:3]); return hits
for n in (2,3):
    S=np.load(SP+'/S3.npy') if n==3 else dedupe(enumerate_stabilizer_states(2,3))
    print('Phi_%d'%n, len(S)); min_rank_le3(S,Phi(n))
