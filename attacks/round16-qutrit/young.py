# Termwise Young-subgroup-invariant stabilizer states on n qutrits, blocks (a_1..a_t).
# A state is a function of per-block types (n1,n2); built from a stabilizer state on t "block qutrits" y,
# block mode free (y=s_B, extra phase w^{alpha*(n1+n2)}) or const (x|_B = y*1).
import numpy as np, itertools, sys, time
sys.path.insert(0,__file__.rsplit('/',1)[0])
from stabrank.stabilizer_extent import enumerate_stabilizer_states
w=np.exp(2j*np.pi/3); xi=np.exp(2j*np.pi/9)
def blockstates(t):
    S=enumerate_stabilizer_states(t,3)
    idx=np.argmax(abs(S)>1e-9,axis=1); C=S/S[np.arange(len(S)),idx][:,None]
    key=np.round(np.concatenate([C.real,C.imag],1)*1e6).astype(np.int64)
    _,f=np.unique(key,axis=0,return_index=True); return C[np.sort(f)]
def build(blocks):
    t=len(blocks); Y=blockstates(t)
    types=[[(n1,n2) for n1 in range(a+1) for n2 in range(a+1-n1)] for a in blocks]
    orbs=list(itertools.product(*types)); D=len(orbs)
    vecs=[]
    for modes in itertools.product([0,1],repeat=t):           # 0 free, 1 const
        if any(m==1 and a==1 for m,a in zip(modes,blocks)): continue   # const==free for size 1
        alphas=itertools.product(*[range(3) if m==0 and a>1 else [0] for m,a in zip(modes,blocks)])
        # index maps
        yidx=np.zeros(D,int); mask=np.ones(D,bool); q=np.zeros((D,t),int)
        for o,orb in enumerate(orbs):
            yi=0
            for B,(n1,n2) in enumerate(orb):
                a=blocks[B]
                if modes[B]==0: y=(n1+2*n2)%3; q[o,B]=(n1+n2)%3
                else:
                    if (n1,n2)==(0,0): y=0
                    elif (n1,n2)==(a,0): y=1
                    elif (n1,n2)==(0,a): y=2
                    else: mask[o]=False; y=0
                yi=yi*3+y
            yidx[o]=yi
        base=Y[:,yidx]*mask[None,:]
        for al in alphas:
            ph=w**((q@np.array(al))%3); vecs.append(base*ph[None,:])
    V=np.concatenate(vecs); V=V[np.abs(V).sum(1)>1e-9]
    idx=np.argmax(abs(V)>1e-9,axis=1); C=V/V[np.arange(len(V)),idx][:,None]
    key=np.round(np.concatenate([C.real,C.imag],1)*1e6).astype(np.int64)
    _,f=np.unique(key,axis=0,return_index=True); V=C[np.sort(f)]
    mult=np.array([np.prod([np.math.factorial(a)//(np.math.factorial(n1)*np.math.factorial(n2)*np.math.factorial(a-n1-n2)) for a,(n1,n2) in zip(blocks,orb)]) for orb in orbs],float)
    wt=np.array([sum(n1+2*n2 for n1,n2 in orb) for orb in orbs])
    return V,orbs,mult,wt
def targets(wt):
    return {'T':xi**wt,'Phi':w**((wt//3)%3)}
if __name__=="__main__":
    import math; np.math=math
    blocks=tuple(int(c) for c in sys.argv[1].split(','))
    V,orbs,mult,wt=build(blocks); print('blocks',blocks,'dictionary',len(V),'dim',len(orbs),'span rank',np.linalg.matrix_rank(V,tol=1e-8),flush=True)
    sq=np.sqrt(mult)
    for name,tg in targets(wt).items():
        A=(V*sq).T; b=tg*sq; b/=np.linalg.norm(b)
        c=np.linalg.lstsq(A,b,rcond=None)[0]; print(' ',name,'distance to span',np.linalg.norm(A@c-b))
    np.savez(__file__.rsplit('/',1)[0]+'/young_'+'_'.join(map(str,blocks))+'.npz',V=V,mult=mult,wt=wt)
