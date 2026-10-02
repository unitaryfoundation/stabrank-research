"""Forbidden Pauli classes for the optimal (rank-6) decompositions of T^6.
For each class (Q,eps) of signed 6-qubit Paulis under Sym(T^6): A = 5-qubit projected target. The class is
forbidden for rank-6 terms iff chi(A) >= 6, certified by the vocabulary lemma at rank 5 for A: cheap-5(A) =
{(Q',sigma): chi(Pi_{-sigma Q'} A) <= 4} from EXACT 4-qubit ranks (C++), projector orbits under the class
stabilizer (Schreier generators transported to the 5-qubit picture); if no 5-qubit stabilizer group lies in
cheap-5(A) then chi(A) >= 6.  args: [nworkers]"""
import sys, os, pickle, itertools, time, numpy as np, stim, multiprocessing as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC, T, kron, clifford_to_Zlast, slices, X, S, I
n=6; T6=kron(*([T]*n)); C=X@S.conj().T
def local(U,i):
    ops=[I]*n; ops[i]=U; M=np.array([[1.+0j]])
    for o in ops: M=np.kron(M,o)
    return M
def perm(i,j):
    M=np.zeros((2**n,2**n))
    for x in range(2**n):
        bits=[(x>>(n-1-k))&1 for k in range(n)]; bits[i],bits[j]=bits[j],bits[i]
        M[sum(b<<(n-1-k) for k,b in enumerate(bits)),x]=1
    return M
Sall=np.eye(2**n,dtype=complex)
for i in range(n): Sall=Sall@local(S,i)
gens=[('u',local(C,i)) for i in range(n)]+[('u',perm(i,i+1)) for i in range(n-1)]+[('a',Sall)]
tabs=[(k,stim.Tableau.from_unitary_matrix(M,endian='big'),M) for k,M in gens]
def apply(kind,tab,ps):
    if kind=='a':
        ny=str(ps).count('Y'); ps=stim.PauliString(str(ps))
        if ny%2: ps=-ps
    return tab(ps)
def compose(g1,g2):
    M1,c1=g1; M2,c2=g2; return (M1@(M2.conj() if c1 else M2), c1^c2)
def inverse(g):
    M,c=g; Mi=M.conj().T; return (Mi.conj() if c else Mi, c)
names6=[''.join(t) for t in itertools.product('_XYZ',repeat=n)][1:]
names5=[''.join(t) for t in itertools.product('IXYZ',repeat=5)][1:]
def classes():
    seen=set(); reps=[]
    for nm in names6:
        for e in (1,-1):
            ps=stim.PauliString(('+' if e>0 else '-')+nm)
            if str(ps) in seen: continue
            orb={str(ps)}; fr=[ps]
            while fr:
                x=fr.pop()
                for k,tab,_ in tabs:
                    y=apply(k,tab,x); ky=str(y)
                    if ky not in orb: orb.add(ky); fr.append(y)
            seen|=orb; reps.append((str(ps),len(orb)))
    return reps
