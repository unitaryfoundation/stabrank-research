import numpy as np, sys, itertools
SP=__file__.rsplit('/',1)[0]
d=np.load(sys.argv[1]); F=d['funcs']; t=d['target']; n=int(round(np.log(F.shape[1])/np.log(3)))
c=np.linalg.lstsq(F.T,t,rcond=None)[0]
print('n',n,'rank',len(F),'residual',np.linalg.norm(F.T@c-t))
print('supports',[int((abs(f)>1e-9).sum()) for f in F]); print('|c|',np.round(abs(c),3))
def canon(v):
    i=np.argmax(abs(v)>1e-9); return tuple(np.round(v/v[i]*abs(v[i]),5))
keys=[canon(f) for f in F]; ks=set(keys)
termwise=[];setwise=[]
for p in itertools.permutations(range(n)):
    G=[f.reshape([3]*n).transpose(p).reshape(-1) for f in F]
    kk=[canon(g) for g in G]
    if set(kk)==ks: setwise.append(p)
    if kk==keys: termwise.append(p)
print('setwise symmetry order',len(setwise),'termwise',len(termwise)); print(setwise[:12])
