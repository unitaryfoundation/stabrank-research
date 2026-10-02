import numpy as np, sys
sys.path.insert(0,'/private/tmp/claude-501/-Users-farrokhlabib-Documents-github-analytic-rank/6def5afb-cbc1-4400-a80d-18b00f8bcd87/scratchpad')
src=open(sys.path[0]+'/n3.py').read().split("St=stabs(3)")[0]; exec(src)
from fibre_sa import is_stabilizer
rng=np.random.default_rng(0)
for m in (2,3):
    SS=stabs(m); bad=0; pos=0
    for _ in range(4000):
        i,j=rng.integers(len(SS),size=2); lam=[1,1j,-1,-1j,0.7,np.exp(0.3j)][rng.integers(6)]
        v=SS[i]+lam*SS[j]
        if np.linalg.norm(v)<1e-9: continue
        truth=np.max(np.abs(SS.conj()@v))/np.linalg.norm(v)>1-1e-9
        pos+=truth; bad+=truth!=is_stabilizer(v)
    print(m,len(SS),"positives",pos,"mismatches",bad)
