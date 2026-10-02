import numpy as np, itertools, pickle, collections
exec(open('t4_step1.py').read().split('# sign table')[0])
reps,results,sgn=pickle.load(open(SC+'t4_step1.pkl','rb'))
closed,orbits=pickle.load(open(SC+'t4_orbits.pkl','rb'))
r2=np.sqrt(2)
sym={0.25:'1/4',0.5:'1/2',0.75:'3/4',1.0:'1',0.375:'3/8',(3-2*r2)/4:'(3-2r2)/4',(3+2*r2)/4:'(3+2r2)/4',(6-4*r2)/16:'(3-2r2)/8',(6+4*r2)/16:'(3+2r2)/8'}
def symb(x):
    for k,v in sym.items():
        if abs(x-k)<1e-6: return v
    return f"{x:.4f}"
def profile(i):
    wc=[0]*5
    for nm in names:
        if sgn[nm][i]!=0: wc[sum(c!='I' for c in nm)]+=1
    prods=[]
    for k in (1,2):
        for A in itertools.combinations(range(n),k):
            inA=sum(1 for nm in names if sgn[nm][i]!=0 and all(c=='I' for q,c in enumerate(nm) if q not in A))
            if inA==2**k-1: prods.append(A)
    return tuple(wc[1:]),tuple(prods)
def kind(i):
    wc,pr=profile(i); supp=int((np.abs(S4[i])>1e-9).sum())
    if wc[0]==4: return f"product"
    if len(pr)==2 and len(pr[0])==2: return f"pair(x)pair supp{supp}"
    return f"entangled supp{supp}"
print("orbit | size | |c_j|^2 | term kinds | #orthogonal pairs")
vocab=set()
for oi,o in enumerate(sorted(orbits,key=len)):
    dec=sorted(next(iter(o))); vocab|=set().union(*o)
    A=np.stack([S4[j] for j in dec],1); c=np.linalg.lstsq(A,T4,rcond=None)[0]
    G=np.abs(A.conj().T@A); north=int((G[np.triu_indices(4,1)]<1e-9).sum())
    order=np.argsort(-np.abs(c))
    print(f"{oi:2d} | {len(o):3d} | {', '.join(symb(abs(c[k])**2) for k in order):40s} | {', '.join(kind(dec[k]) for k in order):70s} | {north}")
print("\ndistinct stabilizer states used in some optimal decomposition:",len(vocab),"of",N)
print("kinds among them:",collections.Counter(kind(i) for i in vocab))
print("support sizes among them:",collections.Counter(int((np.abs(S4[i])>1e-9).sum()) for i in vocab))
# per-decomposition invariant: multiset of |c|^2 and whether all terms orthogonal
allorth=sum(1 for o in orbits for d in o if (lambda A:(np.abs(A.conj().T@A)[np.triu_indices(4,1)]<1e-9).all())(np.stack([S4[j] for j in d],1)))
print("decompositions into 4 mutually orthogonal stabilizer states:",allorth)
# ---- n=3 orbits for comparison
S3=np.load(SC+'stab3.npy'); T3=kron(T,T,T); D3={canon(s):i for i,s in enumerate(S3)}
d3=[frozenset(int(x) for x in t) for t in np.load(SC+'d3.npy')]
def pm3(ops):
    M=np.array([[1.+0j]])
    for o in ops: M=np.kron(M,o)
    return M
def perm3(p):
    M=np.zeros((8,8))
    for x in range(8):
        bits=[(x>>(2-k))&1 for k in range(3)]; y=sum(bits[p[k]]<<(2-k) for k in range(3)); M[y,x]=1
    return M
S=np.diag([1,1j]); C=X@S.conj().T
g3=[]
for i in range(3):
    ops=[I]*3; ops[i]=C; g3.append(('u',pm3(ops)))
for i in range(2):
    p=[0,1,2]; p[i],p[i+1]=p[i+1],p[i]; g3.append(('u',perm3(p)))
g3.append(('a',pm3([S]*3)))
perms3=[]
for kind_,U in g3:
    img=(U@(S3.conj() if kind_=='a' else S3).T).T; perms3.append(np.array([D3[canon(v)] for v in img]))
seen=set(); orbs3=[]
for d in d3:
    if d in seen: continue
    orb={d}; fr=[d]
    while fr:
        x=fr.pop()
        for p in perms3:
            y=frozenset(int(p[j]) for j in x)
            if y not in orb: orb.add(y); fr.append(y)
    seen|=orb; orbs3.append(orb)
print("\nn=3: 16 optimal decompositions form",len(orbs3),"orbit(s) of sizes",[len(o) for o in orbs3],"under the same symmetry group (order 96)")
d=sorted(next(iter(orbs3[0]))); A=np.stack([S3[j] for j in d],1); c=np.linalg.lstsq(A,T3,rcond=None)[0]
print("   |c_j|^2 =",[symb(abs(x)**2) for x in c], " -> ", np.round(np.abs(c)**2,4))