def work(rep):
    from cpp_levels import build
    L=build(); s,osz=rep; eps=1 if s[0]=='+' else -1; nm6=s[1:].replace('_','I')
    Up,sg=clifford_to_Zlast(nm6); Ap,Bp,b=slices(T6,6,Up,eps,sg)
    t0=time.time()
    # stabilizer of (Q,eps): transversal + Schreier generators, transported to the 5-qubit picture
    rng=np.random.default_rng(0); P0=stim.PauliString(s)
    trans={str(P0):(np.eye(64,dtype=complex),0)}; fr=[P0]; edges=[]
    while fr:
        x=fr.pop(); gx=trans[str(x)]
        for k,tab,M in tabs:
            y=apply(k,tab,x); ky=str(y)
            if ky not in trans: trans[ky]=compose((M,k=='a'),gx); fr.append(y)
            else: edges.append((str(x),(M,k=='a'),ky))
    if len(edges)>300: edges=[edges[i] for i in rng.choice(len(edges),300,replace=False)]
    tabs5=[]
    for kx,g,ky in edges:
        M,c=compose(inverse(trans[ky]),compose(g,trans[kx]))
        Mp=(Up@M@Up.conj().T).reshape(32,2,32,2)
        if not (np.allclose(Mp[:,b,:,1-b],0,atol=1e-8) and np.allclose(Mp[:,1-b,:,b],0,atol=1e-8)): continue
        M5=np.ascontiguousarray(Mp[:,b,:,b])
        if not np.allclose(M5@M5.conj().T,np.eye(32),atol=1e-8): continue
        try: tabs5.append((c,stim.Tableau.from_unitary_matrix(M5,endian='big')))
        except Exception: pass
    # orbits of signed 5-qubit Paulis; exact rank of the 4-qubit projection per orbit
    seen=set(); cheap=set(); hist={}
    for nm in names5:
        for e in (1,-1):
            ps=stim.PauliString(('+' if e>0 else '-')+nm.replace('I','_'))
            if str(ps) in seen: continue
            orb={str(ps)}; fr=[ps]
            while fr:
                x=fr.pop()
                for c,tab in tabs5:
                    y=apply('a' if c else 'u',tab,x); ky=str(y)
                    if ky not in orb: orb.add(ky); fr.append(y)
            seen|=orb
            U2,sg2=clifford_to_Zlast(nm); A2,_,_=slices(Ap,5,U2,e,sg2)
            if np.linalg.norm(A2)<1e-12: r='zero'
            else:
                r=None
                for m in (1,2,3,4):
                    if (L.spanning_pairs(4,A2) if m==2 else L.subspaces(4,A2,m)): r=m; break
            hist[r]=hist.get(r,0)+len(orb)
            if r=='zero' or (r is not None and r<=4):
                for o in orb: cheap.add((o[1:].replace('_','I'), -(1 if o[0]=='+' else -1)))   # term-side sign
    # 5-qubit stabilizer group inside cheap-5(A)?
    def parse(nm,sign):
        x=z=0
        for i,c in enumerate(nm):
            if c in 'XY': x|=1<<(4-i)
            if c in 'ZY': z|=1<<(4-i)
        return x,z,sign
    def mul(p,q):
        x1,z1,s1=p; x2,z2,s2=q; pc=lambda v: bin(v).count('1')
        e=(pc(x1&z1)+pc(x2&z2)+2*pc(z1&x2)-pc((x1^x2)&(z1^z2)))%4
        return (x1^x2,z1^z2,s1*s2),e
    def commute(p,q): return (bin(p[0]&q[1]).count('1')+bin(p[1]&q[0]).count('1'))%2==0
    allowed=sorted(parse(nm,sg_) for nm,sg_ in cheap); cs=set(allowed)
    def extend(group,start):
        if len(group)==32: return True
        for i in range(start,len(allowed)):
            g=allowed[i]
            if g in group or any(not commute(g,h) for h in group): continue
            new=[]; ok=True
            for h in group:
                rr,e=mul(h,g)
                if e%2: ok=False; break
                rr=(rr[0],rr[1],rr[2]*(1 if e==0 else -1))
                if rr not in cs: ok=False; break
                new.append(rr)
            if ok and extend(group|set(new),i+1): return True
        return False
    fits=extend({(0,0,1)},0)
    return s,osz,hist,len(cheap),fits,time.time()-t0
if __name__=='__main__':
    reps=classes(); print(f"classes of signed 6-qubit Paulis under Sym(T^6): {len(reps)}",flush=True)
    nw=int(sys.argv[1]) if len(sys.argv)>1 else 6; res=[]
    with mp.get_context('fork').Pool(nw) as pool:
        for s,osz,hist,nc,fits,dt in pool.imap_unordered(work,reps):
            w=sum(c!='_' for c in s[1:]); verdict='chi(A)>=6: FORBIDDEN for rank-6 terms' if not fits else 'group fits: inconclusive (chi(A)<=5 or undecided)'
            res.append((s,osz,hist,nc,fits)); print(f"{s} (weight {w}, orbit {osz}): 4-qubit projected ranks {hist}; cheap-5 set {nc}; {verdict}  ({dt:.0f}s)",flush=True)
    pickle.dump(res,open(SC+'t6_rank6_forbidden.pkl','wb')); print("done",flush=True)
