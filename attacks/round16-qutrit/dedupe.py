import numpy as np
SP=__file__.rsplit('/',1)[0]
S=np.load(SP+'/S3.npy')
idx=np.argmax(abs(S)>1e-9,axis=1)
C=S/S[np.arange(len(S)),idx][:,None]
key=np.round(np.concatenate([C.real,C.imag],1)*1e6).astype(np.int64)
u,first=np.unique(key,axis=0,return_index=True)
print(len(u)); np.save(SP+'/S3.npy',C[np.sort(first)]/np.linalg.norm(C[np.sort(first)],axis=1)[:,None])
