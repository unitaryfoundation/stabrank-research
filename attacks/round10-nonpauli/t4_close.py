import numpy as np, itertools, pickle, collections
exec(open('t4_step1.py').read().split('# sign table')[0])
Ws=pickle.load(open(SC+'t4_Ws.pkl','rb'))
old_closed,old_orbits=pickle.load(open(SC+'t4_orbits.pkl','rb'))
S=np.diag([1,1j]); C=X@S.conj().T
def perm_matrix(p):
    M=np.zeros((16,16))
    for x in range(16):
        bits=[(x>>(n-1-k))&1 for k in range(n)]; y=sum(bits[p[k]]<<(n-1-k) for k in range(n)); M[y,x]=1
    return M
def pmat_from(ops):
    M=np.array([[1.+0j]])
    for o in ops: M=np.kron(M,o)
    return M
gens=[]
for i in range(n):
    ops=[I]*n; ops[i]=C; gens.append(('u',pmat_from(ops)))
for i in range(n-1):
    p=list(range(n)); p[i],p[i+1]=p[i+1],p[i]; gens.append(('u',perm_matrix(p)))
gens.append(('a',pmat_from([S]*n)))
perms=[]
for kind,U in gens:
    img=(U@(S4.conj() if kind=='a' else S4).T).T; perms.append(np.array([D4[canon(v)] for v in img]))
rays_sets=set(Ws.values())
closed=set(); orbits=[]
for r in sorted(rays_sets,key=lambda s:sorted(s)):
    if r in closed: continue
    orb={r}; fr=[r]
    while fr:
        x=fr.pop()
        for p in perms:
            y=frozenset(int(p[j]) for j in x)
            if y not in orb: orb.add(y); fr.append(y)
    closed|=orb; orbits.append(orb)
print("4-dim stabilizer-spanned subspaces containing T4:",len(closed),"in",len(orbits),"orbits; sizes",sorted(len(o) for o in orbits))
print("rays per subspace:",collections.Counter(len(r) for r in closed))
# decompositions = independent 4-subsets of rays
decs=set()
for r in closed:
    r=sorted(r)
    for q in itertools.combinations(r,4):
        if np.linalg.matrix_rank(np.stack([S4[j] for j in q],1),tol=1e-8)==4: decs.add(frozenset(q))
print("optimal decompositions (independent 4-subsets):",len(decs))
print("previously found 449 all included:",old_closed<=decs,"; new ones:",len(decs-old_closed))
vocab=set().union(*closed); print("distinct terms:",len(vocab))
# every decomposition's span is one of the W's? (sanity) and each W has exactly one decomposition iff 4 rays
pickle.dump((closed,orbits,decs),open(SC+'t4_final.pkl','wb'))
