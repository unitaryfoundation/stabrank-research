import numpy as np, sys, itertools
d=np.load(sys.argv[1]); F=d['funcs']; t=d['target']; n=int(round(np.log(F.shape[1])/np.log(3)))
pts=np.array(list(itertools.product(range(3),repeat=n)))
c=np.linalg.lstsq(F.T,t,rcond=None)[0]
mons=[()]+[(i,) for i in range(n)]+[(i,j) for i in range(n) for j in range(i,n)]
def monval(m): 
    v=np.ones(len(pts),int)
    for i in m: v=v*pts[:,i]
    return v%3
M=np.array([monval(m) for m in mons]).T
names=['1']+[f'x{i+1}' for i in range(n)]+[f'x{i+1}x{j+1}' if i!=j else f'x{i+1}^2' for i in range(n) for j in range(i,n)]
def solve_mod3(A,b):
    A=A.copy()%3; b=b.copy()%3; m,k=A.shape; Ab=np.concatenate([A,b[:,None]],1); piv=[];r=0
    for col in range(k):
        rows=[i for i in range(r,m) if Ab[i,col]%3]
        if not rows: continue
        Ab[[r,rows[0]]]=Ab[[rows[0],r]]; Ab[r]=(Ab[r]*pow(int(Ab[r,col]),-1,3))%3
        for i in range(m):
            if i!=r and Ab[i,col]: Ab[i]=(Ab[i]-Ab[i,col]*Ab[r])%3
        piv.append(col); r+=1
        if r==m: break
    x=np.zeros(k,int)
    for i,col in enumerate(piv): x[col]=Ab[i,-1]
    assert np.all((A@x-b)%3==0); return x
for f,ci in zip(F,c):
    sup=np.nonzero(abs(f)>1e-9)[0]; g=f[sup]/f[sup[0]]
    e=np.round(np.angle(g)/(2*np.pi/3)).astype(int)%3
    x=solve_mod3(M[sup],e)
    # support equations: linear forms constant on support
    eqs=[]
    for a in itertools.product(range(3),repeat=n):
        if any(a) and a[np.nonzero(a)[0][0]]==1:
            vals=set((pts[sup]@np.array(a))%3)
            if len(vals)==1: eqs.append('+'.join(f'{k if k>1 else ""}x{i+1}' for i,k in enumerate(a) if k)+f'={vals.pop()}')
    print(f'coef arg/pi={np.angle(ci*f[sup[0]]/abs(f[sup[0]]))/np.pi:+.3f} |supp|={len(sup)} eqs={eqs}  q=',' + '.join((f'{k}' if k>1 else '')+nm for k,nm in zip(x,names) if k))
