import numpy as np, itertools
exec(open('nonpauli.py').read().split('P2=paulis(2)')[0])
S4=np.load(SC+'stab4.npy'); T4=kron(T,T,T,T)
# n=3: for every pair (a,b) of stabilizer states, is there a stabilizer v with <v|a>=<v|b>=0, <v|T3> != 0 ?
G=np.abs(S3.conj()@S3.T)<1e-9          # orthogonality matrix
oT=np.abs(S3.conj()@T3)>1e-9           # nonzero overlap with T3
N=len(S3); nocert=0; total=0
for a in range(N):
    ok_a=G[a]&oT                       # candidates v orthogonal to a with <v|T3>!=0
    M=G[:,ok_a]                         # for each b: which candidates are also orthogonal to b
    has=M.any(axis=1)                   # b -> exists v
    total+=N-a-1; nocert+=int((~has[a+1:]).sum())
print(f"n=3: pairs without a stabilizer certificate: {nocert} of {total}")
# n=4: random triples
rng=np.random.default_rng(1); N4=len(S4); nocert=0; tested=0; ranklow=0
oT4=np.abs(S4.conj()@T4)>1e-9
for _ in range(3000):
    a,b,c=rng.choice(N4,3,replace=False)
    A=np.stack([S4[a],S4[b],S4[c]],1)
    if np.linalg.matrix_rank(A,tol=1e-8)<3: continue
    x=np.linalg.lstsq(A,T4,rcond=None)[0]
    if np.linalg.norm(A@x-T4)<1e-8: ranklow+=1; continue   # T4 in span (would mean chi<=3)
    ov=np.abs(S4.conj()@A)                # (N4,3)
    cand=(ov<1e-9).all(axis=1)&oT4
    tested+=1
    if not cand.any(): nocert+=1
print(f"n=4: random independent triples tested {tested}, T4 in span: {ranklow}, without stabilizer certificate: {nocert}")
